# NBA trained-model inference verification

Run: 2026-12-08T22:04:29.296737+00:00. Status: research_forecasts_recorded.
Actual scheduled games and trained efficiency logistic artifact. The baseline columns are team-only probabilities; availability ranges come from the separately trained rotation model. Conditional ranges are sensitivity checks, not confidence intervals or weighted predictions. These outputs do not replace public picks.

| Game | Baseline home probability | Baseline away probability | Availability status | Scenarios | Conditional home range | Consistent winner |
|---|---:|---:|---|---:|---|---|
| BOS at ATL | 0.4571 | 0.5429 | conditional_research_only | 1 | 0.4910–0.4910 | BOS |
| SAS at MEM | 0.3142 | 0.6858 | conditional_research_only | 2 | 0.3175–0.3320 | SAS |
| CHI at ORL | 0.7307 | 0.2693 | conditional_research_only | 2 | 0.7269–0.7283 | ORL |
| CLE at MIA | 0.5489 | 0.4511 | conditional_research_only | 8 | 0.5376–0.5857 | MIA |
| DEN at GSW | 0.3915 | 0.6085 | conditional_research_only | 4 | 0.3658–0.3710 | DEN |
| DET at PHI | 0.4912 | 0.5088 | conditional_research_only | 4 | 0.4530–0.4794 | DET |
| HOU at LAC | 0.2633 | 0.7367 | conditional_research_only | 1 | 0.2691–0.2691 | HOU |
| IND at WAS | 0.4437 | 0.5563 | conditional_research_only | 2 | 0.4736–0.4753 | IND |
| MIN at SAC | 0.1700 | 0.8300 | conditional_research_only | 2 | 0.1559–0.1644 | MIN |
| NOP at BKN | 0.5800 | 0.4200 | conditional_research_only | 8 | 0.6175–0.6175 | BKN |
| NYK at CHA | 0.2945 | 0.7055 | conditional_research_only | 4 | 0.2683–0.2790 | NYK |
| OKC at PHX | 0.4449 | 0.5551 | conditional_research_only | 1 | 0.4693–0.4693 | OKC |
| POR at DAL | 0.4295 | 0.5705 | conditional_research_only | 4 | 0.4087–0.4281 | POR |
| TOR at MIL | 0.3777 | 0.6223 | conditional_research_only | 1 | 0.3609–0.3609 | TOR |
| UTA at LAL | 0.8258 | 0.1742 | conditional_research_only | 4 | 0.8380–0.8604 | LAL |
| ATL at POR | 0.5482 | 0.4518 | conditional_research_only | 2 | 0.5193–0.5360 | POR |
| CHA at WAS | 0.5525 | 0.4475 | conditional_research_only | 2 | 0.5738–0.5754 | WAS |
| DEN at UTA | 0.3255 | 0.6745 | conditional_research_only | 2 | 0.2968–0.2992 | DEN |
| GSW at CLE | 0.6975 | 0.3025 | conditional_research_only | 4 | 0.7039–0.7130 | CLE |
| MIL at MEM | 0.8034 | 0.1966 | conditional_research_only | 2 | 0.8197–0.8293 | MEM |
| MIN at PHX | 0.3938 | 0.6062 | conditional_research_only | 2 | 0.3715–0.3864 | MIN |
| NYK at MIA | 0.5148 | 0.4852 | conditional_research_only | 16 | 0.4809–0.5349 | unresolved |
| ORL at PHI | 0.6754 | 0.3246 | conditional_research_only | 1 | 0.6752–0.6752 | PHI |
| BOS at BKN | 0.1574 | 0.8426 | conditional_research_only | 1 | 0.1515–0.1515 | BOS |
| DET at IND | 0.2815 | 0.7185 | conditional_research_only | 4 | 0.2435–0.2636 | DET |
| HOU at CHI | 0.2047 | 0.7953 | conditional_research_only | 2 | 0.2047–0.2059 | HOU |
| LAC at SAS | 0.8598 | 0.1402 | conditional_research_only | 1 | 0.8557–0.8557 | SAS |
| NOP at SAC | 0.5318 | 0.4682 | conditional_research_only | 8 | 0.5944–0.5944 | SAC |
| TOR at OKC | 0.7024 | 0.2976 | conditional_research_only | 1 | 0.7029–0.7029 | OKC |
| ATL at PHX | 0.4946 | 0.5054 | conditional_research_only | 1 | 0.4807–0.4807 | ATL |
| BKN at DET | 0.8652 | 0.1348 | conditional_research_only | 4 | 0.8693–0.8809 | DET |
| GSW at MEM | 0.6937 | 0.3063 | conditional_research_only | 4 | 0.7067–0.7224 | MEM |
| MIA at CHI | 0.3600 | 0.6400 | conditional_research_only | 8 | 0.3274–0.3658 | MIA |
| MIL at DAL | 0.6938 | 0.3062 | conditional_research_only | 2 | 0.7141–0.7167 | DAL |
| MIN at UTA | 0.2398 | 0.7602 | conditional_research_only | 2 | 0.1938–0.2039 | MIN |
| NOP at LAL | 0.8659 | 0.1341 | conditional_research_only | 32 | 0.8852–0.9018 | LAL |
| NYK at HOU | 0.6987 | 0.3013 | conditional_research_only | 4 | 0.6733–0.6850 | HOU |
| PHI at ORL | 0.5107 | 0.4893 | conditional_research_only | 1 | 0.5144–0.5144 | ORL |
| TOR at CHA | 0.3897 | 0.6103 | conditional_research_only | 1 | 0.3882–0.3882 | TOR |
| WAS at BOS | 0.8762 | 0.1238 | conditional_research_only | 2 | 0.8688–0.8695 | BOS |
| DEN at POR | 0.5858 | 0.4142 | conditional_research_only | 4 | 0.5843–0.6031 | POR |
| SAS at CLE | 0.3486 | 0.6514 | conditional_research_only | 2 | 0.3474–0.3550 | SAS |

