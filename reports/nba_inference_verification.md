# NBA trained-model inference verification

Run: 2026-12-22T17:40:37.601326+00:00. Status: research_forecasts_recorded.
Actual scheduled games and trained efficiency logistic artifact. The baseline columns are team-only probabilities; availability ranges come from the separately trained rotation model. Conditional ranges are sensitivity checks, not confidence intervals or weighted predictions. These outputs do not replace public picks.

| Game | Baseline home probability | Baseline away probability | Availability status | Scenarios | Conditional home range | Consistent winner |
|---|---:|---:|---|---:|---|---|
| DAL at GSW | 0.4970 | 0.5030 | conditional_research_only | 64 | 0.4503–0.5219 | unresolved |
| DET at OKC | 0.6179 | 0.3821 | conditional_research_only | 2 | 0.6401–0.6464 | OKC |
| TOR at WAS | 0.3262 | 0.6738 | conditional_research_only | 8 | 0.3200–0.3498 | TOR |
| CHA at ORL | 0.6872 | 0.3128 | conditional_research_only | 1 | 0.7031–0.7031 | ORL |
| CHI at MIA | 0.6827 | 0.3173 | conditional_research_only | 2 | 0.6905–0.6917 | MIA |
| CLE at WAS | 0.3489 | 0.6511 | conditional_research_only | 8 | 0.3533–0.3784 | CLE |
| DAL at SAC | 0.2877 | 0.7123 | conditional_research_only | 4 | 0.2714–0.2899 | DAL |
| DEN at LAL | 0.6561 | 0.3439 | conditional_research_only | 4 | 0.7382–0.7393 | LAL |
| DET at ATL | 0.5215 | 0.4785 | conditional_research_only | 1 | 0.5586–0.5586 | ATL |
| GSW at LAC | 0.4907 | 0.5093 | conditional_research_only | 64 | 0.4219–0.4834 | GSW |
| HOU at PHI | 0.4753 | 0.5247 | conditional_research_only | 2 | 0.4780–0.4780 | HOU |
| IND at PHX | 0.6183 | 0.3817 | conditional_research_only | 8 | 0.6347–0.6623 | PHX |
| MIN at MIL | 0.1791 | 0.8209 | conditional_research_only | 2 | 0.1589–0.1707 | MIN |
| OKC at NOP | 0.2025 | 0.7975 | conditional_research_only | 2 | 0.1896–0.1938 | OKC |
| POR at BOS | 0.7184 | 0.2816 | conditional_research_only | 8 | 0.6620–0.6938 | BOS |
| SAS at BKN | 0.1654 | 0.8346 | conditional_research_only | 64 | 0.1246–0.1734 | SAS |
| TOR at MEM | 0.5666 | 0.4334 | conditional_research_only | 8 | 0.5264–0.5484 | MEM |
| UTA at NYK | 0.8229 | 0.1771 | conditional_research_only | 4 | 0.8440–0.8553 | NYK |
| DEN at GSW | 0.4160 | 0.5840 | conditional_research_only | 32 | 0.4990–0.5486 | unresolved |
| MIA at BOS | 0.6990 | 0.3010 | conditional_research_only | 2 | 0.6846–0.6912 | BOS |
| OKC at MIN | 0.5927 | 0.4073 | conditional_research_only | 4 | 0.5752–0.6025 | MIN |
| PHI at LAL | 0.6574 | 0.3426 | conditional_research_only | 4 | 0.6407–0.6412 | LAL |
| SAS at NYK | 0.4365 | 0.5635 | conditional_research_only | 32 | 0.4388–0.5031 | unresolved |
| CHA at ATL | 0.6881 | 0.3119 | conditional_research_only | 1 | 0.7053–0.7053 | ATL |
| DET at CHI | 0.4287 | 0.5713 | conditional_research_only | 2 | 0.4186–0.4199 | DET |
| IND at UTA | 0.4266 | 0.5734 | conditional_research_only | 4 | 0.4219–0.4280 | IND |
| MEM at LAC | 0.4481 | 0.5519 | conditional_research_only | 16 | 0.4218–0.4396 | MEM |
| NOP at BKN | 0.6063 | 0.3937 | conditional_research_only | 8 | 0.5329–0.5865 | BKN |
| PHX at DAL | 0.5655 | 0.4345 | conditional_research_only | 8 | 0.5473–0.5933 | DAL |
| POR at WAS | 0.2575 | 0.7425 | conditional_research_only | 16 | 0.2371–0.2711 | POR |
| TOR at ORL | 0.6295 | 0.3705 | conditional_research_only | 2 | 0.6343–0.6501 | ORL |
| ATL at SAS | 0.7454 | 0.2546 | conditional_research_only | 8 | 0.6956–0.7304 | SAS |
| BKN at NYK | 0.8139 | 0.1861 | conditional_research_only | 32 | 0.8298–0.8687 | NYK |
| CHA at MIA | 0.7180 | 0.2820 | conditional_research_only | 1 | 0.7048–0.7048 | MIA |
| IND at DEN | 0.6949 | 0.3051 | conditional_research_only | 8 | 0.6187–0.6255 | DEN |
| MEM at LAL | 0.7435 | 0.2565 | conditional_research_only | 8 | 0.7486–0.7526 | LAL |
| MIL at ORL | 0.8173 | 0.1827 | conditional_research_only | 1 | 0.8374–0.8374 | ORL |
| MIN at GSW | 0.3614 | 0.6386 | conditional_research_only | 32 | 0.3215–0.3855 | MIN |
| OKC at HOU | 0.5867 | 0.4133 | conditional_research_only | 2 | 0.5720–0.5786 | HOU |
| PHI at LAC | 0.4145 | 0.5855 | conditional_research_only | 8 | 0.3702–0.3827 | PHI |
| POR at DET | 0.5902 | 0.4098 | conditional_research_only | 4 | 0.5392–0.5677 | DET |
| UTA at SAC | 0.4713 | 0.5287 | conditional_research_only | 1 | 0.5027–0.5027 | SAC |
| WAS at CLE | 0.7547 | 0.2453 | conditional_research_only | 8 | 0.7289–0.7498 | CLE |
| CLE at BOS | 0.7976 | 0.2024 | conditional_research_only | 4 | 0.7749–0.7877 | BOS |
| GSW at PHX | 0.6220 | 0.3780 | conditional_research_only | 32 | 0.5905–0.6587 | PHX |
| MIN at DEN | 0.5050 | 0.4950 | conditional_research_only | 4 | 0.3775–0.3987 | MIN |
| NOP at TOR | 0.7670 | 0.2330 | conditional_research_only | 2 | 0.7675–0.7796 | TOR |
| BKN at POR | 0.7695 | 0.2305 | conditional_research_only | 32 | 0.7878–0.8382 | POR |
| CHI at ATL | 0.6815 | 0.3185 | conditional_research_only | 2 | 0.7218–0.7229 | ATL |
| HOU at LAL | 0.5412 | 0.4588 | conditional_research_only | 2 | 0.5239–0.5244 | LAL |
| LAC at IND | 0.6349 | 0.3651 | conditional_research_only | 16 | 0.6325–0.6506 | IND |
| MIA at DAL | 0.4485 | 0.5515 | conditional_research_only | 4 | 0.4558–0.4787 | MIA |
| MIL at OKC | 0.8696 | 0.1304 | conditional_research_only | 2 | 0.8797–0.8826 | OKC |
| ORL at CHA | 0.4287 | 0.5713 | conditional_research_only | 1 | 0.4087–0.4087 | ORL |
| PHI at SAC | 0.3069 | 0.6931 | conditional_research_only | 2 | 0.3090–0.3090 | PHI |
| SAS at MEM | 0.3014 | 0.6986 | conditional_research_only | 32 | 0.2771–0.3166 | SAS |

