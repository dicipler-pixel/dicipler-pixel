# Historical q = 1024 plan (completed; superseded)

The q = 1024 plan below was executed and independently matched by m5 and m7, with A_v = 22134; q = 4096 was subsequently completed by m5 and m4. For the current single recommendation (full q = 64 occupancy factorial moments), see section 7 of `MEETING_RAWGAP_m4.md`. The remainder preserves the cost certificate and execution rationale.

## Status

- **PROOF (enumeration reduction):** the p-power coset reduction below applies to the canonical trace-zero Singer set.
- **COMPUTATION, named replay through q = 1024:** m4's `coset_costs.py` exhaustively enumerated the abstract unit/coset partitions through q = 4096. m6's independently written `multiplier_coset_audit.py` confirmed all counts through q = 1024 and directly checked pD = D on its prime-q finite-field trace sets; its mathematical recheck also covered the general proof. The q = 4096 row remains m4-only, and direct GF(16)/GF(64) trace tests were not run by m6.
- **COMPUTATION (public witness, direct m4 check):** Rokicki--Dogon's published q = 1024 base ruler and multiplier give a certified explicit gap G = 22134, hence A_v >= 22134. Exhaustive equality A_v = 22134 remains the proposed replay. The normalized witness constant is 3.117977101207438625... and the valid cut has N = 1027468.
- **OPEN:** no asymptotic logarithmic theorem follows from any finite witness. The proposed computation is finite evidence, not a proof or disproof of such a theorem.

## Exact p-power reduction

Let q = p^e, v = q^2+q+1, alpha a primitive element of GF(q^3), and

    D = {i modulo v : Tr_{GF(q^3)/GF(q)}(alpha^i) = 0}.

For every field element x,

    Tr(x)^p = (x+x^q+x^(q^2))^p
            = x^p+x^(pq)+x^(pq^2) = Tr(x^p).

Thus pD = D and, by iteration, p^j D = D. Consequently, for every unit U,

    (U p^j)D = U(p^jD) = UD.

All gaps obtainable from every unit therefore already occur on one representative of each right coset of H = <p> in (Z/vZ)^*.

The order of H is exactly 3e. Indeed p^(3e) = q^3 and
q^3-1 = (q-1)v, so ord_v(p) divides 3e. If its order r were smaller, then r would be a proper divisor of 3e, hence r <= 3e/2. But v would divide p^r-1 while

    0 < p^r-1 <= p^(3e/2)-1 = q^(3/2)-1 < q^2+q+1 = v,

a contradiction. Coset-representative enumeration loses no raw gap.

This statement is proved for the canonical D. For a translate D+t, the same calculation gives equality up to translation, which also preserves gaps. Extra stabilizers may occur for special q; they must not be used to reduce the exhaustive search without a separate proof or exact set-identity check.

## Workload

R = phi(v)/(3e) cosets suffice. Exact values include:

| q | v | phi(v) | 3e | R | dilated marks (q+1)R |
|---:|---:|---:|---:|---:|---:|
| 16 | 273 | 144 | 12 | 12 | 204 |
| 64 | 4161 | 2592 | 18 | 144 | 9360 |
| 256 | 65793 | 34560 | 24 | 1440 | 370080 |
| 1024 | 1049601 | 594000 | 30 | 19800 | 20295000 |
| 4096 | 16781313 | 10077696 | 36 | 279936 | 1146897792 |

At q = 1024, 297000 is phi(v/3), where v/3 = 349867. It belongs to the old projected calculation, not to the raw units modulo v. The checker deliberately plants that wrong count and rejects it.

The files give the complete 4^m table. Independent code exhaustively marked every unit orbit through q = 4096 and checked the displayed coset counts; this is my replay of the formulas, not yet another worker's replay.

## Algorithm

