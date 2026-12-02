# NBA trained-model inference verification

Run: 2026-12-02T08:14:43.421147+00:00. Status: research_forecasts_recorded.
Actual scheduled games and trained efficiency logistic artifact. The baseline columns are team-only probabilities; availability ranges come from the separately trained rotation model. Conditional ranges are sensitivity checks, not confidence intervals or weighted predictions. These outputs do not replace public picks.

| Game | Baseline home probability | Baseline away probability | Availability status | Scenarios | Conditional home range | Consistent winner |
|---|---:|---:|---|---:|---|---|
| BKN at OKC | 0.8598 | 0.1402 | conditional_research_only | 1 | 0.8580–0.8580 | OKC |
| CHA at BOS | 0.8425 | 0.1575 | conditional_research_only | 1 | 0.8444–0.8444 | BOS |
| DEN at PHI | 0.6099 | 0.3901 | conditional_research_only | 2 | 0.5925–0.5951 | PHI |
| IND at ATL | 0.7425 | 0.2575 | conditional_research_only | 1 | 0.7654–0.7654 | ATL |
| LAL at NOP | 0.2396 | 0.7604 | conditional_research_only | 64 | 0.2395–0.2611 | LAL |
| MEM at DET | 0.6825 | 0.3175 | conditional_research_only | 8 | 0.7236–0.7470 | DET |
| MIN at LAC | 0.2873 | 0.7127 | conditional_research_only | 1 | 0.2291–0.2291 | MIN |
| NYK at MIL | 0.2286 | 0.7714 | conditional_research_only | 2 | 0.2091–0.2180 | NYK |
| ORL at DAL | 0.4752 | 0.5248 | conditional_research_only | 2 | 0.4481–0.4561 | ORL |
| SAC at PHX | 0.8248 | 0.1752 | conditional_research_only | 1 | 0.8159–0.8159 | PHX |
| TOR at SAS | 0.7188 | 0.2812 | conditional_research_only | 2 | 0.7153–0.7264 | SAS |
| CLE at CHI | 0.3943 | 0.6057 | conditional_research_only | 1 | 0.3872–0.3872 | CLE |
| UTA at POR | 0.8487 | 0.1513 | conditional_research_only | 1 | 0.8535–0.8535 | POR |
| WAS at MIA | 0.8437 | 0.1563 | conditional_research_only | 1 | 0.8333–0.8333 | MIA |
| PHI at ATL | 0.5652 | 0.4348 | conditional_research_only | 1 | 0.5937–0.5937 | ATL |
| SAS at DAL | 0.2651 | 0.7349 | conditional_research_only | 4 | 0.2397–0.2560 | SAS |
| BOS at DET | 0.5343 | 0.4657 | conditional_research_only | 8 | 0.5418–0.5714 | DET |
| MEM at POR | 0.6896 | 0.3104 | conditional_research_only | 1 | 0.7422–0.7422 | POR |
| LAC at MIN | 0.8035 | 0.1965 | conditional_research_only | 1 | 0.8463–0.8463 | MIN |
| LAL at OKC | 0.5652 | 0.4348 | conditional_research_only | 2 | 0.5507–0.5595 | OKC |
| MIL at UTA | 0.5905 | 0.4095 | conditional_research_only | 2 | 0.6062–0.6188 | UTA |
| ORL at CLE | 0.6249 | 0.3751 | conditional_research_only | 1 | 0.6158–0.6158 | CLE |
| PHX at HOU | 0.7049 | 0.2951 | conditional_research_only | 1 | 0.7132–0.7132 | HOU |
| SAC at DEN | 0.8403 | 0.1597 | conditional_research_only | 2 | 0.8393–0.8407 | DEN |
| WAS at NYK | 0.8593 | 0.1407 | conditional_research_only | 1 | 0.8556–0.8556 | NYK |
| BKN at CHI | 0.6885 | 0.3115 | conditional_research_only | 1 | 0.6914–0.6914 | CHI |
| CHA at TOR | 0.7717 | 0.2283 | conditional_research_only | 1 | 0.7820–0.7820 | TOR |
| GSW at NOP | 0.3865 | 0.6135 | conditional_research_only | 32 | 0.3827–0.4017 | GSW |
| MIA at IND | 0.3387 | 0.6613 | conditional_research_only | 1 | 0.3300–0.3300 | MIA |

Each saved forecast carries model/input hashes, model and input observation times, missing inputs and uncertainty. Source freshness is limited to the archived assets. No unseen player/lineup data is manufactured.

## Multi-stat availability scenarios

