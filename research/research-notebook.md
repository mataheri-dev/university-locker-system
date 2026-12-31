# Research notebook · architecture

**2026-12-30 · Mission 01 · Design entry**<br>
[Approved topic and evaluation plan](research-question.md) · [Architecture](../docs/architecture.md) · [Scenarios](../docs/specifications/quality-attribute-scenarios.md)

## Predictions and counterexamples

| Question | Architectural prediction | Counterexample to investigate |
| --- | --- | --- |
| SQ-1 / H1 | With student and site guards plus database exclusions, accepted assignments cannot overlap for either resource. Healthy demand fills eligible capacity. ADR-004. | Two winners for one locker, one student winning two overlapping sites, or avoidable under-allocation |
| SQ-2 / H2 | Rechecking physical evidence independently of the schedule prevents false availability after expiry. ADR-006. | An occupied or unknown locker is counted, or reallocated before trusted release |
| SQ-3 / H3 | At equal demand, concentrating requests at one site may increase lock wait and booking tail latency compared with spreading them across sites. ADR-001, ADR-004. | Comparable or lower waits under concentration, or evidence that another component dominates latency |

## Small design experiments · 2026-12-30

These finite models were evaluated independently of application code. They test reasoning about the rules. They do not measure PostgreSQL or prove that a future implementation satisfies them.

### Two claims for one slot

Enumerate the six distinct permutations of AABB. The first occurrence of a letter reads whether the single slot is free. Its second occurrence attempts to commit using that answer. Start each run with no claims. Compare an unconditional write after a positive read with an atomic commit that also requires the slot still to be free.

| Order | Winners using the earlier read alone | Winners with atomic recheck |
| --- | --- | --- |
| AABB, BBAA | 1 each | 1 each |
| ABAB, ABBA, BAAB, BABA | 2 each | 1 each |

Four schedules violate INV-01 in the first model. All six have exactly one winner in the second. This justifies enforcing the invariant at commit. It does not distinguish site locking from a correct optimistic implementation or estimate the probability of a race.

### Custody and time boundaries

- Hold operation active, the schedule clear and a previous use on record. Cross three current observations (empty, occupied, unknown) with presence or absence of valid release evidence. Of six synthetic combinations, only confirmed empty with release passes. A schedule-only rule accepts all six. This includes deliberately inconsistent evidence to test the conservative response.
- For an 08:00–09:00 booking, combine interruptions 08:20–08:35 and 08:25–08:30 by taking the union of minute slots. The lost opportunity is 15 minutes. At 08:44, 08:45 and 08:46 the usable totals are 29, 30 and 31 minutes. Only the first two qualify for first use. At 09:00 ordinary access has ended.

## Planned comparisons

1. **Concurrency.** Run the same synchronized commands against ordered locking and an experimental optimistic variant with equivalent database exclusions. Include two students for one slot, one student at two sites, adjacent intervals and competing replacements. For AC-04-08 use 200 independent eligible students, 50 equivalent lockers and one interval under healthy service. Expect 50 distinct winners and 150 conflicts. Repeat lost-response requests with the original keys.
2. **Delayed release.** Replay a fixed timeline against the occupancy-aware rule and a schedule-only calculation in an isolated offline model. Do not let the comparison model authorize access. At each observation compare the response to an independent fixture ledger of commitments, current operation, custody and trusted release. Include occupied, unknown, early, exact-end, late and replayed confirmations.
3. **Growth.** Use synthetic populations of 100, 1,000, 10,000 and 100,000 as candidate dataset sizes for the course growth exercise. These are not simultaneous requests or guaranteed capacity. Hold population fixed while varying concurrency, then vary population with the same request schedule. Compare concentrated and distributed demand at equal total eligible capacity. Separate cold and warm cache runs.

## Recording protocol

Before measurement, agree on request rates, concurrency levels, warm-up, repetitions and duration. Record commit, tool versions, hardware, process count, database settings, site and inventory distribution, time zone, seed, policy version, injected interruptions and the expected ledger. Synchronize contenders at a barrier. Replay identical inputs across variants and alternate run order.

For every attempt retain a pseudonymous actor, operation, interval, site, retry group, outcome, relevant assignment, observation instant, lock wait and elapsed time. Count distinct committed effects separately from transport retries. Exclude credentials and real student identifiers.

- Check overlapping committed claims by student and locker, false grants, unsafe handovers, missed valid allocations and incorrect blame. A single invariant violation fails the corresponding correctness check.
- Report count error as returned count minus expected count at the same snapshot. Record absolute error and false positives separately so opposite errors cannot cancel. Compare identities inside the test harness only.
- Report throughput, failures by cause, retries, lock wait and median, p95 and p99 latency by operation and outcome. Include raw sample sizes and variation across runs. Keep incomplete requests visible. Disclose timeouts and simulator limitations.
- Distinguish workload saturation from correctness failure. Do not claim a capacity limit without agreed service targets. Review any change in locking against all correctness cases before revising ADR-004.

## Evidence log

| Stage | Evidence | Status |
| --- | --- | --- |
| Mission 01 | [Design walkthroughs](../docs/architecture/ai-architecture-review.md) and expected outcomes | Desk review and finite model checks only |
| Integration | Database contention and controlled device replay | Planned |
| Load and recovery | Raw timings, fault traces, plots and threats to validity | Planned |

No performance result or acceptance threshold is inferred from this entry.
