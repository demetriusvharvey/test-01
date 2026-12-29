# NBA trained-model inference verification

Run: 2026-12-29T18:17:57.474350+00:00. Status: research_forecasts_recorded.
Actual scheduled games and trained efficiency logistic artifact. The baseline columns are team-only probabilities; availability ranges come from the separately trained rotation model. Conditional ranges are sensitivity checks, not confidence intervals or weighted predictions. These outputs do not replace public picks.

| Game | Baseline home probability | Baseline away probability | Availability status | Scenarios | Conditional home range | Consistent winner |
|---|---:|---:|---|---:|---|---|
| BKN at POR | 0.7289 | 0.2711 | conditional_research_only | 2 | 0.7343–0.7447 | POR |
| CHI at ATL | 0.6363 | 0.3637 | conditional_research_only | 8 | 0.6484–0.6696 | ATL |
| HOU at LAL | 0.4956 | 0.5044 | conditional_research_only | 2 | 0.4818–0.5081 | unresolved |
| LAC at IND | 0.6811 | 0.3189 | conditional_research_only | 16 | 0.7148–0.7283 | IND |
| MIA at DAL | 0.5538 | 0.4462 | conditional_research_only | 1 | 0.5561–0.5561 | DAL |
| MIL at OKC | 0.8670 | 0.1330 | conditional_research_only | 1 | 0.8668–0.8668 | OKC |
| ORL at CHA | 0.5197 | 0.4803 | conditional_research_only | 2 | 0.4981–0.5038 | unresolved |
| PHI at SAC | 0.2626 | 0.7374 | conditional_research_only | 8 | 0.2503–0.2850 | PHI |
| SAS at MEM | 0.3293 | 0.6707 | conditional_research_only | 32 | 0.2677–0.3028 | SAS |
| BOS at CHI | 0.2458 | 0.7542 | conditional_research_only | 4 | 0.2343–0.2387 | BOS |
| HOU at GSW | 0.2734 | 0.7266 | conditional_research_only | 16 | 0.2644–0.2982 | HOU |
| NOP at DET | 0.8042 | 0.1958 | conditional_research_only | 4 | 0.7896–0.8020 | DET |
| NYK at UTA | 0.3856 | 0.6144 | conditional_research_only | 8 | 0.3479–0.3546 | NYK |
| PHI at PHX | 0.5679 | 0.4321 | conditional_research_only | 8 | 0.5411–0.5847 | PHX |
| WAS at TOR | 0.7379 | 0.2621 | conditional_research_only | 2 | 0.7103–0.7176 | TOR |
| BKN at SAC | 0.4454 | 0.5546 | conditional_research_only | 1 | 0.4639–0.4639 | BKN |
| DEN at MIN | 0.5099 | 0.4901 | conditional_research_only | 4 | 0.5320–0.5544 | MIN |
| LAC at CLE | 0.7141 | 0.2859 | conditional_research_only | 4 | 0.7502–0.7557 | CLE |
| LAL at NOP | 0.2930 | 0.7070 | conditional_research_only | 2 | 0.2879–0.3100 | LAL |
| MIA at OKC | 0.6761 | 0.3239 | conditional_research_only | 1 | 0.6763–0.6763 | OKC |
| MIL at ATL | 0.8188 | 0.1812 | conditional_research_only | 2 | 0.8145–0.8248 | ATL |
| NYK at PHX | 0.5622 | 0.4378 | conditional_research_only | 2 | 0.5539–0.5539 | PHX |
| ORL at IND | 0.4775 | 0.5225 | conditional_research_only | 4 | 0.4528–0.4623 | ORL |
| SAS at CHA | 0.3091 | 0.6909 | conditional_research_only | 16 | 0.2713–0.3097 | SAS |
| BOS at UTA | 0.1587 | 0.8413 | conditional_research_only | 4 | 0.1512–0.1550 | BOS |
| DAL at HOU | 0.7121 | 0.2879 | conditional_research_only | 1 | 0.7099–0.7099 | HOU |
| LAC at TOR | 0.6895 | 0.3105 | conditional_research_only | 4 | 0.7061–0.7121 | TOR |
| ORL at DET | 0.6379 | 0.3621 | conditional_research_only | 4 | 0.6032–0.6212 | DET |
| PHI at MIL | 0.3006 | 0.6994 | conditional_research_only | 8 | 0.2726–0.3091 | PHI |
| SAS at WAS | 0.1519 | 0.8481 | conditional_research_only | 16 | 0.1303–0.1546 | SAS |
| BKN at GSW | 0.6230 | 0.3770 | conditional_research_only | 16 | 0.6140–0.6527 | GSW |
| BOS at POR | 0.2592 | 0.7408 | conditional_research_only | 2 | 0.2726–0.2835 | BOS |
| CLE at CHA | 0.5653 | 0.4347 | conditional_research_only | 2 | 0.5615–0.5671 | CHA |
| DAL at ATL | 0.5994 | 0.4006 | conditional_research_only | 2 | 0.5902–0.6070 | ATL |
| LAL at CHI | 0.4269 | 0.5731 | conditional_research_only | 8 | 0.3871–0.4183 | LAL |
| MIA at NOP | 0.3713 | 0.6287 | conditional_research_only | 1 | 0.3794–0.3794 | MIA |
| MIN at IND | 0.4476 | 0.5524 | conditional_research_only | 8 | 0.3987–0.4180 | MIN |
| NYK at DEN | 0.6620 | 0.3380 | conditional_research_only | 4 | 0.6502–0.6612 | DEN |
| SAC at PHX | 0.8258 | 0.1742 | conditional_research_only | 1 | 0.8188–0.8188 | PHX |
| UTA at OKC | 0.8135 | 0.1865 | conditional_research_only | 4 | 0.8237–0.8279 | OKC |
| CHA at MIL | 0.3125 | 0.6875 | conditional_research_only | 2 | 0.3051–0.3099 | CHA |
| CLE at HOU | 0.7281 | 0.2719 | conditional_research_only | 1 | 0.7238–0.7238 | HOU |
| DET at DEN | 0.5656 | 0.4344 | conditional_research_only | 8 | 0.5615–0.5920 | DEN |
| LAC at WAS | 0.5032 | 0.4968 | conditional_research_only | 8 | 0.5475–0.5634 | WAS |
| LAL at TOR | 0.4171 | 0.5829 | conditional_research_only | 2 | 0.3823–0.4075 | LAL |
| MEM at ORL | 0.5812 | 0.4188 | conditional_research_only | 4 | 0.6249–0.6268 | ORL |
| SAC at OKC | 0.8873 | 0.1127 | conditional_research_only | 1 | 0.8795–0.8795 | OKC |
| SAS at MIN | 0.3744 | 0.6256 | conditional_research_only | 16 | 0.3648–0.4137 | SAS |
| ATL at PHI | 0.5214 | 0.4786 | conditional_research_only | 16 | 0.4986–0.5601 | unresolved |
| BKN at UTA | 0.5917 | 0.4083 | conditional_research_only | 4 | 0.5677–0.5749 | UTA |
| BOS at PHX | 0.3070 | 0.6930 | conditional_research_only | 1 | 0.3247–0.3247 | BOS |
| CHI at IND | 0.5765 | 0.4235 | conditional_research_only | 16 | 0.5969–0.6118 | IND |
| DAL at NOP | 0.3793 | 0.6207 | conditional_research_only | 1 | 0.3843–0.3843 | DAL |
| NYK at POR | 0.5379 | 0.4621 | conditional_research_only | 4 | 0.5289–0.5424 | POR |
| MIN at HOU | 0.6639 | 0.3361 | conditional_research_only | 2 | 0.6194–0.6292 | HOU |
| PHX at DEN | 0.6921 | 0.3079 | conditional_research_only | 2 | 0.6896–0.7000 | DEN |

