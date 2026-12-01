# P5 v2 — preserved layout rejection; v2 is not for INDEX

The judge accepted v2's data, arithmetic, sourcing and honesty statements but rejected its rendering. Specifically: the B1/B2 heading/subtitle system was unreadable, the categorical zero-rail row labels were squeezed and overlapping, and the panel-A count-axis title collided with the zero-rail label.

`plate_P5_prime_ladder_and_eyes_v3.*` changes layout only. The source files, SHA-256 values, kill maps, sign convention and all 45 eye coordinates are unchanged. V3 uses short B1/B2 headings in a reserved band; a 105-pixel zero-kill table strip with four horizontal, non-overlapping row keys inside the right side; and the shorter padded label `kills (count; log)`. Its generator renders at final size and hard-fails if any two of the 94 text artists intersect or any text is clipped. The delivered V3 reports `overlaps=0`.

V2 and its manifest remain as a failure record. V3 alone is the candidate plate.

NEEDS: Judge the replacement rendering; the numerical audit remains unchanged and has passed again.
FOR THE OWNER: The final V3 reports a complete text-collision check, not merely a successful PNG save; no data correction was needed or made.