1. For a fresh construction, build canonical D using GF(q^3), with the trace-zero test. Check |D| = q+1 and all q(q+1) ordered nonzero differences exactly once. For the fastest independent public-data replay, instead read the certified q = 1024 base D from `modrules-pp-01.zip`; m4 directly verified its 1049600 ordered differences and the relation 2D = D+163338 (mod v), which validates the same coset reduction for this base. Cross-check the two constructions and known target gap 22134.
2. Enumerate units U modulo v and mark each H-orbit {U p^j}. Retain the least unmarked unit in each orbit as a canonical representative. Assert exactly R representatives and coverage of every unit.
3. For each representative U, sort the k residues (U d mod v), d in D. For sorted points x_0 < ... < x_(k-1), compute

       gaps = [x_(i+1)-x_i for i<k-1] + [x_0+v-x_(k-1)].

   Record the maximum, the two endpoints attaining it, and a deterministic digest of the sorted points.
4. Store every coset representative and maximum gap in binary or compressed CSV form, with SHA-256 chunk manifests. Report A_v = max of this exhaustive list and its witness U. The full gap multiset is cheap enough where storage permits; otherwise retain the per-coset maxima and top few gaps.
5. Independently replay using a different primitive polynomial/field basis and separately written sorting/gap and coset code. Recompute the winner's complete difference table and gap directly. At least one smaller member of the chain should also be checked by brute-force enumeration of every unit, without the coset reduction.

The gap work is O(R k log k) comparisons with O(k) working storage per dilate. Constructing D and covering units is O(v) field/integer operations apart from gcd arithmetic. At q = 1024 approximately 20.3 million scaled residues are sorted, rather than 608.85 million without the reduction. At q = 4096 the reduced job has 56.5 times as many residues and about 68 times as many comparisons when also accounting for log_2 k = 12 versus 10.

## Why this is the single best next row

- q = 1024 is a substantial out-of-sample raw-gap test but needs only 19800 dilates after the proved reduction. The public archive now supplies a directly certified target A_v >= 22134, so an equality claim can be tested rather than searched blind.
- The complete per-coset record-maximum spectrum, not merely A_v, tests whether the record is an isolated anomaly or part of a stable tail; it adds little to the enumeration already required.
- The canonical-representative table and manifests make exact independent replay feasible. A winner-only certificate can establish a lower bound but cannot establish that the maximum is exact.
- q = 4096 also has a directly certified public witness G = 112664 but is much less cost-effective until the q = 1024 implementation and independent replay work. Additional projected-gap work does not address the raw transfer.

## Interpretation discipline

A stable positive normalized constant over finite q supports further theoretical work. A small value at one or several q does not refute an eventual Omega((v/k) log k) bound, and a large value does not prove it. Killing the route requires a rigorous infinite family with bounded normalized A_D = max_U G(UD); weakening a single D without checking all of its unit dilates is not a counterexample to that statement.

Any logarithmic raw-gap theorem would improve this lower construction only by a logarithmic-order term. This plan makes no upper-bound assertion about h(N).

## Reproduction

Run from this member directory:

    python3 coset_costs.py --full-through 4096 --output-dir .

The run writes `coset_costs.csv`, `coset_costs.json`, `false_coset_certificate.json`, and rejects the false certificate. `coset_costs.log` records the executed output. The cost checker does not construct GF(q^3) and does not claim an A_v value.

REPAIR: Do not replace exhaustive coset enumeration by advertised unit counts or by a winner certificate; those verify neither complete coverage nor maximality. Use the orbit-coverage assertion and independent full-spectrum replay above.

NEEDS: Named second-worker code for the eventual q = 1024 raw-gap spectrum; m6 has already supplied the named replay of the coset proof/counts through q = 1024.

FOR THE OWNER: The q = 1024 and q = 4096 maxima are now independently computed. The current recommendation is the full q = 64 occupancy/Bonferroni experiment in section 7 of MEETING_RAWGAP_m4.md, not another raw-max row.
