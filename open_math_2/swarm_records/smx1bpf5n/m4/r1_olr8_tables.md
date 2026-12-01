# Legacy R1 independent Checker tables — frozen OLR-8 v1

Budget: **8** distinct labelled intervals per ruler.
Suite SHA-256: `eb44689f68f5fe03ecda0119ecbad2eaba7a10b72b8735c4a42659a102067709`.

Notation below: `[i,j]:d/m/H` means labelled ranks, exact distance, global multiplicity, and hit; `M` marks a miss. All outcomes come from the coordinates, not from supplied truth fields.

## Aggregate

| method | checks | hits | misses | exact hit rate | repeated intervals selected / total | repeated distances selected / total |
|---|---:|---:|---:|---:|---:|---:|
| rule | 64 | 28 | 36 | 7/16 | 28/32 (7/8) | 15/16 (15/16) |
| fixed | 64 | 30 | 34 | 15/32 | 30/32 (15/16) | 15/16 (15/16) |

### rule versus fixed

Per-ruler record: **1 wins, 2 losses, 5 ties**; aggregate hit difference **-2**.

| id | group | marks N | diameter D | checks | rule hits | fixed hits | outcome |
|---|---|---:|---:|---:|---:|---:|---|
| R01 | ungrouped | 6 | 15 | 8 | 4 | 4 | tie |
| R02 | ungrouped | 5 | 9 | 8 | 4 | 4 | tie |
| R03 | ungrouped | 6 | 13 | 8 | 2 | 4 | loss |
| R04 | ungrouped | 6 | 14 | 8 | 4 | 4 | tie |
| R05 | ungrouped | 6 | 15 | 8 | 4 | 4 | tie |
| R06 | ungrouped | 5 | 9 | 8 | 4 | 4 | tie |
| R07 | ungrouped | 6 | 13 | 8 | 3 | 4 | loss |
| R08 | ungrouped | 6 | 14 | 8 | 3 | 2 | win |

**Smallest comparative loss in this supplied suite:** R03, N=6, D=13, checks=8.
Ties at that (N,D,checks) minimum: R03, R07.

**Smallest individual false prediction in this supplied suite:** R02, N=5, D=9, check=2, interval=[0, 2], d=3.
These are suite minima, not exhaustive global minima.


## rule: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 8 | 64 | 28 | 36 | 7/16 | 7/8 | 15/16 |

## fixed: hits by group

| group | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| ungrouped | 8 | 64 | 30 | 34 | 15/32 | 15/16 | 15/16 |

## rule: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 16 | 8 | 8 | 1/2 | 1 | 1 |
| 6 | 6 | 48 | 20 | 28 | 5/12 | 5/6 | 11/12 |

## fixed: hits by N

| N | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 16 | 8 | 8 | 1/2 | 1 | 1 |
| 6 | 6 | 48 | 22 | 26 | 11/24 | 11/12 | 11/12 |

## rule: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 64 | 28 | 36 | 7/16 | 7/8 | 15/16 |

## fixed: hits by checks

| checks | rulers | checks | hits | misses | hit rate | interval coverage | distance coverage |
|---|---:|---:|---:|---:|---:|---:|---:|
| 8 | 8 | 64 | 30 | 34 | 15/32 | 15/16 | 15/16 |

## Every inspection

