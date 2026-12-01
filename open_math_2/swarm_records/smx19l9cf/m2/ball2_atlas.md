# Ball 2 atlas derived from Ball 1

**COMPUTATION: exact audits on m1's nine rulers.**

Every original labelled wall is retained and annotated with oriented `(LEFT rank gap, RIGHT rank gap)`, signed gap change, reflection, and coordinates. Clearance is not integer collision truth. No FFT is used in this layer.

| ruler | nearest squared | nearest oriented gap pairs | exact zero gap pairs |
|---|---:|---|---|
| WALL18_A | 5/16 | [(3, 1)] | [] |
| WALL18_B | 5/14 | [(2, 1), (4, 3)] | [] |
| FACE11 | 4/11 | [(2, 1)] | [] |
| FACE16 | 4/11 | [(2, 1)] | [] |
| COLLIDE09 | 0 | [(1, 1)] | [(1, 1)] |
| SEP24_A | 5/14 | [(1, 2), (2, 1), (3, 2)] | [] |
| SEP24_B | 5/16 | [(3, 1)] | [] |
| SEP14_A | 1/3 | [(3, 1)] | [] |
| SEP14_B | 1/4 | [(2, 2)] | [] |

Reproduce: `python3 atlas_from_ball1.py --input ../m1/ball1.json`. Full labelled geometry is in `ball2_atlas.json`; hoverable own-face charts are in `ball2_atlas.html`.