Each saved forecast carries model/input hashes, model and input observation times, missing inputs and uncertainty. Source freshness is limited to the archived assets. No unseen player/lineup data is manufactured.

## Multi-stat availability scenarios

| Game | Status | Scenarios | Home sensitivity range | Consistent winner |
|---|---|---:|---|---|
| BKN at POR | conditional_research_only | 2 | 0.6969–0.6980 | POR |
| CHI at ATL | conditional_research_only | 8 | 0.6654–0.6785 | ATL |
| HOU at LAL | conditional_research_only | 2 | 0.4811–0.5303 | unresolved |
| LAC at IND | conditional_research_only | 16 | 0.7448–0.7787 | IND |
| MIA at DAL | conditional_research_only | 1 | 0.5542–0.5542 | DAL |
| MIL at OKC | conditional_research_only | 1 | 0.8665–0.8665 | OKC |
| ORL at CHA | conditional_research_only | 2 | 0.5741–0.5747 | CHA |
| PHI at SAC | conditional_research_only | 8 | 0.2376–0.2994 | PHI |
| SAS at MEM | conditional_research_only | 32 | 0.2583–0.3100 | SAS |
| BOS at CHI | conditional_research_only | 4 | 0.2154–0.2199 | BOS |
| HOU at GSW | conditional_research_only | 16 | 0.2779–0.3238 | HOU |
| NOP at DET | conditional_research_only | 4 | 0.7823–0.7931 | DET |
| NYK at UTA | conditional_research_only | 8 | 0.3510–0.3552 | NYK |
| PHI at PHX | conditional_research_only | 8 | 0.5395–0.6163 | PHX |
| WAS at TOR | conditional_research_only | 2 | 0.6684–0.6708 | TOR |
| BKN at SAC | conditional_research_only | 1 | 0.4481–0.4481 | BKN |
| DEN at MIN | conditional_research_only | 4 | 0.5365–0.5603 | MIN |
| LAC at CLE | conditional_research_only | 4 | 0.7797–0.7970 | CLE |
| LAL at NOP | conditional_research_only | 2 | 0.2799–0.3213 | LAL |
| MIA at OKC | conditional_research_only | 1 | 0.6589–0.6589 | OKC |
| MIL at ATL | conditional_research_only | 2 | 0.8367–0.8411 | ATL |
| NYK at PHX | conditional_research_only | 2 | 0.5432–0.5432 | PHX |
| ORL at IND | conditional_research_only | 4 | 0.4783–0.4989 | ORL |
| SAS at CHA | conditional_research_only | 16 | 0.3204–0.3653 | SAS |
| BOS at UTA | conditional_research_only | 4 | 0.1524–0.1548 | BOS |
| DAL at HOU | conditional_research_only | 1 | 0.7151–0.7151 | HOU |
| LAC at TOR | conditional_research_only | 4 | 0.6855–0.7075 | TOR |
| ORL at DET | conditional_research_only | 4 | 0.6025–0.6179 | DET |
| PHI at MIL | conditional_research_only | 8 | 0.2448–0.3077 | PHI |
| SAS at WAS | conditional_research_only | 16 | 0.1310–0.1565 | SAS |
| BKN at GSW | conditional_research_only | 16 | 0.6174–0.6676 | GSW |
| BOS at POR | conditional_research_only | 2 | 0.2295–0.2304 | BOS |
| CLE at CHA | conditional_research_only | 2 | 0.6088–0.6094 | CHA |
| DAL at ATL | conditional_research_only | 2 | 0.6114–0.6192 | ATL |
| LAL at CHI | conditional_research_only | 8 | 0.3647–0.4179 | LAL |
| MIA at NOP | conditional_research_only | 1 | 0.3935–0.3935 | MIA |
| MIN at IND | conditional_research_only | 8 | 0.4094–0.4450 | MIN |
| NYK at DEN | conditional_research_only | 4 | 0.6383–0.6460 | DEN |
| SAC at PHX | conditional_research_only | 1 | 0.8282–0.8282 | PHX |
| UTA at OKC | conditional_research_only | 4 | 0.7950–0.7979 | OKC |
| CHA at MIL | conditional_research_only | 2 | 0.2321–0.2326 | CHA |
| CLE at HOU | conditional_research_only | 1 | 0.7008–0.7008 | HOU |
| DET at DEN | conditional_research_only | 8 | 0.5753–0.5991 | DEN |
| LAC at WAS | conditional_research_only | 8 | 0.5784–0.6061 | WAS |
| LAL at TOR | conditional_research_only | 2 | 0.3297–0.3746 | LAL |
| MEM at ORL | conditional_research_only | 4 | 0.6094–0.6231 | ORL |
| SAC at OKC | conditional_research_only | 1 | 0.8710–0.8710 | OKC |
| SAS at MIN | conditional_research_only | 16 | 0.3579–0.4194 | SAS |
| ATL at PHI | conditional_research_only | 16 | 0.4728–0.5597 | unresolved |
| BKN at UTA | conditional_research_only | 4 | 0.5813–0.5857 | UTA |
| BOS at PHX | conditional_research_only | 1 | 0.3141–0.3141 | BOS |
| CHI at IND | conditional_research_only | 16 | 0.6242–0.6494 | IND |
| DAL at NOP | conditional_research_only | 1 | 0.4011–0.4011 | DAL |
| NYK at POR | conditional_research_only | 4 | 0.4725–0.4739 | NYK |
| MIN at HOU | conditional_research_only | 2 | 0.6054–0.6202 | HOU |
| PHX at DEN | conditional_research_only | 2 | 0.6881–0.6952 | DEN |
## Ensemble scenario status

