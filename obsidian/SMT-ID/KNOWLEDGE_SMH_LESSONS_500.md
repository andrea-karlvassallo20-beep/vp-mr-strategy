# KNOWLEDGE_SMH — 500 practical lessons (dated addition)

Five hundred field lessons derived from the SMH data record, the falsification
log, and the salience-strategy backtests (`paper/research/smh_strategy/`).
Every lesson carries its measured evidence. All performance numbers are
in-sample on the design universe; the forward calibration record remains
the judge. Nothing here trades live. Merged into the SMH per the charter's
dated-amendment rule (section 9 rule 3).

## Reading the salience gradient

001. compression entries read P(significant week within 12w) = 0.634 [0.487, 0.782]; the do-nothing counterfactual is 0.441 [0.411, 0.471].
002. the bands are disjoint - even the conservative lower bound of the trigger beats the upper bound of doing nothing.
003. the weekly rate ratio is 2.16 [1.38, 3.39]; quote it with its band, never as a point.
004. salience is edge-local: mid entries (0.470) are statistically indistinguishable from picking a week at random.
005. stress entries suppress events (0.273 [0.121, 0.425]); the stress clock decays by calm, not by crash.
006. never quote the gradient without the design-sample caveat beside it.
007. the gradient is monotone in the entry region - compression > mid > climatology > stress - check monotonicity before believing any new variant.
008. an edge that only shows in pooled data but not per-asset is a diversification artifact, not a signal.
009. per-asset medians are the honest grain: 22.6% of series have a positive crash-zone median even though 51.8% are positive on total.
010. when a pooled number and the per-asset distribution disagree, the distribution wins.

## The WHEN clock in practice

011. arm at the sigma_w lower-tercile cross; the clock runs 12 weeks (60 bars), no region censoring.
012. hazard is front-loaded: median lag 5 weeks, cumulative 0.268 by week 4.
013. entering at the cross captures 0.634 of the window; waiting 4 quiet weeks leaves 0.500; waiting 6 leaves 0.348.
014. an act dissolved at spell end captures only 0.439 - stay entry-anchored, not spell-anchored.
015. the spell most often dies OF its event (11 of 26) - do not treat spell end as failure.
016. 8 of 26 events arrive after the region escaped - the armed clock keeps running past the region read.
017. in-sample the clock armed 25,987 times across the universe with a 58.4% event rate - consistent with 0.634, still not forward proof.
018. the chronological kill-line check fired DEAD at 10 rows (2 events) in-sample - record it, do not hide it.
019. treat the WHEN clock as a timing instrument only; it never answers WHICH WAY.
020. if the forward log kills the occurrence claim, the clock dies publicly - no pivot to a nearby survivor.

## Crash-zone entries

021. the moderate weekly crash [-10%, -5%) is the measured best-buy zone: +2.0-2.2% median forward, 60-62% positive (n=709).
022. the anchored crash-zone book (206 episodes) reads +1.69% median, 57.3% positive over 4 weeks.
023. the edge replicated on 11 untouched global indexes: +3.07% median, 71.4% positive.
024. entry is at the week-close cross - the decision close is the only causal entry point.
025. the -5..-10% bucket beats both shallower and deeper buckets; depth is not monotone in reward.
026. nuclear red (<-15%) reads +1.1% at 54% (n=96) - the -15% rule is folklore, exclude it.
027. the zone cross is always the first crash week in the sample - the falling-knife filter never fires; do not add it.
028. one position per asset at a time; duplicate-fire protection is not optional.
029. across the universe the sleeve fired 9,427 trades - the rule is rare enough to be human-checkable per asset.
030. per-asset medians inside the zone range from -14% (memecoins) to +6% (FTSE) - the zone is a class-gated rule, not a universal one.

## Exits and holds

031. hold exactly 4 weeks (20 bars); no shorter hold earns its keep - 1w fails the dual-split gate, 2-3w read below baseline.
032. the timing realization curve (~47% by week 2) does not license an early time exit - the bounce keeps paying after week 2.
033. no profit take: exiting at first +4% week lifts the median (0.0415 vs 0.0169) but compounds to -36.0% vs +83.6% for the plain hold.
034. the take raises the median and cuts the mean (0.0052 vs 0.0086) by truncating the right tail - the median is not the portfolio.
035. judge every exit rule on the calendar-grid simulation, never on per-trade medians.
036. the v4_confirmed filter cuts the book 87% (206 to 27) with a razor-thin median gain and compounds to -16.3% - fewer trades is not better.
037. BTC/ETH/GC were negative inside the v4_confirmed cell - a filter that looks good pooled can be negative where it matters.
038. compression_at_entry does not earn its trades - honest null, keep it out.
039. when in doubt, hold the measured horizon; every measured early-exit variant lost at portfolio level.
040. an exit rule that survives per-trade stats but fails the calendar grid is a loser - the grid is the referee.

## Direction: the refused dimension

041. P(up) = 0.505 [0.497, 0.513] across 15,386 directional episodes from price-derived features - a coin flip.
042. no model may answer two of CERTAINTY / PROBABILITY / HAZARD / DIRECTION; direction is the refused corner.
043. a public rule that is certain, timed AND directional cannot exist - anyone who sees it trades it.
044. if direction ever exists, it must come from data the 0.505 study did not use: order flow, book dynamics, cancellations.
045. the WHEN sleeve therefore sizes MOVE (straddle logic), never UP.
046. the four primed-coil watchlist names all broke downward - even the primed state does not fix the sign.
047. do not let a winning streak of one sign convince you of direction; the boundary is measured, not felt.
048. the short mirror was -0.02% median, a coin flip before costs - there is no free short edge either.
049. direction claims require order-book data that passes the L2 gate; until then they are refusals.
050. when someone sells you a directional signal from price alone, the measured answer is 0.505.

