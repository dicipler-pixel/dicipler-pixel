# Deficit certificate through v=306

Let MGR(k) be the set of moduli v for which a k-mark modular Golomb ruler exists; this is exactly the assertion C(v)>=k.  Direct calculation gives

  B(v)=m exactly when m^2-m+1 <= v <= m^2+m.

Buratti--Stinson, arXiv:2007.01908v2, Theorem 2.3, gives
MGR(11)={120,133} union {v:v>=135}.  D. M. Gordon,
*Modular Golomb Rulers and Almost Difference Sets*, arXiv:2408.16721v3
(11 April 2025), Section III, gives the exhaustive classifications

  MGR(12)={133,156,158,159} union {v:v>=161},
  MGR(13)={168,183} union {v:v>=193},
  MGR(14)={183} union {v:v>=225},
  MGR(15)={255} union {v:v>=267}.

Therefore the required (B(v)-2)-mark ruler exists in every modulus in each band:

  B=13, v=157..182: k=11;
  B=14, v=183..210: k=12;
  B=15, v=211..240: k=13;
  B=16, v=241..272: k=14;
  B=17, v=273..306: k=15.

Thus delta(v)<=2 for all 157<=v<=306.  Together with the already settled
range through 156, delta(v)<=2 for every v<=306.  The next band is
307<=v<=342, where B=18 and 16-mark rulers are required.  I did not find or
prove a classification of MGR(16), and make no nonexistence claim there.

Run `python3 certify_range.py`; its output is saved in certify_range.out:

  B=13: v=157..182; 11-mark MGR exists at every v; delta<=2
  B=14: v=183..210; 12-mark MGR exists at every v; delta<=2
  B=15: v=211..240; 13-mark MGR exists at every v; delta<=2
  B=16: v=241..272; 14-mark MGR exists at every v; delta<=2
  B=17: v=273..306; 15-mark MGR exists at every v; delta<=2
  CERTIFIED: delta(v)<=2 for every integer v in 157..306 (150 moduli)

## h(N)

A finite initial-interval certificate has no asymptotic consequence.  With the
choice t=floor(sqrt(N)/2), v=N+t in the supplied reduction, the estimates
B(v)>sqrt(v)-1 and C(v)<sqrt(v)+1/2 make floor(C(v)t/v)=0.  Hence a universal
bound delta<=2 would imply the stronger h(N)>sqrt(N)-3 for every N (and in
particular h(N)>=sqrt(N)-6).  My finite certificate gives this inequality for
N<=298, since 298+floor(sqrt(298)/2)=306.  No least modulus with delta>=3 was
found.