Each saved forecast carries model/input hashes, model and input observation times, missing inputs and uncertainty. Source freshness is limited to the archived assets. No unseen player/lineup data is manufactured.

## Multi-stat availability scenarios

| Game | Status | Scenarios | Home sensitivity range | Consistent winner |
|---|---|---:|---|---|
| BOS at ATL | conditional_research_only | 1 | 0.4977–0.4977 | BOS |
| SAS at MEM | conditional_research_only | 2 | 0.3092–0.3280 | SAS |
| CHI at ORL | conditional_research_only | 2 | 0.7235–0.7295 | ORL |
| CLE at MIA | conditional_research_only | 8 | 0.5413–0.5750 | MIA |
| DEN at GSW | conditional_research_only | 4 | 0.3331–0.3345 | DEN |
| DET at PHI | conditional_research_only | 4 | 0.4664–0.4807 | DET |
| HOU at LAC | conditional_research_only | 1 | 0.2659–0.2659 | HOU |
| IND at WAS | conditional_research_only | 2 | 0.4880–0.4928 | IND |
| MIN at SAC | conditional_research_only | 2 | 0.1687–0.1687 | MIN |
| NOP at BKN | conditional_research_only | 8 | 0.5889–0.5889 | BKN |
| NYK at CHA | conditional_research_only | 4 | 0.2190–0.2381 | NYK |
| OKC at PHX | conditional_research_only | 1 | 0.4774–0.4774 | OKC |
| POR at DAL | conditional_research_only | 4 | 0.3466–0.3828 | POR |
| TOR at MIL | conditional_research_only | 1 | 0.3962–0.3962 | TOR |
| UTA at LAL | conditional_research_only | 4 | 0.8182–0.8625 | LAL |
| ATL at POR | conditional_research_only | 2 | 0.5547–0.5861 | POR |
| CHA at WAS | conditional_research_only | 2 | 0.5946–0.5992 | WAS |
| DEN at UTA | conditional_research_only | 2 | 0.3082–0.3085 | DEN |
| GSW at CLE | conditional_research_only | 4 | 0.7096–0.7209 | CLE |
| MIL at MEM | conditional_research_only | 2 | 0.8207–0.8331 | MEM |
| MIN at PHX | conditional_research_only | 2 | 0.3950–0.3951 | MIN |
| NYK at MIA | conditional_research_only | 16 | 0.4060–0.4536 | NYK |
| ORL at PHI | conditional_research_only | 1 | 0.6427–0.6427 | PHI |
| BOS at BKN | conditional_research_only | 1 | 0.1483–0.1483 | BOS |
| DET at IND | conditional_research_only | 4 | 0.2538–0.2648 | DET |
| HOU at CHI | conditional_research_only | 2 | 0.2253–0.2306 | HOU |
| LAC at SAS | conditional_research_only | 1 | 0.8694–0.8694 | SAS |
| NOP at SAC | conditional_research_only | 8 | 0.5527–0.5527 | SAC |
| TOR at OKC | conditional_research_only | 1 | 0.7047–0.7047 | OKC |
| ATL at PHX | conditional_research_only | 1 | 0.4564–0.4564 | ATL |
| BKN at DET | conditional_research_only | 4 | 0.8688–0.8752 | DET |
| GSW at MEM | conditional_research_only | 4 | 0.7458–0.7627 | MEM |
| MIA at CHI | conditional_research_only | 8 | 0.3932–0.4212 | MIA |
| MIL at DAL | conditional_research_only | 2 | 0.6985–0.7044 | DAL |
| MIN at UTA | conditional_research_only | 2 | 0.2316–0.2316 | MIN |
| NOP at LAL | conditional_research_only | 32 | 0.8656–0.8998 | LAL |
| NYK at HOU | conditional_research_only | 4 | 0.6240–0.6490 | HOU |
| PHI at ORL | conditional_research_only | 1 | 0.5512–0.5512 | ORL |
| TOR at CHA | conditional_research_only | 1 | 0.4005–0.4005 | TOR |
| WAS at BOS | conditional_research_only | 2 | 0.8651–0.8673 | BOS |
| DEN at POR | conditional_research_only | 4 | 0.6240–0.6539 | POR |
| SAS at CLE | conditional_research_only | 2 | 0.3015–0.3124 | SAS |
## Ensemble scenario status