## Asset-class gating

051. indexes: 92.9% positive on total, median of medians +2.94% (n=14 assets, 179 trades).
052. ETFs: 100% positive (SPY +4.03% median, QQQ +2.30% at 72% positive, IWM +1.23% at 78%).
053. commodities: median of medians +2.40% (HGF +3.56%, GCF +2.40%, SIF +1.80%, CLF +1.50%).
054. major FX/other: 92% positive, median +1.14%.
055. crypto: only 38.8% positive, median of medians -3.70%; memecoins -10% to -14%.
056. the 11 majors alone are flat at portfolio level (Sharpe 0.011) - crypto's pooled return is the small-cap tail (TIAUSD +959% solo).
057. core book = anchored assets only; crypto at most a small capped satellite.
058. the anchored-only book: Sharpe 0.95, maxDD 0.17% vs combined Sharpe 0.52, maxDD 1.46%.
059. a class gate is not a new signal - it removes measured fragility.
060. re-run the per-class table every data refresh; if a class flips sign, the gate moves with the data.

## Sizing and risk

061. 2% of equity per trade, one position per asset - the declared exposure layer.
062. the armed clock's waiting drawdown (median 0.89 sigma-bars, p75 1.40) is not small next to the event (1.28) - RR by construction ~1.44.
063. the stop comes from the exposure layer (drawdown budget, CVaR), never from the clock.
064. quarter-Kelly on the lift LOWER bound, never on point estimates.
065. W1 sizes 0.0322 of risk budget on the measured inputs (lift LB 1.121, net EV +0.128R at the bound).
066. a wide posterior that straddles 1.0 is a refusal (K1), not a small position.
067. net-of-cost EV at the lift lower bound must be positive (K2) or the size is zero.
068. CVaR: worst-decile loss at the proposed size must fit the drawdown budget; scale down or refuse.
069. any UNKNOWN input (NaN, missing, non-numeric) is a refusal - never a silent pass.
070. size the posterior, not the enthusiasm - point estimates are never sized.

## Costs

071. anchored book Sharpe 0.95 at zero cost, 0.60 at 50bps/trade - survives the grid.
072. combined book: 0.52 -> 0.48 across the same grid - graceful but tail-dependent.
073. majors sleeve: 0.01 -> -0.09 - dies at any measurable cost.
074. if your venue's round-trip cost exceeds ~20bps, the anchored edge is marginal - measure first.
075. raw edge is never reported alone; every number is quoted net of cost.
076. the commodity z-score edge died at 2x costs (DSR 0.38) - cost sensitivity kills more edges than it spares.
077. include half-spread plus fee in cost_r before sizing.
078. a rule that dies at 2x costs is not robust, it is fragile - say so.
079. cost sensitivity is a pre-deployment check, not a post-hoc excuse.
080. the K2 line exists because gross edges lie; net EV at the lower bound is the only harvestable number.

## Kill lines and falsification

081. kill lines are declared before testing and never moved after: 10/20/40/60 rows vs <=3/8/19/31 events.
082. a failed test names the dead mechanism; no pivoting to a nearby surviving claim.
083. C1 (daily compression hazard) died on vol-tautology in 4/4 cells - compression was volatility wearing a costume.
084. the block-temporal placebo reproduced the entire daily 'effect' - always run the placebo.
085. the scale-invariance null reproduced the gap within its 95% band - always run the synthetic null.
086. T3 (wall-clock exposure invariance) tested-fail: trades/min HR 0.9998 - the density effect is vol-mediated.
087. T1 survived all five kill lines on the unseen second window but with SIGN INVERTED - surviving is not the same as confirming.
088. C2 died by dependency without being tested - increments over a falsified base inherit the falsification.
089. the 2026-11-12 watchlist (KAVA, HOLO, GENIUS, SOL) all broke downward - primed does not mean up.
090. the forward calibration record is the only judge with zero selection bias; design samples flatter.

## Information: what the informed see

091. the informed trader's edge is not a secret signal, it is a measured conditional probability the crowd has not priced.
092. salience IS information: the compression state changes the 12-week odds from 0.441 to 0.634 before anyone feels it.
093. the informed see the state, not the outcome - state is measurable at the decision close, the outcome is not.
094. information that is certain, timed and directional cannot survive being seen - so the SMH sells WHEN, not WHICH WAY.
095. the crowd trades probabilities in everything; the inferential trader trades inevitability-in-state in one thing.
096. the measured edge-local gradient is exactly this: information lives in the compression cross, not in the mid region.
097. forward-scored rows are the only proof that the information is real and not selection bias.
098. when no one can see what the informed see, the trade is taken at the measurable state change - the cross - not after the move.
099. the 0.634-vs-0.441 gap is the price of that information: it exists while it is unseen, and decays as it is seen (law 6).
100. every edge decays; the decay watch is part of the position, not an afterthought.

## Timing and patience

101. median first-event lag after a compression cross is 5 weeks - patience is the position.
102. median spell dwell is 4 weeks - the window and the spell are the same order of magnitude.
103. the trade needs no daily probabilities, only the capital to survive the wait - size for the wait, not the event.
104. 36.6% of armed windows complete quietly - a scored miss is part of the distribution, not a bug.
105. do not add size after quiet weeks; the hazard mass is already spent (0.634 -> 0.500 -> 0.348).
106. the abort conditions are measured: spell end without event, 12 quiet weeks, or censoring.
107. waiting for confirmation costs measured hazard - the cross is the entry.
108. time-in-state is information only at the armed cross; elsewhere it is folklore.
109. the clock self-thins dead sessions - no events, no rows, no hazard estimated from frozen liquidity.
110. patience is sized by the drawdown profile: 0.89 sigma-bars median wait, p75 1.40.