| Game | Status | Scenarios | Home sensitivity range | Consistent winner |
|---|---|---:|---|---|
| BKN at OKC | conditional_research_only | 1 | 0.8633–0.8633 | OKC |
| CHA at BOS | conditional_research_only | 1 | 0.8400–0.8400 | BOS |
| DEN at PHI | conditional_research_only | 2 | 0.6111–0.6246 | PHI |
| IND at ATL | conditional_research_only | 1 | 0.7608–0.7608 | ATL |
| LAL at NOP | conditional_research_only | 64 | 0.2605–0.2887 | LAL |
| MEM at DET | conditional_research_only | 8 | 0.7144–0.7501 | DET |
| MIN at LAC | conditional_research_only | 1 | 0.2406–0.2406 | MIN |
| NYK at MIL | conditional_research_only | 2 | 0.2179–0.2297 | NYK |
| ORL at DAL | conditional_research_only | 2 | 0.4068–0.4184 | ORL |
| SAC at PHX | conditional_research_only | 1 | 0.8078–0.8078 | PHX |
| TOR at SAS | conditional_research_only | 2 | 0.7519–0.7543 | SAS |
| CLE at CHI | conditional_research_only | 1 | 0.4290–0.4290 | CLE |
| UTA at POR | conditional_research_only | 1 | 0.8485–0.8485 | POR |
| WAS at MIA | conditional_research_only | 1 | 0.8206–0.8206 | MIA |
| PHI at ATL | conditional_research_only | 1 | 0.5832–0.5832 | ATL |
| SAS at DAL | conditional_research_only | 4 | 0.2190–0.2296 | SAS |
| BOS at DET | conditional_research_only | 8 | 0.5341–0.5790 | DET |
| MEM at POR | conditional_research_only | 1 | 0.7594–0.7594 | POR |
| LAC at MIN | conditional_research_only | 1 | 0.8386–0.8386 | MIN |
| LAL at OKC | conditional_research_only | 2 | 0.5829–0.5933 | OKC |
| MIL at UTA | conditional_research_only | 2 | 0.6200–0.6358 | UTA |
| ORL at CLE | conditional_research_only | 1 | 0.6056–0.6056 | CLE |
| PHX at HOU | conditional_research_only | 1 | 0.7193–0.7193 | HOU |
| SAC at DEN | conditional_research_only | 2 | 0.8287–0.8367 | DEN |
| WAS at NYK | conditional_research_only | 1 | 0.8554–0.8554 | NYK |
| BKN at CHI | conditional_research_only | 1 | 0.7601–0.7601 | CHI |
| CHA at TOR | conditional_research_only | 1 | 0.7661–0.7661 | TOR |
| GSW at NOP | conditional_research_only | 32 | 0.3648–0.3880 | GSW |
| MIA at IND | conditional_research_only | 1 | 0.3530–0.3530 | MIA |
## Ensemble scenario status

{"conditional_research_only": 29}
## Implementation acceptance

Status: passed; today’s games checked: 11.
This verifies model inference and conditional injury integration. It does not establish causal injury impacts, confirmed lineups, predictive interval coverage, wagering permissions, profitability or production promotion.

