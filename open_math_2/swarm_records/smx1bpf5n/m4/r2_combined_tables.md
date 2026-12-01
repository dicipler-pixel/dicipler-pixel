# Combined R2 independent Checker tables — fresh and legacy separated in text

Budget: **8** distinct labelled intervals per ruler.
Suite SHA-256: `29278c7c9f1f50031787cfa106bb0f47805c2fe5feb18dd7544f6bdc9db152a9`.

Notation below: `[i,j]:d/m/H` means labelled ranks, exact distance, global multiplicity, and hit; `M` marks a miss. All outcomes come from the coordinates, not from supplied truth fields.

## Aggregate

| method | checks | hits | misses | exact hit rate | repeated intervals selected / total | repeated distances selected / total |
|---|---:|---:|---:|---:|---:|---:|
| rule | 128 | 67 | 61 | 67/128 | 67/91 (67/91) | 38/44 (19/22) |
| fixed | 128 | 74 | 54 | 37/64 | 74/91 (74/91) | 39/44 (39/44) |

### rule versus fixed

Per-ruler record: **4 wins, 7 losses, 5 ties**; aggregate hit difference **-7**.

| id | group | marks N | diameter D | checks | rule hits | fixed hits | outcome |
|---|---|---:|---:|---:|---:|---:|---|
| B01 | ungrouped | 6 | 9 | 8 | 7 | 8 | loss |
| B02 | ungrouped | 6 | 10 | 8 | 5 | 6 | loss |
| B03 | ungrouped | 6 | 10 | 8 | 6 | 5 | win |
| B04 | ungrouped | 6 | 11 | 8 | 7 | 6 | win |
| B05 | ungrouped | 6 | 11 | 8 | 6 | 7 | loss |
| B06 | ungrouped | 6 | 14 | 8 | 3 | 6 | loss |
| B07 | ungrouped | 6 | 14 | 8 | 3 | 6 | loss |
| B08 | ungrouped | 6 | 16 | 8 | 2 | 0 | win |
| R01 | ungrouped | 6 | 15 | 8 | 4 | 4 | tie |
| R02 | ungrouped | 5 | 9 | 8 | 4 | 4 | tie |
| R03 | ungrouped | 6 | 13 | 8 | 2 | 4 | loss |
| R04 | ungrouped | 6 | 14 | 8 | 4 | 4 | tie |
| R05 | ungrouped | 6 | 15 | 8 | 4 | 4 | tie |
| R06 | ungrouped | 5 | 9 | 8 | 4 | 4 | tie |
| R07 | ungrouped | 6 | 13 | 8 | 3 | 4 | loss |
| R08 | ungrouped | 6 | 14 | 8 | 3 | 2 | win |

**Smallest comparative loss in this supplied suite:** B01, N=6, D=9, checks=8.
Ties at that (N,D,checks) minimum: B01.

**Smallest individual false prediction in this supplied suite:** R02, N=5, D=9, check=2, interval=[0, 2], d=3.
These are suite minima, not exhaustive global minima.


## rule: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 16 | 128 | 67 | 61 | 67/128 | 67/91 | 19/22 |

## fixed: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 16 | 128 | 74 | 54 | 37/64 | 74/91 | 39/44 |

## rule: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 16 | 8 | 8 | 1/2 | 1 | 1 |
| 6 | 14 | 112 | 59 | 53 | 59/112 | 59/83 | 17/20 |

## fixed: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 16 | 8 | 8 | 1/2 | 1 | 1 |
| 6 | 14 | 112 | 66 | 46 | 33/56 | 66/83 | 7/8 |

## rule: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 16 | 128 | 67 | 61 | 67/128 | 67/91 | 19/22 |

## fixed: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 16 | 128 | 74 | 54 | 37/64 | 74/91 | 39/44 |

## Every inspection