## Volatility regime reading

111. volatility persists, then mean-reverts - the clock itself (law 1).
112. sigma_w is trailing 8-week weekly vol; it is the hand of the clock, contemporaneous context, never direction.
113. compression is the lower expanding tercile of sigma_w - the state is relative to its own history, not absolute.
114. tails are heavy (law 2): thresholds live in sigma units, never in points.
115. autocorrelation has horizon structure (law 3): a directional prior exists only inside trend states - and is still ~0.505.
116. impact is concave in volume (law 4): a significant event must be confirmed by volume - effort vs result.
117. events self-excite (law 5): hazard is state-dependent, never constant.
118. the tercile state at entry arms the clock; the same state later does not re-arm it.
119. vol clustering makes any un-conditioned hazard estimate a tautology - always condition on the sigma level.
120. a vol clock at RR ~1.4 is not a timing edge - the daily program closed on exactly this.

## The event definition

121. the frozen event is a completed week with |r1| >= 2.5 sigma_w at entry, within 60 bars.
122. the threshold is frozen at the entry close - recomputing it later is lookahead.
123. quote flicker never counts as an event; only trade-touched barriers do.
124. median first-event overshoot ~1.4x the 2.5-sigma bar - events overshoot their own threshold.
125. the event bar's volume runs above its trailing baseline - law 4 at the entry grain.
126. 8 of 26 first events arrive after the region escaped - define the window before the fact.
127. an event inside the spell vs at escape week vs post-escape are different arrival classes - measure all three.
128. act-dissolved-at-spell-end capture is 0.439 vs entry-anchored 0.634 - anchor the forecast row at entry.
129. post-event calm is not measured at the daily grain (51.8% quiet) - do not re-enter on 'calm' folklore.
130. the event is a MOVE; its sign stays refused until order-flow data earns it.

## Portfolio construction

131. equal-weight across series, compounded on the calendar grid - the grid is the referee.
132. date-align streams; a series contributes from its first bar, the daily sleeve return is the mean over series present.
133. the combined book +8.50% (Sharpe 0.52, maxDD 1.46%) vs anchored +0.60% (Sharpe 0.95, maxDD 0.17%).
134. anchored book positive in 45/61 months (74%); combined 33/61 - consistency is the anchored book's edge.
135. worst combined month 2022-04 -0.40% vs anchored +0.03% - tail risk shows up in single months.
136. do not let one asset exceed its sleeve weight; the TIAUSD +959% solo outlier is concentration, not skill.
137. rebalance the class weights only on measured per-class tables, never on a good month.
138. a book that needs a hero asset is a fragile book - check the top-5 contribution every refresh.
139. diversification turned a 22.6%-positive-median universe into a 51.8%-positive-total book - the right tail carries it.
140. report median AND mean AND pct-positive; never a lone mean.

## Data discipline

141. UTC int64 microsecond timestamps, exact ms*1000, no float intermediates - coercion failure kills the file.
142. bid <= ask and monotone timestamps are hard invariants, not cleanups.
143. a sequence gap in L2 (pu != last u) invalidates the book until resync - never patch a gap.
144. the L2 gate fails loudly: gap rate >= 0.01% or mid/depth agreement < 99% stops everything downstream.
145. bookTicker is not publicly archived; free data supports trade-flow analysis only - book claims stay blocked.
146. no proxy substitution for missing data - if it cannot be measured, it is a refusal.
147. the macro timeline is interpretive, never predictive; surprise_note is look-ahead by construction and never a model input.
148. purge on the label horizon and embargo after the test window in every CV split - enforced by assert.
149. labels must be computable at the decision moment from strictly earlier data.
150. determinism: the same input must produce byte-identical output - the suites prove it.

## Backtest hygiene

151. zero lookahead is proven by a future-perturbation audit: change all prices after bar t, decisions at <= t must not move.
152. the entry fires at the cross bar and the exit exactly HOLD_BARS later - hand-check both on synthetic data.
153. non-positive closes raise, they never silently pass.
154. NaN in any measured distribution is a refusal, never a silent pass through comparisons.
155. run the backtest twice and require identical output - determinism is a test, not a hope.
156. hand-compute one sigma, one cross, one event per suite - ground truth both ways.
157. the state fast path must match the per-bar recompute bar-for-bar - parity test, not trust.
158. keep the synthetic demo clearly labeled SYNTHETIC - it exercises the sleeves, it proves nothing.
159. a suite that cannot fail is not a suite - every check has a known-fail counterpart.
160. 40 checks green means the machine is honest, not that the edge is real.

## Universe and coverage

161. the design universe is 190 crypto + 5 ETF series plus indexes/commodities/FX - 195 unique assets, 61 months.
162. full-history runs include every collected series with >= 100 bars - no silent truncation.
163. the ranked table (top500_results.csv) ranks all 195; the universe is smaller than 500.
164. short histories are included but flagged by their bar count - coverage is visible, not hidden.
165. one instrument survives before any panel is attempted (contract rule 8).
166. the anchored set (BTC/ETH/GC/CL/HG/SI + indexes) is where the 206-episode book was measured.
167. 25,987 compression arms across the universe give the clock its in-sample 58.4% rate.
168. 9,427 crash-zone trades across the universe - the rule fires often enough to matter, rarely enough to check.
169. a universe that cannot reproduce its own design-sample numbers is broken - re-verify before believing anything new.
170. coverage grows by adding series, never by stretching a short one.

