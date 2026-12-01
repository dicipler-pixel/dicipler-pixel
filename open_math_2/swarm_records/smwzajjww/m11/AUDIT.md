# Independent audit of `Sidon_Face_Lab-2.html`

Status labels below distinguish **proof** from **computation**. No nonexistence
claim about modular Sidon sets is made here.

## 1. Exact interval-wall model

Write the ten intervals between five ordered marks as
`I(i,j)=[i,j)` in the four gap coordinates. If two intervals have nested
supports, their positive sums cannot agree: after cancellation their difference
is a nonempty positive interval sum. If they are distinct and nonnested, their
indicator difference has both signs and gives a possible equality wall. This
classifies all `C(10,2)=45` comparisons without appealing to the JavaScript.

There are 25 nested pairs and hence 20 nonnested comparisons. Five equations
occur twice, leaving **15 distinct collision equations**. In displayed gap
notation they are

```
g1=g2, g1=g3, g1=g4, g2=g3, g2=g4, g3=g4,
g1+g2=g3+g4, g1+g2=g3, g1+g2=g4,
g2+g3=g4, g1+g2+g3=g4,
g1=g2+g3, g1=g2+g3+g4, g2=g3+g4, g1=g3+g4.
```

Together with `gi=0` (`i=1,...,4`), these are **19 unique affine walls**.
The 15 unoriented collision-normal directions plus four coordinate directions
give only **17 normal axes**: the equations `g1=0` and
`g1=g2+g3+g4` have parallel normals, as do `g4=0` and
`g1+g2+g3=g4`. These are the two parallel pairs with different offsets
mentioned by the Lab. The other repeated raw comparisons are the same equation,
not additional parallel walls.

For `g>0`, the Sidon region is exactly the complement of these walls. Thus this
is a complete linear-interval boundary model (**proof**, by the support argument
above).

## 2. Why the fixed-span distance formula is right

The columns of `H` are orthonormal and span `1-perp`, the tangent space to
fixed span `sum(g)=D`. For an affine wall `w·g=c`, orthogonal projection within
that tangent space gives

```
distance = |w·g-c| / ||w H||.
```

For a finite family `S` of unit face normals and
`c_w=max_{s in S} |<wH/||wH||,s>| <= 1`, define the sampled clearance
`d_w/c_w`. Since `d_w/c_w >= d_w`, taking the minimum shows that sampling can
never underestimate the exact minimum (**proof**).

If each `wH` has a face normal parallel to it, then `c_w=1` for every wall and
the sampled and exact minima are identical **for every positive gap vector**.
The 12,178-ruler experiment is therefore not needed for the zero-overestimate
theorem: it follows from normal coverage alone. This also shows why 0% should
not be read as evidence that a nearby integer Sidon ruler exists. Clearance is a
continuous chamber margin, not a Hamming distance or integer-feasibility proof.

The HTML stores decimal approximations to the mesh, so a literal claim that its
floating-point normals are exactly parallel is too strong. The exact statement
is obtained by taking the wall normals themselves as the sampling normals.

## 3. Reproduced computations

The attached `audit_face_lab.py` uses integer gap vectors and independent wall
construction. It extracts the embedded mesh only to audit its alignment and
Euler data. Running

```
python3 audit_face_lab.py
```

reproduced the following:

* 24 raw inserted records = 20 collision comparisons + 4 collapses;
  19 unique equations on 17 unoriented axes;
* exactly **12,178** ordered five-mark Sidon gap vectors with diameters
  11 through 30, matching the Lab;
* the embedded mesh has `V=58, E=90, F=34`, so `V-E+F=2`;
  its face-size census is 10 quadrilaterals, 4 pentagons, 20 hexagons;
* every exact wall axis is aligned with an embedded face normal to cosine
  error below `1e-7`; the largest angular discrepancy is `1.21e-6` degrees,
  consistent with decimal mesh rounding;
* over all 12,178 rulers, no relative excess exceeded `1e-7`;
  the largest floating-point excess was `2.22044604925e-16` at gaps
  `(5,7,1,2)` (diameter 15).

Full output is in `audit_output.txt`. These are **computations**, not a Lean
formalisation. The equality theorem in Section 2 is independently proved above.

For comparison with a 16-mark interval generalisation, 15 gaps have 120
intervals. There are 2,940 nested pairs and 4,200 raw nonnested comparisons;
these reduce to 2,380 distinct homogeneous equations by cancelling common gap
terms and identifying scalar multiples. This count says nothing about modular
wraparound.

## 4. Necessary correction before using the Lab in `Z_319`

The source is explicitly a **linear interval ruler** Lab. Ordinary difference
uniqueness does not imply modular Sidon uniqueness. The established 16-mark
object is a sharp counterexample: its 120 ordinary positive differences are all
distinct, while its sole undirected modular collision is

```
54 = 54 - 0 = 0 - 265  (mod 319),
```

equivalently `(54-0)+(265-0)=319`. It consequently has 119 unordered circular
distance classes and 238 directed distance classes. Checking only homogeneous
ordinary interval-equality walls would incorrectly declare it collision-free.

For ordered marks and their 120 ordinary differences `d in {1,...,318}`, two
different unordered pairs have a directed modular difference collision iff
either `d1=d2` or `d1+d2=319`. Hence a complete fixed-span wall model must add
**offset walls** `w·g=319`, with distance numerator `|w·g-319|`, not merely
homogeneous walls with numerator `|w·g|`. Equivalently, use the full cyclic gap
vector and compare both orientations of every cyclic arc.

As a finite superset before removing geometrically redundant walls, there are
7,140 raw complement comparisons, giving 4,865 distinct offset equations;
together with the 2,380 ordinary equations and 15 gap collapses this gives
7,260 unique affine functionals. These counts are exact enumeration. The target
object lies on one of the offset walls and has zero modular-wall clearance,
despite having positive clearance in the ordinary-interval model.

## Conclusion

The original linear Face Lab is internally sound up to documented floating
rounding: its wall list, 12,178 census, and 34-face normal coverage reproduce.
The 0% result is a normal-coverage identity, not a search-success certificate.
A modular generalisation must retain the modulus and wraparound information;
dropping it loses precisely the target object's only known collision.
