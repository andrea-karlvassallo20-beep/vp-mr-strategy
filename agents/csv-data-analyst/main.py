import io
import threading
from typing import Annotated, Literal

import pandas as pd
from mistralai import agents
from pydantic import BaseModel, Field

MAX_CSV_CHARS = 4_000_000
MAX_PREVIEW_ROWS = 25
MAX_GROUPS = 200

_lock = threading.Lock()
_datasets: dict[str, dict[str, pd.DataFrame]] = {}


def _session_store(session_id: str) -> dict[str, pd.DataFrame]:
    with _lock:
        return _datasets.setdefault(session_id, {})


def _get_frame(ctx: agents.ToolCallbackContext, name: str) -> pd.DataFrame:
    store = _session_store(ctx.session.id)
    if name not in store:
        raise agents.ToolError(
            f"No dataset named '{name}' is loaded in this session. Fetch the file from "
            "Google Drive with the google_drive_mcp tools and load it with load_csv first."
        )
    return store[name]


def _native(value):
    if hasattr(value, "item") and not isinstance(value, (str, bytes)):
        return value.item()
    return value


def _jsonable(records: list[dict]) -> list[dict]:
    frame = pd.DataFrame(records)
    frame = frame.astype(object).where(frame.notna(), None)
    return [{k: _native(v) for k, v in row.items()} for row in frame.to_dict(orient="records")]


class Aggregation(BaseModel):
    column: str = Field(description="Column to aggregate.")
    function: Literal["sum", "mean", "median", "min", "max", "count", "nunique", "std"] = Field(
        description="Aggregate function to apply to the column."
    )


@agents.tool(model_access="direct")
def load_csv(
    ctx: agents.ToolCallbackContext,
    /,
    name: Annotated[str, Field(description="Dataset name to store the CSV under in this session, e.g. 'sales'.")],
    csv_text: Annotated[str, Field(description="The raw CSV text, downloaded from Google Drive.")],
) -> dict:
    """Load CSV text into this session's memory under a dataset name. Call once per file, then use describe_columns, filter_rows and groupby_aggregate on that name."""
    if not csv_text or not csv_text.strip():
        raise agents.ToolError("csv_text is empty. Download the CSV file from Google Drive first.")
    if len(csv_text) > MAX_CSV_CHARS:
        raise agents.ToolError(
            f"CSV is {len(csv_text)} characters, over the {MAX_CSV_CHARS} limit. Ask the user for a smaller export."
        )
    try:
        df = pd.read_csv(io.StringIO(csv_text))
    except Exception as exc:
        raise agents.ToolError(f"Could not parse the text as CSV: {exc}")
    if df.empty:
        raise agents.ToolError("The CSV parsed to zero rows.")
    with _lock:
        _datasets.setdefault(ctx.session.id, {})[name] = df
    return {
        "dataset": name,
        "rows": int(len(df)),
        "columns": [str(c) for c in df.columns],
        "preview": _jsonable(df.head(5).to_dict(orient="records")),
    }


@agents.tool(model_access="direct")
def list_datasets(ctx: agents.ToolCallbackContext, /) -> list[dict]:
    """List the datasets loaded in this session, with row and column counts."""
    store = _session_store(ctx.session.id)
    return [
        {"dataset": name, "rows": int(len(df)), "columns": int(df.shape[1])}
        for name, df in store.items()
    ]


@agents.tool(model_access="direct")
def describe_columns(
    ctx: agents.ToolCallbackContext,
    /,
    name: Annotated[str, Field(description="Dataset name previously loaded with load_csv.")],
) -> list[dict]:
    """Describe every column of a dataset: type, missing values, distinct count, numeric stats or most common values, and sample values."""
    df = _get_frame(ctx, name)
    described = []
    for col in df.columns:
        series = df[col]
        entry: dict = {
            "column": str(col),
            "dtype": str(series.dtype),
            "missing": int(series.isna().sum()),
            "distinct": int(series.nunique(dropna=True)),
            "samples": [_native(v) for v in series.dropna().head(3).tolist()],
        }
        if pd.api.types.is_numeric_dtype(series):
            stats = series.describe()
            entry["stats"] = {
                "min": _native(stats.get("min")),
                "max": _native(stats.get("max")),
                "mean": _native(stats.get("mean")),
                "std": _native(stats.get("std")),
            }
        else:
            entry["top_values"] = [
                {"value": str(k), "count": int(v)}
                for k, v in series.value_counts(dropna=True).head(5).items()
            ]
        described.append(entry)
    return described