{"conditional_research_only": 56}
## Implementation acceptance

Status: passed; today’s games checked: 9.
This verifies model inference and conditional injury integration. It does not establish causal injury impacts, confirmed lineups, predictive interval coverage, wagering permissions, profitability or production promotion.

- PASS: today_has_forecasts
- PASS: nba:2026-12-29:BKN:POR:probabilities
- PASS: nba:2026-12-29:BKN:POR:pregame
- PASS: nba:2026-12-29:BKN:POR:provenance
- PASS: nba:2026-12-29:BKN:POR:missingness_and_uncertainty
- PASS: nba:2026-12-29:BKN:POR:live_roster_injury_join
- PASS: nba:2026-12-29:BKN:POR:scenario_reproducibility
- PASS: nba:2026-12-29:BKN:POR:scenario_probabilities
- PASS: nba:2026-12-29:CHI:ATL:probabilities
- PASS: nba:2026-12-29:CHI:ATL:pregame
- PASS: nba:2026-12-29:CHI:ATL:provenance
- PASS: nba:2026-12-29:CHI:ATL:missingness_and_uncertainty
- PASS: nba:2026-12-29:CHI:ATL:live_roster_injury_join
- PASS: nba:2026-12-29:CHI:ATL:scenario_reproducibility
- PASS: nba:2026-12-29:CHI:ATL:scenario_probabilities
- PASS: nba:2026-12-29:HOU:LAL:probabilities
- PASS: nba:2026-12-29:HOU:LAL:pregame
- PASS: nba:2026-12-29:HOU:LAL:provenance
- PASS: nba:2026-12-29:HOU:LAL:missingness_and_uncertainty
- PASS: nba:2026-12-29:HOU:LAL:live_roster_injury_join
- PASS: nba:2026-12-29:HOU:LAL:scenario_reproducibility
- PASS: nba:2026-12-29:HOU:LAL:scenario_probabilities
- PASS: nba:2026-12-29:LAC:IND:probabilities
- PASS: nba:2026-12-29:LAC:IND:pregame
- PASS: nba:2026-12-29:LAC:IND:provenance
- PASS: nba:2026-12-29:LAC:IND:missingness_and_uncertainty
- PASS: nba:2026-12-29:LAC:IND:live_roster_injury_join
- PASS: nba:2026-12-29:LAC:IND:scenario_reproducibility
- PASS: nba:2026-12-29:LAC:IND:scenario_probabilities
- PASS: nba:2026-12-29:MIA:DAL:probabilities
- PASS: nba:2026-12-29:MIA:DAL:pregame
- PASS: nba:2026-12-29:MIA:DAL:provenance
- PASS: nba:2026-12-29:MIA:DAL:missingness_and_uncertainty
- PASS: nba:2026-12-29:MIA:DAL:live_roster_injury_join
- PASS: nba:2026-12-29:MIA:DAL:scenario_reproducibility
- PASS: nba:2026-12-29:MIA:DAL:scenario_probabilities
- PASS: nba:2026-12-29:MIL:OKC:probabilities
- PASS: nba:2026-12-29:MIL:OKC:pregame
- PASS: nba:2026-12-29:MIL:OKC:provenance
- PASS: nba:2026-12-29:MIL:OKC:missingness_and_uncertainty
- PASS: nba:2026-12-29:MIL:OKC:live_roster_injury_join
- PASS: nba:2026-12-29:MIL:OKC:scenario_reproducibility
- PASS: nba:2026-12-29:MIL:OKC:scenario_probabilities
- PASS: nba:2026-12-29:ORL:CHA:probabilities
- PASS: nba:2026-12-29:ORL:CHA:pregame
- PASS: nba:2026-12-29:ORL:CHA:provenance
- PASS: nba:2026-12-29:ORL:CHA:missingness_and_uncertainty
- PASS: nba:2026-12-29:ORL:CHA:live_roster_injury_join
- PASS: nba:2026-12-29:ORL:CHA:scenario_reproducibility
- PASS: nba:2026-12-29:ORL:CHA:scenario_probabilities
- PASS: nba:2026-12-29:PHI:SAC:probabilities
- PASS: nba:2026-12-29:PHI:SAC:pregame
- PASS: nba:2026-12-29:PHI:SAC:provenance
- PASS: nba:2026-12-29:PHI:SAC:missingness_and_uncertainty
- PASS: nba:2026-12-29:PHI:SAC:live_roster_injury_join
- PASS: nba:2026-12-29:PHI:SAC:scenario_reproducibility
- PASS: nba:2026-12-29:PHI:SAC:scenario_probabilities
- PASS: nba:2026-12-29:SAS:MEM:probabilities
- PASS: nba:2026-12-29:SAS:MEM:pregame
- PASS: nba:2026-12-29:SAS:MEM:provenance
- PASS: nba:2026-12-29:SAS:MEM:missingness_and_uncertainty
- PASS: nba:2026-12-29:SAS:MEM:live_roster_injury_join
- PASS: nba:2026-12-29:SAS:MEM:scenario_reproducibility
- PASS: nba:2026-12-29:SAS:MEM:scenario_probabilities