| id | method | marks | inspections in frozen order |
|---|---|---|---|
| R01 | rule | (0,2,3,10,11,15) | [4,5]:4/1/M; [3,5]:5/1/M; [0,1]:2/1/M; [0,2]:3/1/M; [3,4]:1/2/H; [2,4]:8/2/H; [1,2]:1/2/H; [1,3]:8/2/H |
| R02 | rule | (0,1,3,7,9) | [3,4]:2/2/H; [0,2]:3/1/M; [2,4]:6/2/H; [1,2]:2/2/H; [2,3]:4/1/M; [0,1]:1/1/M; [1,3]:6/2/H; [0,3]:7/1/M |
| R03 | rule | (0,1,2,6,10,13) | [3,5]:7/1/M; [4,5]:3/1/M; [3,4]:4/2/H; [1,3]:5/1/M; [0,2]:2/1/M; [0,3]:6/1/M; [2,3]:4/2/H; [2,4]:8/1/M |
| R04 | rule | (0,1,3,8,10,14) | [3,5]:6/1/M; [4,5]:4/1/M; [0,2]:3/1/M; [3,4]:2/2/H; [2,4]:7/2/H; [1,3]:7/2/H; [1,2]:2/2/H; [0,3]:8/1/M |
| R05 | rule | (0,4,5,12,13,15) | [0,1]:4/1/M; [0,2]:5/1/M; [4,5]:2/1/M; [3,5]:3/1/M; [1,2]:1/2/H; [1,3]:8/2/H; [3,4]:1/2/H; [2,4]:8/2/H |
| R06 | rule | (0,2,6,8,9) | [0,1]:2/2/H; [2,4]:3/1/M; [0,2]:6/2/H; [2,3]:2/2/H; [1,2]:4/1/M; [3,4]:1/1/M; [1,3]:6/2/H; [1,4]:7/1/M |
| R07 | rule | (0,1,4,5,11,13) | [4,5]:2/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [0,3]:5/1/M; [0,1]:1/2/H; [3,4]:6/1/M; [3,5]:8/1/M; [1,2]:3/1/M |
| R08 | rule | (0,3,5,7,13,14) | [0,1]:3/1/M; [0,3]:7/2/H; [0,2]:5/1/M; [3,5]:7/2/H; [1,3]:4/1/M; [3,4]:6/1/M; [4,5]:1/1/M; [2,3]:2/2/H |
| R01 | fixed | (0,2,3,10,11,15) | [0,1]:2/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R02 | fixed | (0,1,3,7,9) | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:4/1/M; [3,4]:2/2/H; [0,2]:3/1/M; [1,3]:6/2/H; [2,4]:6/2/H; [0,3]:7/1/M |
| R03 | fixed | (0,1,2,6,10,13) | [0,1]:1/2/H; [1,2]:1/2/H; [2,3]:4/2/H; [3,4]:4/2/H; [4,5]:3/1/M; [0,2]:2/1/M; [1,3]:5/1/M; [2,4]:8/1/M |
| R04 | fixed | (0,1,3,8,10,14) | [0,1]:1/1/M; [1,2]:2/2/H; [2,3]:5/1/M; [3,4]:2/2/H; [4,5]:4/1/M; [0,2]:3/1/M; [1,3]:7/2/H; [2,4]:7/2/H |
| R05 | fixed | (0,4,5,12,13,15) | [0,1]:4/1/M; [1,2]:1/2/H; [2,3]:7/1/M; [3,4]:1/2/H; [4,5]:2/1/M; [0,2]:5/1/M; [1,3]:8/2/H; [2,4]:8/2/H |
| R06 | fixed | (0,2,6,8,9) | [0,1]:2/2/H; [1,2]:4/1/M; [2,3]:2/2/H; [3,4]:1/1/M; [0,2]:6/2/H; [1,3]:6/2/H; [2,4]:3/1/M; [0,3]:8/1/M |
| R07 | fixed | (0,1,4,5,11,13) | [0,1]:1/2/H; [1,2]:3/1/M; [2,3]:1/2/H; [3,4]:6/1/M; [4,5]:2/1/M; [0,2]:4/2/H; [1,3]:4/2/H; [2,4]:7/1/M |
| R08 | fixed | (0,3,5,7,13,14) | [0,1]:3/1/M; [1,2]:2/2/H; [2,3]:2/2/H; [3,4]:6/1/M; [4,5]:1/1/M; [0,2]:5/1/M; [1,3]:4/1/M; [2,4]:8/1/M |

NEEDS: use `MEETING_07_m4.md` for the primary fresh/legacy separation, provenance, and independent reviews rather than interpreting these generated tables alone.

FOR THE OWNER: these exact coordinate computations give rule 28/64 vs fixed 30/64, and they test the frozen instrument rule without making an h(N) prize claim.
