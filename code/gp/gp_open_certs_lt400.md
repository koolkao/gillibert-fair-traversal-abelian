# Open case k² ≡ −1 (mod m), m odd, m < 400: certificates

One pair (m, k) per graph (2 ≤ k < m/2; GP(m, k) = GP(m, m − k)). A certificate is a Hamiltonian path of GP(m, k_used)
(k_used ∈ {k, m − k}, the same graph) with s ≥ (2m − 1)/3 spokes; by NOTE.md §9.1 this gives Fair Traversal.
Paths are in `gp_open_certs_lt400.json` and are re-checked by `python3 verify_certs.py`. Lean-checked (FTGPCert.lean): m < 150. Method `rim2run` (v1.8.3): two rim runs of crossing cells
(JSON fields `runs` = [start, length] and `ends`), found by `search/multirun.c` and rebuilt and checked by `search/emit.py`.

| m | k | method | spokes | needed | Lean |
|---|---|---|---|---|---|
| 5 | 2 | prop9.5 | 5 | 3 | yes |
| 13 | 5 | prop9.5 | 13 | 9 | yes |
| 17 | 4 | prop9.4 | 11 | 11 | yes |
| 25 | 7 | prop9.5 | 25 | 17 | yes |
| 29 | 12 | rimrun | 28 | 19 | yes |
| 37 | 6 | prop9.4 | 29 | 25 | yes |
| 41 | 9 | prop9.5 | 41 | 27 | yes |
| 53 | 23 | rimrun | 46 | 35 | yes |
| 61 | 11 | prop9.5 | 61 | 41 | yes |
| 65 | 8 | prop9.4 | 55 | 43 | yes |
| 65 | 18 | rimrun | 58 | 43 | yes |
| 73 | 27 | rimrun | 70 | 49 | yes |
| 85 | 13 | prop9.5 | 85 | 57 | yes |
| 85 | 38 | rimrun | 76 | 57 | yes |
| 89 | 34 | rimrun | 84 | 59 | yes |
| 97 | 22 | dfs-deep | 91 | 65 | yes |
| 101 | 10 | prop9.4 | 89 | 67 | yes |
| 109 | 33 | rimrun | 106 | 73 | yes |
| 113 | 15 | prop9.5 | 113 | 75 | yes |
| 125 | 57 | rimrun | 114 | 83 | yes |
| 137 | 37 | rimrun | 126 | 91 | yes |
| 145 | 12 | prop9.4 | 131 | 97 | yes |
| 145 | 17 | prop9.5 | 145 | 97 | yes |
| 149 | 44 | rimrun | 142 | 99 | yes |
| 157 | 28 | rim2run | 144 | 105 |  |
| 169 | 70 | rim2run | 144 | 113 |  |
| 173 | 80 | rimrun | 160 | 115 |  |
| 181 | 19 | prop9.5 | 181 | 121 |  |
| 185 | 43 | rimrun | 172 | 123 |  |
| 185 | 68 | rimrun | 174 | 123 |  |
| 193 | 81 | rim2run | 166 | 129 |  |
| 197 | 14 | prop9.4 | 181 | 131 |  |
| 205 | 32 | rim2run | 152 | 137 |  |
| 205 | 73 | rim2run | 178 | 137 |  |
| 221 | 21 | prop9.5 | 221 | 147 |  |
| 221 | 47 | rimrun | 216 | 147 |  |
| 229 | 107 | rimrun | 214 | 153 |  |
| 233 | 89 | rimrun | 220 | 155 |  |
| 241 | 64 | rimrun | 226 | 161 |  |
| 257 | 16 | prop9.4 | 239 | 171 |  |
| 265 | 23 | prop9.5 | 265 | 177 |  |
| 265 | 83 | rim2run | 234 | 177 |  |
| 269 | 82 | rimrun | 256 | 179 |  |
| 277 | 60 | rim2run | 242 | 185 |  |
| 281 | 53 | rim2run | 248 | 187 |  |
| 289 | 38 | rim2run | 232 | 193 |  |
| 293 | 138 | rimrun | 276 | 195 |  |
| 305 | 72 | rim2run | 288 | 203 |  |
| 305 | 133 | rim2run | 266 | 203 |  |
| 313 | 25 | prop9.5 | 313 | 209 |  |
| 317 | 114 | rimrun | 306 | 211 |  |
| 325 | 18 | prop9.4 | 305 | 217 |  |
| 325 | 57 | rimrun | 308 | 217 |  |
| 337 | 148 | rim2run | 300 | 225 |  |
| 349 | 136 | rimrun | 344 | 233 |  |
| 353 | 42 | rim2run | 256 | 235 |  |
| 365 | 27 | prop9.5 | 365 | 243 |  |
| 365 | 173 | rimrun | 346 | 243 |  |
| 373 | 104 | rim2run | 334 | 249 |  |
| 377 | 70 | rim2run | 334 | 251 |  |
| 377 | 99 | rimrun | 358 | 251 |  |
| 389 | 115 | rim2run | 370 | 259 |  |
| 397 | 63 | rimrun | 378 | 265 |  |

Certified: all 63 of 63 pairs (v1.8.3; the 16 pairs left open in v1.8.0–v1.8.2 are certified by method rim2run).
With Theorem 9 for the other cases, Fair Traversal therefore holds for every vertex-transitive GP(m, k) with m < 400 (the open case computer-certified, and Lean-checked for m < 150).