Each saved forecast carries model/input hashes, model and input observation times, missing inputs and uncertainty. Source freshness is limited to the archived assets. No unseen player/lineup data is manufactured.

## Multi-stat availability scenarios

| Game | Status | Scenarios | Home sensitivity range | Consistent winner |
|---|---|---:|---|---|
| DAL at GSW | conditional_research_only | 64 | 0.4345–0.5292 | unresolved |
| DET at OKC | conditional_research_only | 2 | 0.6249–0.6267 | OKC |
| TOR at WAS | conditional_research_only | 8 | 0.3422–0.3725 | TOR |
| CHA at ORL | conditional_research_only | 1 | 0.6781–0.6781 | ORL |
| CHI at MIA | conditional_research_only | 2 | 0.6800–0.6853 | MIA |
| CLE at WAS | conditional_research_only | 8 | 0.3614–0.3931 | CLE |
| DAL at SAC | conditional_research_only | 4 | 0.2584–0.2858 | DAL |
| DEN at LAL | conditional_research_only | 4 | 0.6873–0.7004 | LAL |
| DET at ATL | conditional_research_only | 1 | 0.5823–0.5823 | ATL |
| GSW at LAC | conditional_research_only | 64 | 0.3429–0.4295 | GSW |
| HOU at PHI | conditional_research_only | 2 | 0.4916–0.4916 | HOU |
| IND at PHX | conditional_research_only | 8 | 0.5688–0.6089 | PHX |
| MIN at MIL | conditional_research_only | 2 | 0.1950–0.2055 | MIN |
| OKC at NOP | conditional_research_only | 2 | 0.2284–0.2297 | OKC |
| POR at BOS | conditional_research_only | 8 | 0.6799–0.7285 | BOS |
| SAS at BKN | conditional_research_only | 64 | 0.1330–0.1729 | SAS |
| TOR at MEM | conditional_research_only | 8 | 0.5169–0.5486 | MEM |
| UTA at NYK | conditional_research_only | 4 | 0.8394–0.8690 | NYK |
| DEN at GSW | conditional_research_only | 32 | 0.4319–0.5013 | unresolved |
| MIA at BOS | conditional_research_only | 2 | 0.7023–0.7128 | BOS |
| OKC at MIN | conditional_research_only | 4 | 0.5822–0.5999 | MIN |
| PHI at LAL | conditional_research_only | 4 | 0.6375–0.6431 | LAL |
| SAS at NYK | conditional_research_only | 32 | 0.4610–0.5448 | unresolved |
| CHA at ATL | conditional_research_only | 1 | 0.6859–0.6859 | ATL |
| DET at CHI | conditional_research_only | 2 | 0.4190–0.4250 | DET |
| IND at UTA | conditional_research_only | 4 | 0.4055–0.4163 | IND |
| MEM at LAC | conditional_research_only | 16 | 0.3622–0.4012 | MEM |
| NOP at BKN | conditional_research_only | 8 | 0.5094–0.5621 | BKN |
| PHX at DAL | conditional_research_only | 8 | 0.5785–0.6401 | DAL |
| POR at WAS | conditional_research_only | 16 | 0.2619–0.3085 | POR |
| TOR at ORL | conditional_research_only | 2 | 0.6501–0.6696 | ORL |
| ATL at SAS | conditional_research_only | 8 | 0.6864–0.7069 | SAS |
| BKN at NYK | conditional_research_only | 32 | 0.8332–0.8868 | NYK |
| CHA at MIA | conditional_research_only | 1 | 0.6574–0.6574 | MIA |
| IND at DEN | conditional_research_only | 8 | 0.6404–0.6591 | DEN |
| MEM at LAL | conditional_research_only | 8 | 0.7601–0.7718 | LAL |
| MIL at ORL | conditional_research_only | 1 | 0.8243–0.8243 | ORL |
| MIN at GSW | conditional_research_only | 32 | 0.3446–0.4170 | MIN |
| OKC at HOU | conditional_research_only | 2 | 0.5956–0.5975 | HOU |
| PHI at LAC | conditional_research_only | 8 | 0.2973–0.3240 | PHI |
| POR at DET | conditional_research_only | 4 | 0.5474–0.5924 | DET |
| UTA at SAC | conditional_research_only | 1 | 0.4831–0.4831 | UTA |
| WAS at CLE | conditional_research_only | 8 | 0.7176–0.7441 | CLE |
| CLE at BOS | conditional_research_only | 4 | 0.7721–0.7957 | BOS |
| GSW at PHX | conditional_research_only | 32 | 0.5480–0.6355 | PHX |
| MIN at DEN | conditional_research_only | 4 | 0.4609–0.4866 | MIN |
| NOP at TOR | conditional_research_only | 2 | 0.7382–0.7545 | TOR |
| BKN at POR | conditional_research_only | 32 | 0.7639–0.8278 | POR |
| CHI at ATL | conditional_research_only | 2 | 0.7370–0.7417 | ATL |
| HOU at LAL | conditional_research_only | 2 | 0.5336–0.5397 | LAL |
| LAC at IND | conditional_research_only | 16 | 0.7100–0.7435 | IND |
| MIA at DAL | conditional_research_only | 4 | 0.4753–0.5098 | unresolved |
| MIL at OKC | conditional_research_only | 2 | 0.8532–0.8541 | OKC |
| ORL at CHA | conditional_research_only | 1 | 0.4386–0.4386 | ORL |
| PHI at SAC | conditional_research_only | 2 | 0.3002–0.3002 | PHI |
| SAS at MEM | conditional_research_only | 32 | 0.2748–0.3031 | SAS |
## Ensemble scenario status

