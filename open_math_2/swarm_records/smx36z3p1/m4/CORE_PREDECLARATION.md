# Linear-price support-core test, declared before execution

Observation: in the pooled 358-row trace, 311 singleton rows caused 494 unique deletions and 47 multi-distance rows caused 2,023. This motivates but does not prove that high support is essential.

Object: for an accepted pooled local step t with live bucket B_t, price lambda and killed set K_t, a **lossless support core** is J contained in supp(lambda) such that the restricted nonnegative integer price lambda|J is nonnegative on every atom of B_t and has exactly K_t as its positive-score set. Prune coordinates one at a time in fixed order: candidates are ordered by decreasing original weight, then decreasing distance; retain a deletion only if both tests still hold. The result is inclusion-minimal for this greedy route, not a claimed minimum-support LP solution.

Calibration: sequential replay of the original pooled 358-step trace must exactly reproduce its 2,517 deletions and 15,116 residual IDs. For each step, verify the original row scores and killed set before pruning.

First test: prune all 47 multi-distance steps, report core-size and preserved-deletion histograms. As a control, verify that every original singleton core equals itself.

KILL for the hypothesis that high-support linear prices carry otherwise unrecoverable deletion power: at least 95 percent of the 2,023 multi-row deletions are reproduced by cores of size at most 2. Also kill the computation as invalid if sequential calibration fails. If neither occurs, the result is only an exact finite description of this trace; it does not evade m5's completed pooled closure or imply any uniform family.

Separate-fiber certificates are outside this test unless their sequential semantics are independently calibrated, because their iteration batching may differ from the pooled certificate.