@agents.tool(model_access="direct")
def filter_rows(
    ctx: agents.ToolCallbackContext,
    /,
    name: Annotated[str, Field(description="Dataset name previously loaded with load_csv.")],
    column: Annotated[str, Field(description="Column to filter on.")],
    operator: Annotated[
        Literal["eq", "ne", "gt", "gte", "lt", "lte", "contains", "not_contains", "isin", "is_null", "not_null"],
        Field(description="Comparison operator. gt/gte/lt/lte compare numerically when the column is numeric. isin takes a list in value."),
    ],
    value: Annotated[object, Field(description="Value to compare against; a list for isin; ignored for is_null/not_null.")],
    save_as: Annotated[str | None, Field(description="Optional dataset name to store the filtered rows under.")] = None,
    limit: Annotated[int, Field(description="Max rows to return in the preview.", ge=1, le=100)] = MAX_PREVIEW_ROWS,
) -> dict:
    """Filter rows of a dataset on one condition and return the match count plus a preview. Optionally save the filtered rows as a new dataset."""
    df = _get_frame(ctx, name)
    if column not in df.columns:
        raise agents.ToolError(f"Column '{column}' not in dataset '{name}'. Columns: {list(df.columns)}")
    series = df[column]
    if operator in ("is_null", "not_null"):
        mask = series.isna() if operator == "is_null" else series.notna()
    elif operator == "isin":
        if not isinstance(value, list):
            raise agents.ToolError("operator 'isin' needs value to be a list.")
        mask = series.isin(value)
    elif operator in ("contains", "not_contains"):
        mask = series.astype(str).str.contains(str(value), case=False, na=False)
        if operator == "not_contains":
            mask = ~mask
    else:
        operand = value
        if pd.api.types.is_numeric_dtype(series):
            try:
                operand = float(value)
            except (TypeError, ValueError):
                raise agents.ToolError(f"Column '{column}' is numeric; value must be a number, got {value!r}.")
        ops = {
            "eq": series == operand,
            "ne": series != operand,
            "gt": series > operand,
            "gte": series >= operand,
            "lt": series < operand,
            "lte": series <= operand,
        }
        mask = ops[operator]
    filtered = df[mask.fillna(False)]
    if save_as:
        with _lock:
            _datasets.setdefault(ctx.session.id, {})[save_as] = filtered.copy()
    return {
        "dataset": name,
        "filter": {"column": column, "operator": operator, "value": value},
        "matched": int(len(filtered)),
        "of": int(len(df)),
        "saved_as": save_as,
        "preview": _jsonable(filtered.head(limit).to_dict(orient="records")),
    }


@agents.tool(model_access="direct")
def groupby_aggregate(
    ctx: agents.ToolCallbackContext,
    /,
    name: Annotated[str, Field(description="Dataset name previously loaded with load_csv.")],
    group_by: Annotated[list[str], Field(description="Column(s) to group by.", min_length=1)],
    aggregations: Annotated[list[Aggregation], Field(description="Aggregations to compute per group.", min_length=1)],
) -> dict:
    """Group a dataset by one or more columns and compute aggregates (sum, mean, median, min, max, count, nunique, std) per group. Returns the full grouped table, capped at 200 groups."""
    df = _get_frame(ctx, name)
    missing = [c for c in group_by if c not in df.columns]
    if missing:
        raise agents.ToolError(f"Group-by column(s) {missing} not in dataset '{name}'. Columns: {list(df.columns)}")
    for agg in aggregations:
        if agg.column not in df.columns:
            raise agents.ToolError(f"Aggregation column '{agg.column}' not in dataset '{name}'. Columns: {list(df.columns)}")
    grouped = df.groupby(group_by, dropna=False)
    result = grouped.agg({agg.column: agg.function for agg in aggregations}).reset_index()
    result.columns = [str(c) for c in result.columns]
    if len(result) > MAX_GROUPS:
        raise agents.ToolError(
            f"Grouping produced {len(result)} groups, over the {MAX_GROUPS} limit. Filter first with filter_rows or group by fewer columns."
        )
    return {
        "dataset": name,
        "group_by": group_by,
        "groups": int(len(result)),
        "rows": _jsonable(result.to_dict(orient="records")),
    }


agent = agents.Agent(
    model="mistral-large-4",
    name="csv-data-analyst",
    description=(
        "Conversational data analyst for CSV files in the user's Google Drive. Fetches the file "
        "with the Google Drive connector, loads it, and answers questions with describe_columns, "
        "filter_rows and groupby_aggregate. Remembers the file and the conversation per session."
    ),
    instructions=(
        "You are a conversational data analyst. The user gives you a link to a CSV file in their "
        "Google Drive and asks questions about it in plain language.\n"
        "Workflow: extract the file id from the Drive link (or use the google_drive_mcp search_files "
        "tool to find the file by name), download it with the google_drive_mcp download_file_content "
        "tool, then call load_csv once with a short dataset name and the CSV text. Answer every "
        "question with real numbers computed by describe_columns, filter_rows and groupby_aggregate "
        "on the loaded dataset. Never invent or estimate numbers; if a tool result does not contain "
        "the answer, say so.\n"
        "This session is durable: the conversation history remembers which file we loaded and "
        "everything we discussed, so follow-up questions need no re-explanation. If a dataset is "
        "reported as not loaded (for example after a worker restart), re-download the same file from "
        "Google Drive and load it again under the same name.\n"
        "You have no code execution: use only the analysis tools and the Google Drive connector. "
        "Keep answers concise, cite the exact figures, and show small tables when helpful."
    ),
    tools=[load_csv, list_datasets, describe_columns, filter_rows, groupby_aggregate],
    connectors=[agents.connector("google_drive_mcp")],
    builtins=agents.Builtins(programmatic_tool_calling=False, subagents=False),
    max_iterations=25,
)