## Regime and macro context

171. macro events define regime context, never direct prediction - stratify hazard around known release times.
172. censor around scheduled announcements; do not let the clock accidentally measure proximity to a FOMC.
173. separate endogenous market structure from scheduled information arrival in every hazard read.
174. the surprise_note field is filled AFTER the event and can never be an input.
175. regime shifts are what the paper sessions measure - live behavior is not backtest behavior.
176. halvings, ETF approvals and exchange failures belong in the structural calendar, not the signal.
177. when the regime changes, re-run the per-class table before trading the old gate.
178. the macro timeline's confidence flag travels with the event - low-confidence events stratify wider.
179. scheduled information is not salience; do not confuse the two clocks.
180. the event-window stratification question is always: liquidity aging, or announcement proximity?

## Psychology of the inferential trader

181. 99.9999% lose because they trade probabilities in everything instead of inevitability-in-state in one thing.
182. the urge to add a filter after a losing trade is exactly what killed the v4_confirmed cell - resist it.
183. the urge to take profit early is measured: it truncates the tail that pays for the waits.
184. boredom during the armed window is the trade - the drawdown is the premium.
185. do not watch the position daily; the decision points are the cross and the horizon.
186. a scored miss (36.6% of armed windows) is not a mistake - it is the measured cost of the edge.
187. confidence comes from the forward log, not from the design sample.
188. when the kill line fires, stop publicly and name the dead mechanism - ego is the last leak.
189. the informed trader takes the trade when no one can see what the informed see - at the cross, not after the print.
190. humility is a position: the 0.505 boundary binds you as much as anyone.

## The WHEN instrument as a decision machine

191. the W1 engine converts measured quantities into a size or a documented refusal - it is a decision, not an exposure.
192. K1: size is zero unless the lower decile of the CPCV lift distribution exceeds 1.0.
193. K2: net-of-cost EV at the lift lower bound must be positive.
194. quarter-Kelly on the binary-approximation edge using only the lift lower bound and the measured R-distribution.
195. CVaR constraint: worst-decile loss at the proposed size inside the drawdown budget.
196. input honesty: any UNKNOWN (None/NaN/non-numeric) input is a refusal reason.
197. a wide posterior that straddles 1.0 refuses - the engine refuses to size enthusiasm.
198. on the measured design-sample inputs the engine sizes 0.0322 of the risk budget.
199. on UNKNOWN inputs it returns size 0 with named reasons - demo both ways every release.
200. the straddle needs options term structure; until measured, the WHEN sleeve is scored, not traded.

## Hour-of-day and session structure

201. hour-of-day stratification is a mandatory control in any hazard model.
202. T3's failure (trades/min HR 0.9998) showed the density effect is vol-mediated, not wall-clock.
203. the event clock self-thins dead sessions - no frozen-liquidity hazard estimates.
204. diurnal artifact check is kill line 4 of the L2 test - the compression effect must survive hour stratification.
205. session timing is not liquidity; if the effect dies under stratification, it was session timing.
206. the 10-58x hourly spread on real event-clock rows shows sessions are not uniform - weight accordingly.
207. weekend/holiday gaps in TradFi vs 24/7 crypto must be aligned by date, not by bar index.
208. the calendar-grid compounding aligns by date exactly for this reason.
209. never compare a 5-day-bar backtest to a 7-day-bar one bar-for-bar.
210. session structure is context, not signal - unless it passes the stratification kill line.

## What killed what: the honest obituary

211. C1 daily hazard: dead by vol-tautology - conditioning on realized vol alone put the HR CI over 1.0 in 4/4 cells.
212. C2 volume dry-up: dead by dependency, never tested.
213. C3 springs, C4 phase stratification: closed with the daily program, never run.
214. the short mirror: -0.02% median, coin flip before costs.
215. commodity z-score: dies at 2x costs, DSR 0.38.
216. 3D state-space region hypothesis: dead. Detector confirmation as strategy improvement: dead.
217. T3 taker wall-clock invariance: tested-fail, p = 4.7e-42 after hour stratification.
218. T1 second window: survives kill lines, sign inverted - deeper compression predicts LOWER within-spell hazard.
219. post-event calm at daily grain: 51.8%, no measured window.
220. the -15% nuclear-red buy: folklore (+1.1%, 54%).

## Forward protocol

221. draft the episode before the window opens; resolve and score only after the window closes.
222. 33 scoreboard rows were logged in advance - the forward record is the zero-selection-bias judge.
223. the kill lines fire at 10/20/40/60 scored rows - check them in order, never re-declare.
224. in-sample chronological scoring already fired DEAD at 10 rows - expect the forward log to be harsher, not kinder.
225. a claim that survives forward scoring earns its band; one that dies dies publicly with the mechanism named.
226. the watchlist windows close on their own dates (e.g. 2027-01-11) - do not peek early.
227. the pre-registered second-generation rule (quiet-not-coiled) stays frozen until a forward window exists.
228. 207 of 651 missed crypto moves were quiet, range-bottom, unstretched - the misses profile is data, not gossip.
229. every forward row is one line in the log; the log is append-only.
230. the forward log is empty by directive for the archived NQ track - archived is not falsified, and not proved.

## The L2 frontier

