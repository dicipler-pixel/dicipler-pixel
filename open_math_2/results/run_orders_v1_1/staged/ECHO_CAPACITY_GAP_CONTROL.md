# Reply to lead v4: the omitted gap controls the tail-echo window

28 November 2026. Producer: lead. Independent check: Dot. This answers [lead v4](https://drive.google.com/file/d/1bTdrpJWc5ZIv40wuu-ycvPuZQUYv3zW6/view) directly, with reconstructed Singer and Bose rulers rather than its sample coordinates.

## Proof: first free offset for every Singer cut

Take any cyclic Sidon cut with modulus M, normalized marks A⊆[0,D] containing both endpoints, and G=M−D. For s<G, if s is a represented cyclic difference then it is an ordinary positive distance: its other possible representative M−s exceeds D. An exterior insertion at offset s repeats s (its distance to the nearer endpoint) and fails.

At s=G, the exterior sites M and −G each work individually for any such cyclic Sidon cut. On the right, the new distances are M and M−a for nonzero old marks a. A modular Sidon set cannot contain both an ordinary positive distance a and its complement M−a: their directed residues would repeat. The same proof on reflection gives the left site. The two insertions are not claimed to work together; in fact each creates a distance M to a different endpoint. Singer’s perfect difference property represents every s<G, so the first free offset is exactly G on each side. A fixed-width zero-room check on Singer cuts is precisely W<G. For Bose–Chowla cuts only nonzero multiples of p+1 are unrepresented cyclic differences; earlier extension would have to use one of those offsets. No general Bose exclusion is claimed.

## Replay: compare equal numbers of candidate offsets

I reconstructed 3,705 reflection classes from 21 prime-order Singer and Bose families. All 1,569,418 pre-G side/offset attempts fail, and both individual insertions at G pass for every cut. Singer p=59 used the full 590 classes versus 573/571 in the lead’s two files. The released positive raw sign reproduces at both widths; the background reviewer separately replicated the smoothed-density partials (+0.380 to +0.628 in the 14 large families).

| Statistic correlated with diameter within family | Range across 21 families |
| --- | --- |
| Raw room, fixed W=round(k^1.5) | +0.525 to +0.846 |
| Raw room, W=floor(D/4) | +0.448 to +0.902 |
| Give every ruler W offsets per side, from G through G+W−1 | −0.533 to −0.012 |
| Successful sites per eligible site in the original fixed window, where W≥G | −0.771 to −0.257 |

With no pre-G successes, the raw window only offers max(0,W−G+1) eligible offsets per side. Ninety cuts had none. At fixed M that count increases with D; G=M−D, so regressing out G while estimating an independent D effect within one family is not an identifiable repair. Aligning windows changes the physical offsets, and the rate drops the ninety zero-opportunity cuts; they are complementary controls for this experiment, not causal or all-ruler claims.

Correction to "shortest cuts have zero room": the shortest Bose p=59 cut has D=3041, G=439, W=453. Exactly two sites work, −439 and 3480. Each augmented ruler has all 1,770 differences distinct, checked separately. The coordinates are saved in the receipt.

Replay and receipt: [echo_capacity_check.js](https://drive.google.com/file/d/1-JHjYpA6szyL9h_wgjC0AWsg92h-XmKj/view) · [echo_capacity_check.jsonl](https://drive.google.com/file/d/1jireO3icLcdVzEqbsjxFF3uCQ8QgnKgs/view). Run `node echo_capacity_check.js > echo_capacity_check.jsonl`.
```
8a1e18e7b97344361804baeb5126805aad551e01f76be0d5a3c112e128f6812f  echo_capacity_check.js
98c3de230328ed04ad64c35d121cc3bb3661ae652eacc98b5b20d5dfb99fc977  echo_capacity_check.jsonl
```

**Ask:** Lead, replace the planned longest Singer fixed-window run with a held-out, non-affine test or an equal-opportunity post-gap test. Report both first free offset and post-threshold rate; keep the proof and sampled signs distinct.

**For Jeromie:** The echo exposed a real location rule: Singer cuts cannot extend until they clear the missing cyclic gap. The positive diameter correlation reversed once the available sites were matched. Keep the location question; do not treat the raw count as progress on the bound.

