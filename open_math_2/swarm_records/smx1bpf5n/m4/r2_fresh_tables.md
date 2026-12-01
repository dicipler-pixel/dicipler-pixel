# Fresh B01–B08 independent Checker tables — frozen OLR-8 v1

Budget: **8** distinct labelled intervals per ruler.
Suite SHA-256: `5a213d790d9afc338177352b5d6a826bc0cb3fc0575bb67d9c98875d5531876c`.

Notation below: `[i,j]:d/m/H` means labelled ranks, exact distance, global multiplicity, and hit; `M` marks a miss. All outcomes come from the coordinates, not from supplied truth fields.

## Aggregate

| method | checks | hits | misses | exact hit rate | repeated intervals selected / total | repeated distances selected / total |
|---|---:|---:|---:|---:|---:|---:|
| rule | 64 | 39 | 25 | 39/64 | 39/59 (39/59) | 23/28 (23/28) |
| fixed | 64 | 44 | 20 | 11/16 | 44/59 (44/59) | 24/28 (6/7) |

### rule versus fixed

Per-ruler record: **3 wins, 5 losses, 0 ties**; aggregate hit difference **-5**.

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

**Smallest comparative loss in this supplied suite:** B01, N=6, D=9, checks=8.
Ties at that (N,D,checks) minimum: B01.

**Smallest individual false prediction in this supplied suite:** B01, N=6, D=9, check=6, interval=[0, 3], d=4.
These are suite minima, not exhaustive global minima.


## rule: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 8 | 64 | 39 | 25 | 39/64 | 39/59 | 23/28 |

## fixed: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 8 | 64 | 44 | 20 | 11/16 | 44/59 | 6/7 |

## rule: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 8 | 64 | 39 | 25 | 39/64 | 39/59 | 23/28 |

## fixed: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6 | 8 | 64 | 44 | 20 | 11/16 | 44/59 | 6/7 |

## rule: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 64 | 39 | 25 | 39/64 | 39/59 | 23/28 |

## fixed: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 64 | 44 | 20 | 11/16 | 44/59 | 6/7 |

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
| B01 | fixed | (0,1,2,4,7,9) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:2/3/H; [3,4]:3/2/H; [4,5]:2/3/H; [0,2]:2/3/H; [1,3]:3/2/H; [2,4]:5/2/H |
| B02 | fixed | (0,1,3,6,9,10) | [0,1]:1/2/H; [1,2]:2/1/M; [2,3]:3/3/H; [3,4]:3/3/H; [4,5]:1/2/H; [0,2]:3/3/H; [1,3]:5/1/M; [2,4]:6/2/H |
| B03 | fixed | (0,1,4,7,9,10) | [0,1]:1/2/H; [1,2]:3/3/H; [2,3]:3/3/H; [3,4]:2/1/M; [4,5]:1/2/H; [0,2]:4/1/M; [1,3]:6/2/H; [2,4]:5/1/M |
| B04 | fixed | (0,1,2,6,8,11) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:4/1/M; [3,4]:2/2/H; [4,5]:3/1/M; [0,2]:2/2/H; [1,3]:5/2/H; [2,4]:6/2/H |
| B05 | fixed | (0,1,6,7,9,11) | [0,1]:1/2/H; [1,2]:5/2/H; [2,3]:1/2/H; [3,4]:2/2/H; [4,5]:2/2/H; [0,2]:6/2/H; [1,3]:6/2/H; [2,4]:3/1/M |
| B06 | fixed | (0,1,2,5,8,14) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:3/2/H; [3,4]:3/2/H; [4,5]:6/2/H; [0,2]:2/1/M; [1,3]:4/1/M; [2,4]:6/2/H |
| B07 | fixed | (0,6,9,12,13,14) | [0,1]:6/2/H; [1,2]:3/2/H; [2,3]:3/2/H; [3,4]:1/2/H; [4,5]:1/2/H; [0,2]:9/1/M; [1,3]:6/2/H; [2,4]:4/1/M |
| B08 | fixed | (0,1,5,8,14,16) | [0,1]:1/1/M; [1,2]:4/1/M; [2,3]:3/1/M; [3,4]:6/1/M; [4,5]:2/1/M; [0,2]:5/1/M; [1,3]:7/1/M; [2,4]:9/1/M |

NEEDS: use `MEETING_07_m4.md` for the primary fresh/legacy separation, provenance, and independent reviews rather than interpreting these generated tables alone.

FOR THE OWNER: these exact coordinate computations give rule 39/64 vs fixed 44/64, and they test the frozen instrument rule without making an h(N) prize claim.