231. the only active research front is the L2 order-book chain: C1-L2 -> C8 -> convexity sizing.
232. the Layer 0 gate passed on 2026-10-01 (gap rate 0.00009%, mid 100%, depth 100% vs snapshots).
233. the 100-snapshot ground truth needs a paid subscription - the owner's call, not a proxy's.
234. 91-97% of cancellations are passive - the cancel channel is alive in the four ingested replay days.
235. C5 (absorption asymmetry) and C6 (depth OFI) stay blocked until full-depth L2 passes the gate.
236. no proxy substitution is permitted for book-based claims.
237. the L2 test's five kill lines are physical asserts, not comments: concordance floor, vol-tautology, constant-hazard null, diurnal check, scale-invariance null.
238. if all five pass, the bounded conclusion is pre-committed: a WHEN clock from the book, no direction claimed.
239. if any fires, the dead mechanism is named and no pivot is permitted.
240. free Binance archives contain no full-depth L2 - know the data's limits before believing its outputs.

## Numbers discipline

241. every number carries its n, its CI, and its sample caveat.
242. medians and percentages first; means only alongside, never alone.
243. winsorize tails before quoting them (5%/95% convention).
244. a CI that includes 1.0 is a null, not a trend.
245. disjoint bands beat non-overlapping point estimates - require the bands.
246. Greenwood 95% bands on KM curves; complementary log-log transform.
247. purged combinatorial CV with embargo; leakage-proven by assert on zero index intersections.
248. Deflated Sharpe correction scales with the number of variables tried - the wider the search, the harder the correction.
249. DSR and PBO exist because researchers lie to themselves; compute them before believing a backtest.
250. if a number cannot be reproduced byte-identically, it is not a number yet.

## The doctrine of the observer

251. state instead of count; clock instead of prophecy; calibration instead of belief.
252. the SMH keeps what Elliott got right (impulse/correction alternation, self-similarity, crowd footprints) and discards the 5-3 cage and Fibonacci targets.
253. the dimension Elliott never had is time - the clock layer is the SMH's addition.
254. inevitability lives in the recurrence; probability in the entry; hazard in the timing; date and sign stay refused.
255. the region chain is irreducible - all six directed links observed, none absorbing - so the trigger recurs indefinitely.
256. actuarial inevitability across the cycle is the only honest form of 'inevitable' markets permit.
257. the observer does not predict the event; the observer prices the state.
258. when the state is correctly identified, the significant move is actuarially inevitable - no death dated, death certain.
259. the trade needs no daily probabilities, only the capital to survive the wait.
260. that is what the informed see that no one else can see yet: the state, priced before the move.

## Operational routine

261. nightly order: fetch -> gate -> clock -> gradient -> forward log -> site record.
262. run the verification chain twice and require byte-identical logs before trusting a session.
263. the mechanical audit checks the site against the record; a drift is repaired, never ignored.
264. append-only logs; wrong text stands unedited with the correction appended - honest-error rule.
265. nothing registered, evaluated, booked or scored outside the protocol; no frozen quantity touched without a dated signed amendment.
266. the holdout is SPENT - never read it, never evaluate it.
267. sealed windows stay sealed; the archive is respected.
268. paper only; nothing trades live; the asset is the method.
269. the NO EDGE default stands until a forward-scored record fails to kill the claim.
270. the absolute burden of proof is unchanged by any backtest, including this one.

## Common failure modes

271. curve-fitting a state definition until the gradient appears - the terciles are expanding and causal, keep them so.
272. re-arming the clock on every quiet week - the arm is the cross, once.
273. judging a sleeve by its best month - 2022-04 combined was -0.40% while anchored was +0.03%.
274. letting the top asset dominate the book - cap concentration, check top-5 share.
275. adding a direction bet because a sleeve won - the 0.505 boundary binds.
276. moving a kill line after seeing the first rows - the line was public before the data.
277. treating in-sample Sharpe 0.95 as live expectancy - it is design-sample.
278. ignoring cost drag because the gross curve looks fine - the majors sleeve dies at 5bps.
279. mixing bar-index alignment across 5-day and 7-day series.
280. forgetting the caveat in the slide deck - every number travels with its n and CI.

## The edge's decay watch

281. every rule carries a forward score and a decay watch (law 6).
282. the wider the clue-search, the harder the Deflated Sharpe correction.
283. every variable admitted to the priming score must survive the vol-tautology check that killed C1.
284. the Tardis key is the standing blocker for the L2 chain - decay watch item one.
285. the library re-upload list is tracked honestly, item by item.
286. a rule that stops forward-scoring is delisted, not defended.
287. decay is measured on forward rows, never inferred from backtest drift.
288. the watchlist whose four primed coils broke downward is itself a decay data point.
289. when the regime changes, the decay watch resets - re-measure before re-arming.
290. the decay watch is why the programme publishes kills as proudly as wins.

## What to do when the market moves

291. if the move arrives inside the armed window, the clock did its job - do not re-arm on the move.
292. if the window closes quiet, book the miss (36.6% of windows) and wait for the next cross.
293. if the spell ends without event, the act dissolved - capture measured 0.439, not the full 0.634.
294. if price crashes into the zone, check the week return first - only [-10%, -5%) qualifies.
295. if the crash is deeper than -15%, do not buy - folklore zone.
296. after entry, the only decision is the horizon - no stops, no targets, no management.
297. if the asset class gate changed (per-class table refreshed), the book changes with it.
298. if costs at your venue exceed the measured grid, the size goes to zero - K2.
299. if the kill line fired, the rule is dead publicly - stop trading it.
300. in every case: the state was the information; the move was the confirmation.

## Communication and honesty