| id | method | marks | inspections in frozen order |
|---|---|---|---|
| B01 | rule | (0,1,2,4,7,9) | [4,5]:2/3/H; [0,2]:2/3/H; [1,3]:3/2/H; [3,5]:5/2/H; [3,4]:3/2/H; [0,3]:4/1/M; [2,3]:2/3/H; [0,1]:1/2/H |
| B02 | rule | (0,1,3,6,9,10) | [0,2]:3/3/H; [2,3]:3/3/H; [3,4]:3/3/H; [3,5]:4/1/M; [1,2]:2/1/M; [1,3]:5/1/M; [4,5]:1/2/H; [2,4]:6/2/H |
| B03 | rule | (0,1,4,7,9,10) | [3,5]:3/3/H; [1,2]:3/3/H; [0,2]:4/1/M; [2,3]:3/3/H; [0,1]:1/2/H; [3,4]:2/1/M; [1,3]:6/2/H; [2,5]:6/2/H |
| B04 | rule | (0,1,2,6,8,11) | [3,5]:5/2/H; [4,5]:3/1/M; [3,4]:2/2/H; [0,2]:2/2/H; [0,3]:6/2/H; [1,3]:5/2/H; [2,4]:6/2/H; [0,1]:1/2/H |
| B05 | rule | (0,1,6,7,9,11) | [0,1]:1/2/H; [2,5]:5/2/H; [4,5]:2/2/H; [0,2]:6/2/H; [1,2]:5/2/H; [3,5]:4/1/M; [2,4]:3/1/M; [1,3]:6/2/H |
| B06 | rule | (0,1,2,5,8,14) | [4,5]:6/2/H; [3,4]:3/2/H; [0,3]:5/1/M; [0,2]:2/1/M; [1,3]:4/1/M; [2,4]:6/2/H; [3,5]:9/1/M; [1,4]:7/1/M |
| B07 | rule | (0,6,9,12,13,14) | [0,1]:6/2/H; [1,2]:3/2/H; [2,5]:5/1/M; [1,3]:6/2/H; [3,5]:2/1/M; [0,2]:9/1/M; [2,4]:4/1/M; [1,4]:7/1/M |
| B08 | rule | (0,1,5,8,14,16) | [3,4]:6/1/M; [0,3]:8/2/H; [3,5]:8/2/H; [1,3]:7/1/M; [0,2]:5/1/M; [4,5]:2/1/M; [2,3]:3/1/M; [1,2]:4/1/M |
| R01 | rule | (0,2,3,10,11,15) | [4,5]:4/1/M; [3,5]:5/1/M; [0,1]:2/1/M; [0,2]:3/1/M; [3,4]:1/2/H; [2,4]:8/2/H; [1,2]:1/2/H; [1,3]:8/2/H |
| R02 | rule | (0,1,3,7,9) | [3,4]:2/2/H; [0,2]:3/1/M; [2,4]:6/2/H; [1,2]:2/2/H; [2,3]:4/1/M; [0,1]:1/1/M; [1,3]:6/2/H; [0,3]:7/1/M |
| R03 | rule | (0,1,2,6,10,13) | [3,5]:7/1/M; [4,5]:3/1/M; [3,4]:4/2/H; [1,3]:5/1/M; [0,2]:2/1/M; [0,3]:6/1/M; [2,3]:4/2/H; [2,4]:8/1/M |
| R04 | rule | (0,1,3,8,10,14) | [3,5]:6/1/M; [4,5]:4/1/M; [0,2]:3/1/M; [3,4]:2/2/H; [2,4]:7/2/H; [1,3]:7/2/H; [1,2]:2/2/H; [0,3]:8/1/M |
| R05 | rule | (0,4,5,12,13,15) | [0,1]:4/1/M; [0,2]:5/1/M; [4,5]:2/1/M; [3,5]:3/1/M; [1,2]:1/2/H; [1,3]:8/2/H; [3,4]:1/2/H; [2,4]:8/2/H |
| R06 | rule | (0,2,6,8,9) | [0,1]:2/2/H; [2,4]:3/1/M; [0,2]:6/2/H; [2,3]:2/2/H; [1,2]:4/1/M; [3,4]:1/1/M; [1,3]:6/2/H; [1,4]:7/1/M |
| R07 | rule | (0,1,4,5,11,13) | [4,5]:2/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [0,3]:5/1/M; [0,1]:1/2/H; [3,4]:6/1/M; [3,5]:8/1/M; [1,2]:3/1/M |
| R08 | rule | (0,3,5,7,13,14) | [0,1]:3/1/M; [0,3]:7/2/H; [0,2]:5/1/M; [3,5]:7/2/H; [1,3]:4/1/M; [3,4]:6/1/M; [4,5]:1/1/M; [2,3]:2/2/H |
| B01 | fixed | (0,1,2,4,7,9) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:2/3/H; [3,4]:3/2/H; [4,5]:2/3/H; [0,2]:2/3/H; [1,3]:3/2/H; [2,4]:5/2/H |
| B02 | fixed | (0,1,3,6,9,10) | [0,1]:1/2/H; [1,2]:2/1/M; [2,3]:3/3/H; [3,4]:3/3/H; [4,5]:1/2/H; [0,2]:3/3/H; [1,3]:5/1/M; [2,4]:6/2/H |
| B03 | fixed | (0,1,4,7,9,10) | [0,1]:1/2/H; [1,2]:3/3/H; [2,3]:3/3/H; [3,4]:2/1/M; [4,5]:1/2/H; [0,2]:4/1/M; [1,3]:6/2/H; [2,4]:5/1/M |
| B04 | fixed | (0,1,2,6,8,11) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:4/1/M; [3,4]:2/2/H; [4,5]:3/1/M; [0,2]:2/2/H; [1,3]:5/2/H; [2,4]:6/2/H |
| B05 | fixed | (0,1,6,7,9,11) | [0,1]:1/2/H; [1,2]:5/2/H; [2,3]:1/2/H; [3,4]:2/2/H; [4,5]:2/2/H; [0,2]:6/2/H; [1,3]:6/2/H; [2,4]:3/1/M |
| B06 | fixed | (0,1,2,5,8,14) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:3/2/H; [3,4]:3/2/H; [4,5]:6/2/H; [0,2]:2/1/M; [1,3]:4/1/M; [2,4]:6/2/H |
| B07 | fixed | (0,6,9,12,13,14) | [0,1]:6/2/H; [1,2]:3/2/H; [2,3]:3/2/H; [3,4]:1/2/H; [4,5]:1/2/H; [0,2]:9/1/M; [1,3]:6/2/H; [2,4]:4/1/M |
| B08 | fixed | (0,1,5,8,14,16) | [0,1]:1/1/M; [1,2]:4/1/M; [2,3]:3/1/M; [3,4]:6/1/M; [4,5]:2/1/M; [0,2]:5/1/M; [1,3]:7/1/M; [2,4]:9/1/M |
| R01 | fixed | (0,2,3,10,11,15) | [0,1]:2/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R02 | fixed | (0,1,3,7,9) | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:4/1/M; [3,4]:2/2/H; [0,2]:3/1/M; [1,3]:6/2/H; [2,4]:6/2/H; [0,3]:7/1/M |
| R03 | fixed | (0,1,2,6,10,13) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:4/2/H; [3,4]:4/2/H; [4,5]:3/1/M; [0,2]:2/1/M; [1,3]:5/1/M; [2,4]:8/1/M |
| R04 | fixed | (0,1,3,8,10,14) | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:5/1/M; [3,4]:2/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:7/2/H; [2,4]:7/2/H |
| R05 | fixed | (0,4,5,12,13,15) | [0,1]:4/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:2/1/M; [0,2]:5/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R06 | fixed | (0,2,6,8,9) | [0,1]:2/2/H; [1,2]:4/1/M; [2,3]:2/2/H; [3,4]:1/1/M; [0,2]:6/2/H; [1,3]:6/2/H; [2,4]:3/1/M; [0,3]:8/1/M |
| R07 | fixed | (0,1,4,5,11,13) | [0,1]:1/2/H; [1,2]:3/1/M; [2,3]:1/2/H; [3,4]:6/1/M; [4,5]:2/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [2,4]:7/1/M |
| R08 | fixed | (0,3,5,7,13,14) | [0,1]:3/1/M; [1,2]:2/2/H; [2,3]:2/2/H; [3,4]:6/1/M; [4,5]:1/1/M; [0,2]:5/1/M; [1,3]:4/1/M; [2,4]:8/1/M |

NEEDS: use `MEETING_07_m4.md` for the primary fresh/legacy separation, provenance, and independent reviews rather than interpreting these generated tables alone.

FOR THE OWNER: these exact coordinate computations give rule 67/128 vs fixed 74/128, and they test the frozen instrument rule without making an h(N) prize claim.
