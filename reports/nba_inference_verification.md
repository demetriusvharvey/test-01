# NBA trained-model inference verification

Run: 2026-12-16T04:52:02.608350+00:00. Status: research_forecasts_recorded.
Actual scheduled games and trained efficiency logistic artifact. The baseline columns are team-only probabilities; availability ranges come from the separately trained rotation model. Conditional ranges are sensitivity checks, not confidence intervals or weighted predictions. These outputs do not replace public picks.

| Game | Baseline home probability | Baseline away probability | Availability status | Scenarios | Conditional home range | Consistent winner |
|---|---:|---:|---|---:|---|---|
| CLE at ORL | 0.5679 | 0.4321 | conditional_research_only | 1 | 0.6012–0.6012 | ORL |
| DAL at BKN | 0.4065 | 0.5935 | conditional_research_only | 16 | 0.3339–0.3575 | DAL |
| GSW at IND | 0.5568 | 0.4432 | conditional_research_only | 4 | 0.5674–0.5875 | IND |
| LAC at CHA | 0.4994 | 0.5006 | conditional_research_only | 1 | 0.4914–0.4914 | LAC |
| LAL at MIN | 0.5772 | 0.4228 | conditional_research_only | 8 | 0.5476–0.5985 | MIN |
| MIA at MEM | 0.4893 | 0.5107 | conditional_research_only | 4 | 0.4689–0.4774 | MIA |
| MIL at HOU | 0.8719 | 0.1281 | conditional_research_only | 8 | 0.8700–0.8848 | HOU |
| NYK at NOP | 0.2603 | 0.7397 | conditional_research_only | 1 | 0.1971–0.1971 | NYK |
| PHX at DET | 0.7167 | 0.2833 | conditional_research_only | 1 | 0.7417–0.7417 | DET |
| SAC at OKC | 0.8757 | 0.1243 | conditional_research_only | 4 | 0.8663–0.8695 | OKC |
| SAS at TOR | 0.2601 | 0.7399 | conditional_research_only | 2 | 0.2373–0.2445 | SAS |
| UTA at CHI | 0.5996 | 0.4004 | conditional_research_only | 1 | 0.6040–0.6040 | CHI |
| WAS at BOS | 0.9065 | 0.0935 | conditional_research_only | 8 | 0.8939–0.9002 | BOS |
| ATL at DEN | 0.6553 | 0.3447 | conditional_research_only | 1 | 0.6351–0.6351 | DEN |
| DAL at PHI | 0.5932 | 0.4068 | conditional_research_only | 8 | 0.5734–0.5973 | PHI |
| POR at IND | 0.4110 | 0.5890 | conditional_research_only | 2 | 0.3722–0.3855 | POR |
| CHI at SAS | 0.8757 | 0.1243 | conditional_research_only | 1 | 0.8868–0.8868 | SAS |
| CLE at DET | 0.6617 | 0.3383 | conditional_research_only | 1 | 0.6846–0.6846 | DET |
| GSW at TOR | 0.5853 | 0.4147 | conditional_research_only | 4 | 0.5794–0.5953 | TOR |
| HOU at MEM | 0.4001 | 0.5999 | conditional_research_only | 4 | 0.3665–0.3876 | HOU |
| LAC at MIA | 0.7062 | 0.2938 | conditional_research_only | 2 | 0.6950–0.6997 | MIA |
| LAL at MIN | 0.5772 | 0.4228 | conditional_research_only | 8 | 0.5476–0.5985 | MIN |
| NYK at WAS | 0.2375 | 0.7625 | conditional_research_only | 2 | 0.2429–0.2494 | NYK |
| OKC at CHA | 0.2738 | 0.7262 | conditional_research_only | 2 | 0.2774–0.2789 | OKC |
| ORL at BKN | 0.3267 | 0.6733 | conditional_research_only | 2 | 0.2492–0.2504 | ORL |
| PHX at MIL | 0.3496 | 0.6504 | conditional_research_only | 4 | 0.3496–0.3634 | PHX |
| SAC at NOP | 0.5808 | 0.4192 | conditional_research_only | 2 | 0.4869–0.4920 | SAC |
| UTA at BOS | 0.8648 | 0.1352 | conditional_research_only | 4 | 0.8742–0.8778 | BOS |
| CHI at DAL | 0.6419 | 0.3581 | conditional_research_only | 8 | 0.6483–0.6704 | DAL |
| LAL at DEN | 0.5646 | 0.4354 | conditional_research_only | 2 | 0.5506–0.5755 | DEN |
| ORL at ATL | 0.5430 | 0.4570 | conditional_research_only | 1 | 0.5413–0.5413 | ATL |
| POR at CHA | 0.3325 | 0.6675 | conditional_research_only | 1 | 0.3062–0.3062 | POR |
| DET at BOS | 0.6515 | 0.3485 | conditional_research_only | 4 | 0.6277–0.6354 | BOS |
| GSW at MIL | 0.3693 | 0.6307 | conditional_research_only | 8 | 0.3744–0.3948 | GSW |
| HOU at TOR | 0.3685 | 0.6315 | conditional_research_only | 4 | 0.3292–0.3556 | HOU |
| IND at LAC | 0.5412 | 0.4588 | conditional_research_only | 2 | 0.5438–0.5577 | LAC |
| OKC at ATL | 0.4186 | 0.5814 | conditional_research_only | 2 | 0.4462–0.4481 | OKC |
| PHX at MEM | 0.5969 | 0.4031 | conditional_research_only | 2 | 0.5933–0.5962 | MEM |
| SAC at MIA | 0.8329 | 0.1671 | conditional_research_only | 4 | 0.8220–0.8282 | MIA |
| SAS at NOP | 0.1301 | 0.8699 | conditional_research_only | 1 | 0.0965–0.0965 | SAS |
| UTA at CLE | 0.7425 | 0.2575 | conditional_research_only | 1 | 0.7566–0.7566 | CLE |
| WAS at BKN | 0.6283 | 0.3717 | conditional_research_only | 4 | 0.5352–0.5455 | BKN |
| CHI at MIA | 0.7471 | 0.2529 | conditional_research_only | 2 | 0.7610–0.7650 | MIA |
| DEN at LAC | 0.4014 | 0.5986 | conditional_research_only | 1 | 0.4077–0.4077 | DEN |
| IND at LAL | 0.7196 | 0.2804 | conditional_research_only | 4 | 0.7080–0.7395 | LAL |
| MEM at NOP | 0.3234 | 0.6766 | conditional_research_only | 2 | 0.2691–0.2714 | MEM |
| MIL at SAS | 0.9187 | 0.0813 | conditional_research_only | 4 | 0.9194–0.9237 | SAS |
| NYK at CLE | 0.4801 | 0.5199 | conditional_research_only | 1 | 0.4575–0.4575 | NYK |
| PHI at CHA | 0.4360 | 0.5640 | conditional_research_only | 1 | 0.4471–0.4471 | PHI |
| PHX at MIN | 0.7103 | 0.2897 | conditional_research_only | 4 | 0.7120–0.7335 | MIN |
| POR at BKN | 0.3084 | 0.6916 | conditional_research_only | 2 | 0.2320–0.2331 | POR |
| SAC at ORL | 0.8103 | 0.1897 | conditional_research_only | 2 | 0.8167–0.8197 | ORL |
| DAL at GSW | 0.5569 | 0.4431 | conditional_research_only | 16 | 0.5203–0.5513 | GSW |
| DET at OKC | 0.5536 | 0.4464 | conditional_research_only | 2 | 0.5269–0.5287 | OKC |
| TOR at WAS | 0.3259 | 0.6741 | conditional_research_only | 4 | 0.3555–0.3728 | TOR |