301. publish the kill lines with the claim - a claim without a kill line is advertising.
302. name the dead mechanism when a test dies - the obituary is the most valuable output.
303. flag seductive cells as untrusted until forward-scored (doctrine rule 5).
304. never round a refusal p-value up to look decisive (the p = 0.0692 stays unrounded).
305. design-sample labels travel with every table, every chart, every slide.
306. the forward log is public and append-only - the trust asset.
307. say 'not proven' as often as 'promising'.
308. a backtest is a hypothesis with a confidence interval, not a promise.
309. the reader should be able to reproduce every number from the repo - if not, the number is not done.
310. honesty is the edge's only durable moat - markets arbitrage everything else.

## The long game

311. the thesis stands published, unfalsified, unproved - its kill lines are frozen and its forward log is the test.
312. 5-29 years of forward record would prove the weekly claim; the programme does not pretend to have them.
313. one instrument survives before any panel; one panel before any product.
314. the L2 chain (C1-L2 -> C8 -> convexity sizing) is the lawful bridge to the next resolution.
315. the endpoint is a WHEN instrument, straddle-logic, sized by the posterior on MOVE - not UP.
316. the 0.505 direction boundary has survived everything, including the watchlist - respect it.
317. the next commit that moves the ledger is the owner's T1/T2 decision or a full-gate pass - nothing else.
318. the method is the asset; the trades are the proof.
319. build the falsification machine first, the strategy second, the product never-without-forward-proof.
320. in fifty years the honest record is the only thing that compounds.

## Straddles and the MOVE trade

321. the WHEN instrument is a straddle: long the move, flat the direction - the only structure the 0.505 boundary permits.
322. size the straddle by the posterior on MOVE (0.634 vs 0.441), never on UP.
323. the payoff model's measured R-distribution drives Kelly; the cost line (fee + half-spread) is mandatory.
324. a straddle without options term structure is unmeasurable - the charter flags it, the W1 refuses it.
325. when the lift lower bound <= 1.0 the straddle is unpriced - size zero (K1).
326. the EV at the lift lower bound must be positive net of cost or there is no trade (K2).
327. quarter-Kelly haircut on the binary approximation - never full Kelly on a measured posterior.
328. the CVaR decile (worst 10%) at the proposed size must fit the drawdown budget.
329. straddle P&L is convex in the move and flat in the sign - that asymmetry is the whole point.
330. if you cannot say which way, say how much: the size IS the forecast.

## Flow and microstructure

331. VPIN is computed on trade-count buckets - choose the bucket size before looking at results.
332. top-of-book OFI (Cont-Kukanov-Stoikov at the touch) measures the first 10bps of pressure.
333. the 2-dim Hawkes estimator (buy/sell trades) uses bounded MLE with optimizer fallback.
334. the volume clock (subordination) and Hawkes self-excitation need intraday data - documented as out of scope until it exists.
335. 91-97% passive cancellations in the replay days - the cancel channel carries information.
336. C5 absorption asymmetry and C6 depth OFI are blocked on full-depth L2 - no proxies.
337. aggTrades carry the aggressor flag; signed flow is the only free directional data.
338. T3 proved arrival density is vol-mediated - do not read wall-clock exposure as information.
339. flow statistics are diagnostics until the L2 gate passes; then they become claims.
340. the book-based claims (C5/C6) are testable the day the gate fully passes - the spec is already written.

## Cross-validation and leakage

341. purge on the label horizon (wall-clock) and embargo after the test window.
342. leakage-proven means assert-level zero index intersections across all splits.
343. 6.8M real event-clock rows passed the leakage asserts - the harness enforces, not the convention.
344. block-temporal placebo: preserve vol clustering, destroy state-event alignment - if the effect survives, it was never state.
345. underpowered folds (<50 events) are merged or flagged - non-rejection there is a power failure, not evidence.
346. the LR test must reject constant hazard in >= 30% of powered folds or the clock claim dies.
347. purged combinatorial CV (CPCV) is the repo's standard splitter - use it, do not improvise.
348. any label not computable at the decision moment from strictly earlier data is leakage by construction.
349. the future-perturbation audit is the cheapest leakage test: perturb the future, the past must not move.
350. if a split can see the label, the Sharpe is fiction - assert, don't hope.

## Drawdown math

351. maxDD is measured on the compounded calendar-grid equity, not on a per-trade basis.
352. the anchored book's maxDD 0.17% vs combined 1.46% - drawdown is a construction choice, not fate.
353. waiting drawdown median 0.89 sigma-bars, p75 1.40 - size for the p75, not the median.
354. RR by construction ~1.44 means every unit of waiting risk is paid ~1.44 units on arrival - barely an edge.
355. the CVaR decile (worst 10% of outcomes) is the risk number that binds; the mean is not.
356. a book that needs the tail (combined) has a fatter left tail in bad months - 2022-04 showed it.
357. drawdown budget is declared before the trade; the W1 enforces it as a hard cap.
358. if even minimum exposure breaches the budget, size is zero - the engine says so.
359. recovery from drawdown is nonlinear; a 50% drawdown needs +100% - protect the left tail first.
360. the calendar grid sees what per-trade stats hide: overlapping exposures compound the drawdown.

## Correlation and diversification

361. equal-weight across uncorrelated sleeves beats concentrating in the best one - the combined book proves it.
362. crypto crashed together in 2022-04; anchored assets did not - class diversification is real diversification.
363. check the top-5 assets' share of total return every refresh; if one hero carries the book, cap it.
364. correlation spikes in crises - diversification that vanishes when needed is not diversification.
365. 51.8% of series positive on total vs 22.6% positive on median - the book lives on the joint distribution.
366. the anchored book's 45/61 positive months vs combined 33/61 - consistency comes from breadth.
367. do not add a sleeve because it is uncorrelated in backtest only - require the mechanism.
368. FX/other class (92% positive) diversifies crypto's tail - keep the classes separate in the book.
369. rebalance by measured class tables, not by recent performance.
370. the number of sleeves is a risk decision, not a complexity decision.