{"conditional_research_only": 56}
## Implementation acceptance

Status: passed; today’s games checked: 3.
This verifies model inference and conditional injury integration. It does not establish causal injury impacts, confirmed lineups, predictive interval coverage, wagering permissions, profitability or production promotion.

- PASS: today_has_forecasts
- PASS: nba:2026-12-22:DAL:GSW:probabilities
- PASS: nba:2026-12-22:DAL:GSW:pregame
- PASS: nba:2026-12-22:DAL:GSW:provenance
- PASS: nba:2026-12-22:DAL:GSW:missingness_and_uncertainty
- PASS: nba:2026-12-22:DAL:GSW:live_roster_injury_join
- PASS: nba:2026-12-22:DAL:GSW:scenario_reproducibility
- PASS: nba:2026-12-22:DAL:GSW:scenario_probabilities
- PASS: nba:2026-12-22:DET:OKC:probabilities
- PASS: nba:2026-12-22:DET:OKC:pregame
- PASS: nba:2026-12-22:DET:OKC:provenance
- PASS: nba:2026-12-22:DET:OKC:missingness_and_uncertainty
- PASS: nba:2026-12-22:DET:OKC:live_roster_injury_join
- PASS: nba:2026-12-22:DET:OKC:scenario_reproducibility
- PASS: nba:2026-12-22:DET:OKC:scenario_probabilities
- PASS: nba:2026-12-22:TOR:WAS:probabilities
- PASS: nba:2026-12-22:TOR:WAS:pregame
- PASS: nba:2026-12-22:TOR:WAS:provenance
- PASS: nba:2026-12-22:TOR:WAS:missingness_and_uncertainty
- PASS: nba:2026-12-22:TOR:WAS:live_roster_injury_join
- PASS: nba:2026-12-22:TOR:WAS:scenario_reproducibility
- PASS: nba:2026-12-22:TOR:WAS:scenario_probabilities