Each saved forecast carries model/input hashes, model and input observation times, missing inputs and uncertainty. Source freshness is limited to the archived assets. No unseen player/lineup data is manufactured.

## Multi-stat availability scenarios

| Game | Status | Scenarios | Home sensitivity range | Consistent winner |
|---|---|---:|---|---|
| CLE at ORL | conditional_research_only | 1 | 0.6474–0.6474 | ORL |
| DAL at BKN | conditional_research_only | 16 | 0.3090–0.3290 | DAL |
| GSW at IND | conditional_research_only | 4 | 0.5964–0.6153 | IND |
| LAC at CHA | conditional_research_only | 1 | 0.5026–0.5026 | CHA |
| LAL at MIN | conditional_research_only | 8 | 0.5312–0.6133 | MIN |
| MIA at MEM | conditional_research_only | 4 | 0.4964–0.5073 | unresolved |
| MIL at HOU | conditional_research_only | 8 | 0.8463–0.8761 | HOU |
| NYK at NOP | conditional_research_only | 1 | 0.1989–0.1989 | NYK |
| PHX at DET | conditional_research_only | 1 | 0.7695–0.7695 | DET |
| SAC at OKC | conditional_research_only | 4 | 0.8478–0.8605 | OKC |
| SAS at TOR | conditional_research_only | 2 | 0.1907–0.2007 | SAS |
| UTA at CHI | conditional_research_only | 1 | 0.5778–0.5778 | CHI |
| WAS at BOS | conditional_research_only | 8 | 0.8822–0.8920 | BOS |
| ATL at DEN | conditional_research_only | 1 | 0.6338–0.6338 | DEN |
| DAL at PHI | conditional_research_only | 8 | 0.5520–0.5688 | PHI |
| POR at IND | conditional_research_only | 2 | 0.3585–0.3736 | POR |
| CHI at SAS | conditional_research_only | 1 | 0.9001–0.9001 | SAS |
| CLE at DET | conditional_research_only | 1 | 0.6917–0.6917 | DET |
| GSW at TOR | conditional_research_only | 4 | 0.5721–0.5909 | TOR |
| HOU at MEM | conditional_research_only | 4 | 0.3708–0.4076 | HOU |
| LAC at MIA | conditional_research_only | 2 | 0.6874–0.6908 | MIA |
| LAL at MIN | conditional_research_only | 8 | 0.5312–0.6133 | MIN |
| NYK at WAS | conditional_research_only | 2 | 0.2487–0.2526 | NYK |
| OKC at CHA | conditional_research_only | 2 | 0.3059–0.3265 | OKC |
| ORL at BKN | conditional_research_only | 2 | 0.2221–0.2262 | ORL |
| PHX at MIL | conditional_research_only | 4 | 0.4312–0.4615 | PHX |
| SAC at NOP | conditional_research_only | 2 | 0.5217–0.5234 | NOP |
| UTA at BOS | conditional_research_only | 4 | 0.8544–0.8637 | BOS |
| CHI at DAL | conditional_research_only | 8 | 0.6581–0.6734 | DAL |
| LAL at DEN | conditional_research_only | 2 | 0.5525–0.6016 | DEN |
| ORL at ATL | conditional_research_only | 1 | 0.5242–0.5242 | ATL |
| POR at CHA | conditional_research_only | 1 | 0.2898–0.2898 | POR |
| DET at BOS | conditional_research_only | 4 | 0.6413–0.6588 | BOS |
| GSW at MIL | conditional_research_only | 8 | 0.4201–0.4537 | GSW |
| HOU at TOR | conditional_research_only | 4 | 0.3005–0.3421 | HOU |
| IND at LAC | conditional_research_only | 2 | 0.5271–0.5433 | LAC |
| OKC at ATL | conditional_research_only | 2 | 0.4779–0.5017 | unresolved |
| PHX at MEM | conditional_research_only | 2 | 0.6575–0.6637 | MEM |
| SAC at MIA | conditional_research_only | 4 | 0.8208–0.8241 | MIA |
| SAS at NOP | conditional_research_only | 1 | 0.0898–0.0898 | SAS |
| UTA at CLE | conditional_research_only | 1 | 0.7065–0.7065 | CLE |
| WAS at BKN | conditional_research_only | 4 | 0.4946–0.5056 | unresolved |
| CHI at MIA | conditional_research_only | 2 | 0.7440–0.7470 | MIA |
| DEN at LAC | conditional_research_only | 1 | 0.4023–0.4023 | DEN |
| IND at LAL | conditional_research_only | 4 | 0.6764–0.7318 | LAL |
| MEM at NOP | conditional_research_only | 2 | 0.2757–0.2813 | MEM |
| MIL at SAS | conditional_research_only | 4 | 0.9194–0.9280 | SAS |
| NYK at CLE | conditional_research_only | 1 | 0.4112–0.4112 | NYK |
| PHI at CHA | conditional_research_only | 1 | 0.4639–0.4639 | PHI |
| PHX at MIN | conditional_research_only | 4 | 0.7440–0.7688 | MIN |
| POR at BKN | conditional_research_only | 2 | 0.2029–0.2067 | POR |
| SAC at ORL | conditional_research_only | 2 | 0.8358–0.8367 | ORL |
| DAL at GSW | conditional_research_only | 16 | 0.4934–0.5140 | unresolved |
| DET at OKC | conditional_research_only | 2 | 0.4979–0.5217 | unresolved |
| TOR at WAS | conditional_research_only | 4 | 0.4019–0.4222 | TOR |
## Ensemble scenario status

{"conditional_research_only": 55}
## Implementation acceptance

Status: incomplete; today’s games checked: 0.
This verifies model inference and conditional injury integration. It does not establish causal injury impacts, confirmed lineups, predictive interval coverage, wagering permissions, profitability or production promotion.

- MISSING: today_has_forecasts