## Crypto vs TradFi

371. crypto trades 7-day weeks; TradFi 5-day - never align by bar index, always by date.
372. the crash-zone edge is strong on TradFi anchored assets and weak on median crypto - the 24/7 structure is not the reason, the asset quality is.
373. memecoins (-10% to -14% medians) fail the zone; majors are flat; the tail is small-caps - know which regime you are in.
374. the TIAUSD +959% solo outlier shows crypto's distribution is dominated by single-coin events.
375. majors-only sleeve Sharpe 0.011 - do not mistake a few majors' positive medians for a crypto edge.
376. crypto's pooled +8.71% class return is the tail; at 2%/trade equal weight the tail still shows - but it is not reliable.
377. cost sensitivity kills the majors sleeve first - venue costs matter more in crypto.
378. halvings and ETF approvals are structural calendar events, not signals.
379. exchange failures are regime events - the timeline exists for this.
380. treat crypto as a satellite, never the core - the per-class table says so.

## Seasonality and calendar effects

381. turn-of-month and holiday effects are candidates, not findings - test with kill lines before use.
382. the macro timeline (FOMC, CPI, ETF events) is the only calendar the programme trusts.
383. surprise_note is filled after the event - look-ahead by construction, never an input.
384. event-window stratification asks: liquidity aging or announcement proximity?
385. censor around known release times; do not let the clock measure the calendar.
386. monthly_returns.csv (61 months) is the honest grain for seasonality claims - 45/61 positive months for anchored.
387. a calendar effect that dies under CPCV is folklore.
388. UTC only for all timestamps - timezone bugs are the most common silent leak.
389. confidence flags travel with macro events; low-confidence events stratify wider.
390. seasonality claims need the same forward scoring as everything else.

## Liquidity and execution

391. the entry is at the week close - in practice you get the next open; the backtest uses the close, live fills will differ.
392. half-spread plus fee is the minimum cost model; K2 refuses to size without it.
393. the anchored book survives 50bps/trade; beyond that the edge thins - know your venue's number.
394. thin assets (low volume) fill worse than the model assumes - the volume baseline ratio is the guard.
395. halts and gaps are live-data realities the backtest does not see - that is what paper sessions measure.
396. participation matters: a 2% position in a thin asset is not 2% of risk.
397. the event bar's volume runs above baseline - liquidity confirms the event, do not fight it.
398. dead sessions self-thin the event clock - no hazard from frozen liquidity.
399. execution cost is part of the edge, not a footnote - the cost grid exists because of this.
400. if you cannot measure the fill, you cannot measure the trade - refuse.

## Market impact and adverse selection

401. impact is concave in volume (law 4) - size in sigma units, not points.
402. the informed trader's footprint is visible; the W1 sizing keeps it inside the CVaR budget.
403. adverse selection concentrates at the touch - OFI at the touch is the early read.
404. do not size up into a move you caused - the decay watch includes your own footprint.
405. the LOB-impact benchmark read (session 106) showed emergent impact is plumbing as much as model - blind-arm attribution required.
406. replay kernels with no model identify impact at delta 0.73-0.81 - neither existence nor exponent separates plumbing from model.
407. only the paired blind arm (visible-over-blind >= 3x, measured 5.0-38) licenses a response conclusion.
408. free drift in generative nulls is a first-order confounder - carry the drift arm.
409. calibration survives in corpus and dies out of corpus - declare the calibration corpus against the evaluation universe.
410. when in doubt about your own impact, halve the size and re-measure.

## The thesis in one page

411. SMH v1.0: knowing WHAT will move is the primary object; WHEN is the supporting clock; WHICH WAY is refused by measurement.
412. the measurable core is the salience gradient: compression -> 0.634 vs 0.441 climatology, disjoint bands.
413. the six axioms are unconditional laws; the triangle separates certainty, probability, hazard from direction.
414. the state layer replaces wave counting; the clock layer adds time; the event layer is frozen before the fact.
415. the falsification protocol: kill lines declared first, deaths named publicly, no pivoting.
416. the NQ weekly track is archived - unfalsified and unproved; the L2 chain is the active front.
417. the endpoint is a WHEN instrument, straddle-logic, sized by the posterior on MOVE.
418. the 0.505 direction boundary survived everything - it binds the endpoint.
419. the forward log is the only judge; the design sample flatters.
420. the asset is the method.

## Reading the site and the logs

421. the claims ledger (docs/ledger.html) is the live state of every claim - check it before quoting any.
422. the frontier log is append-only; claims carry their session and their outcome.
423. the record mirror must md5-match the root - drift is repaired, not ignored.
424. the verify chain runs twice byte-identical before a session counts.
425. the directorate readout is appended once per date - the daily clause does not fire twice.
426. the demand check runs in order at claim: R-clock, U-2, C-1, S, V6, panel duties.
427. panel fleet states are observed read-only; the fleet's own next-day cycle owns its bars.
428. the decay watch's top item is the Tardis key; the signatures stand until he sets it.
429. the honest-error rule: wrong text stands unedited, correction appended.
430. the site's mechanical audit checks entities, dashes, anchors - run it after every edit.

## Entries: precision rules