{"conditional_research_only": 42}
## Implementation acceptance

Status: passed; today’s games checked: 2.
This verifies model inference and conditional injury integration. It does not establish causal injury impacts, confirmed lineups, predictive interval coverage, wagering permissions, profitability or production promotion.

- PASS: today_has_forecasts
- PASS: nba:2026-12-08:BOS:ATL:probabilities
- PASS: nba:2026-12-08:BOS:ATL:pregame
- PASS: nba:2026-12-08:BOS:ATL:provenance
- PASS: nba:2026-12-08:BOS:ATL:missingness_and_uncertainty
- PASS: nba:2026-12-08:BOS:ATL:live_roster_injury_join
- PASS: nba:2026-12-08:BOS:ATL:scenario_reproducibility
- PASS: nba:2026-12-08:BOS:ATL:scenario_probabilities
- PASS: nba:2026-12-08:SAS:MEM:probabilities
- PASS: nba:2026-12-08:SAS:MEM:pregame
- PASS: nba:2026-12-08:SAS:MEM:provenance
- PASS: nba:2026-12-08:SAS:MEM:missingness_and_uncertainty
- PASS: nba:2026-12-08:SAS:MEM:live_roster_injury_join
- PASS: nba:2026-12-08:SAS:MEM:scenario_reproducibility
- PASS: nba:2026-12-08:SAS:MEM:scenario_probabilities