- PASS: today_has_forecasts
- PASS: nba:2026-12-02:BKN:OKC:probabilities
- PASS: nba:2026-12-02:BKN:OKC:pregame
- PASS: nba:2026-12-02:BKN:OKC:provenance
- PASS: nba:2026-12-02:BKN:OKC:missingness_and_uncertainty
- PASS: nba:2026-12-02:BKN:OKC:live_roster_injury_join
- PASS: nba:2026-12-02:BKN:OKC:scenario_reproducibility
- PASS: nba:2026-12-02:BKN:OKC:scenario_probabilities
- PASS: nba:2026-12-02:CHA:BOS:probabilities
- PASS: nba:2026-12-02:CHA:BOS:pregame
- PASS: nba:2026-12-02:CHA:BOS:provenance
- PASS: nba:2026-12-02:CHA:BOS:missingness_and_uncertainty
- PASS: nba:2026-12-02:CHA:BOS:live_roster_injury_join
- PASS: nba:2026-12-02:CHA:BOS:scenario_reproducibility
- PASS: nba:2026-12-02:CHA:BOS:scenario_probabilities
- PASS: nba:2026-12-02:DEN:PHI:probabilities
- PASS: nba:2026-12-02:DEN:PHI:pregame
- PASS: nba:2026-12-02:DEN:PHI:provenance
- PASS: nba:2026-12-02:DEN:PHI:missingness_and_uncertainty
- PASS: nba:2026-12-02:DEN:PHI:live_roster_injury_join
- PASS: nba:2026-12-02:DEN:PHI:scenario_reproducibility
- PASS: nba:2026-12-02:DEN:PHI:scenario_probabilities
- PASS: nba:2026-12-02:IND:ATL:probabilities
- PASS: nba:2026-12-02:IND:ATL:pregame
- PASS: nba:2026-12-02:IND:ATL:provenance
- PASS: nba:2026-12-02:IND:ATL:missingness_and_uncertainty
- PASS: nba:2026-12-02:IND:ATL:live_roster_injury_join
- PASS: nba:2026-12-02:IND:ATL:scenario_reproducibility
- PASS: nba:2026-12-02:IND:ATL:scenario_probabilities
- PASS: nba:2026-12-02:LAL:NOP:probabilities
- PASS: nba:2026-12-02:LAL:NOP:pregame
- PASS: nba:2026-12-02:LAL:NOP:provenance
- PASS: nba:2026-12-02:LAL:NOP:missingness_and_uncertainty
- PASS: nba:2026-12-02:LAL:NOP:live_roster_injury_join
- PASS: nba:2026-12-02:LAL:NOP:scenario_reproducibility
- PASS: nba:2026-12-02:LAL:NOP:scenario_probabilities
- PASS: nba:2026-12-02:MEM:DET:probabilities
- PASS: nba:2026-12-02:MEM:DET:pregame
- PASS: nba:2026-12-02:MEM:DET:provenance
- PASS: nba:2026-12-02:MEM:DET:missingness_and_uncertainty
- PASS: nba:2026-12-02:MEM:DET:live_roster_injury_join
- PASS: nba:2026-12-02:MEM:DET:scenario_reproducibility
- PASS: nba:2026-12-02:MEM:DET:scenario_probabilities
- PASS: nba:2026-12-02:MIN:LAC:probabilities
- PASS: nba:2026-12-02:MIN:LAC:pregame
- PASS: nba:2026-12-02:MIN:LAC:provenance
- PASS: nba:2026-12-02:MIN:LAC:missingness_and_uncertainty
- PASS: nba:2026-12-02:MIN:LAC:live_roster_injury_join
- PASS: nba:2026-12-02:MIN:LAC:scenario_reproducibility
- PASS: nba:2026-12-02:MIN:LAC:scenario_probabilities
- PASS: nba:2026-12-02:NYK:MIL:probabilities
- PASS: nba:2026-12-02:NYK:MIL:pregame
- PASS: nba:2026-12-02:NYK:MIL:provenance
- PASS: nba:2026-12-02:NYK:MIL:missingness_and_uncertainty
- PASS: nba:2026-12-02:NYK:MIL:live_roster_injury_join
- PASS: nba:2026-12-02:NYK:MIL:scenario_reproducibility
- PASS: nba:2026-12-02:NYK:MIL:scenario_probabilities
- PASS: nba:2026-12-02:ORL:DAL:probabilities
- PASS: nba:2026-12-02:ORL:DAL:pregame
- PASS: nba:2026-12-02:ORL:DAL:provenance
- PASS: nba:2026-12-02:ORL:DAL:missingness_and_uncertainty
- PASS: nba:2026-12-02:ORL:DAL:live_roster_injury_join
- PASS: nba:2026-12-02:ORL:DAL:scenario_reproducibility
- PASS: nba:2026-12-02:ORL:DAL:scenario_probabilities
- PASS: nba:2026-12-02:SAC:PHX:probabilities
- PASS: nba:2026-12-02:SAC:PHX:pregame
- PASS: nba:2026-12-02:SAC:PHX:provenance
- PASS: nba:2026-12-02:SAC:PHX:missingness_and_uncertainty
- PASS: nba:2026-12-02:SAC:PHX:live_roster_injury_join
- PASS: nba:2026-12-02:SAC:PHX:scenario_reproducibility
- PASS: nba:2026-12-02:SAC:PHX:scenario_probabilities
- PASS: nba:2026-12-02:TOR:SAS:probabilities
- PASS: nba:2026-12-02:TOR:SAS:pregame
- PASS: nba:2026-12-02:TOR:SAS:provenance
- PASS: nba:2026-12-02:TOR:SAS:missingness_and_uncertainty
- PASS: nba:2026-12-02:TOR:SAS:live_roster_injury_join
- PASS: nba:2026-12-02:TOR:SAS:scenario_reproducibility
- PASS: nba:2026-12-02:TOR:SAS:scenario_probabilities