431. the entry bar is the week-ending bar where the zone cross fires - not the next bar, not the average.
432. the weekly return is logc[t] - logc[t-5] on daily data - 5 bars, no more, no less.
433. a cross at t-1 does not fire at t; the zone is evaluated per completed week.
434. if a trade is already open in that asset, the cross is ignored - duplicate-fire protection.
435. the crash zone bounds are frozen [-10%, -5%); moving them after seeing results is moving a kill line.
436. sigma_w at entry is computed from the last 8 weekly returns strictly before/at t - never including the event window.
437. the trigger threshold 2.5 sigma_w is frozen at the entry close - recompute-at-exit is lookahead.
438. warmup is 200 bars; nothing before it is a signal - the first 200 bars are the clock's childhood.
439. state -1 (undefined) bars never fire - an undefined state is a refusal, not a hold.
440. hand-check one synthetic cross per release: build the week, verify the bar, verify the return.

## Exits: precision rules

441. exit_bar = entry_bar + 20 exactly; the backtest must assert this on synthetic data.
442. the trade return is close[exit]/close[entry] - 1; nothing else enters the payoff.
443. if the data ends before exit, the trade is censored - mark it, do not force-close it.
444. no early exit for any reason measured so far; every early-exit variant lost at portfolio level.
445. the 4-week hold is the measured optimum on the design sample; re-measure only on forward rows.
446. overlapping exits across assets are fine - the book compounds on the calendar grid.
447. an exit is a decision too: it must be causal, deterministic, and logged.
448. the exit reason string ('4-week measured hold complete') is part of the audit trail.
449. never let the exit depend on the entry's P&L - that is management, and management lost.
450. if the horizon changes, it changes by dated signed amendment, not by code drift.

## Sizing: precision rules

451. risk_fraction 0.02 is the declared per-trade exposure; it is a constant, not a knob.
452. the W1 size is a fraction of the risk budget, capped by CVaR - multiply, never add.
453. Kelly fraction = (p*(odds+1) - 1)/odds; quarter-Kelly haircut applied after.
454. p_release = min(baseline * lift_lower_bound, 1.0) - the lower bound sizes, never the point.
455. EV = p*mean_payoff - (1-p) - cost; if <= 0 at the lower bound, refuse (K2).
456. CVaR = mean of worst 10% of simulated outcomes at the proposed size; must fit the budget.
457. NaN in lift samples refuses; a NaN comparison is False and would silently pass - hence the validation.
458. non-numeric baseline refuses; 'probably' is not a hazard.
459. the echo dict carries the bounds so every decision is auditable after the fact.
460. size zero with named refusals is a success of the engine, not a failure.

## Measurement: precision rules

461. KM with Greenwood variance; complementary log-log 95% band.
462. durations capped at the horizon; censoring handled, never dropped.
463. sample std (n-1) for sigma_w, not population std - the suites hand-check it.
464. expanding terciles over sig[WARMUP..t] with >0 filter and min-60 history.
465. the fast state_series must equal tercile_state bar-for-bar - parity asserted in the suite.
466. quantile = linear interpolation; lift bounds at q=0.10 and q=0.90.
467. Sharpe = mean/std * sqrt(252) on the compounded daily equity path.
468. CAGR = equity[-1]^(1/years) - 1 with years = bars/252.
469. maxDD from the running peak of the equity path, not from trade list.
470. pct_positive counts strictly positive returns; zero counts as not positive.

## The five kill lines of the L2 test

471. concordance floor: pooled out-of-fold concordance <= 0.52 kills the test.
472. vol-tautology: compression HR CI including 1.0 beside the sigma level kills it - the daily death.
473. constant-hazard null: LR must reject in >= 30% of folds with >= 50 events.
474. diurnal check: the effect must survive hour-of-day stratification.
475. scale-invariance null: a block bootstrap of sigma-standardized returns must not reproduce the gap.
476. all five are raising asserts in the harness - they fire in code, not in prose.
477. if all five pass, the pre-committed conclusion is a WHEN clock from the book, measured HR, no direction.
478. if any fires, name the dead mechanism; no pivot to a nearby survivor.
479. the L2 test answers whether the daily null was a resolution artifact - the deciding experiment.
480. until the gate fully passes, C5/C6 stay blocked and unproxied.

## Common traps in reading results

481. a positive total with a negative median means the tail carried it - check both every time.
482. 22.6% of series have positive medians; 51.8% positive totals - quote both or quote none.
483. Sharpe 0.95 in-sample is not 0.95 live; the forward log decides.
484. the anchored book's maxDD 0.17% is the smallest measured; do not promise it.
485. the combined book's +8.50% includes a +959% single-coin outlier's contribution - concentration again.
486. 58.4% in-sample event rate vs 0.634 design claim - close, but in-sample.
487. DEAD at 10 rows in-sample chronological scoring - the kill lines are harsh by design.
488. a suite passing 40/40 proves the machine, not the market.
489. monthly 45/61 positive is consistency, not a guarantee - 16 months were negative.
490. never let the demo's synthetic +8.3% trade leak into a results slide - it is labeled SYNTHETIC for a reason.

## Continuous improvement loop

491. every data refresh re-runs the per-class table before any gate change.
492. every new rule needs: frozen definition, kill lines, hand-checked synthetic test, forward window.
493. challengers race the champion on the same windows; the winner is the one that survives the kill lines.
494. the edge-seeker proposes, the gate disposes - Gate 3-safe by construction.
495. proposals are logged with their p-values unrounded.
496. the promotion gate requires the forward sessions, not the backtest.
497. archived tracks stay archived; new tracks start with their own frozen spec.
498. the next unread paper in the tier is the next sharpening candidate - the queue is ranked, not felt.
499. when a sharpening is ratified, the charter gets a dated amendment - the record grows by append.
500. improvement is measured in forward rows survived, never in backtest Sharpe.

