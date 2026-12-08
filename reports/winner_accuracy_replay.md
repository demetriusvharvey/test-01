# Retrospective top-three winner ranking

A chronological day-start replay of fixed NBA/NFL Elo on archived final scores. The archive was retrieved after these games: this is not the live published forecast record, an untouched holdout, a verified pregame injury test, or proof of wagering profit. The model does not use injuries or sportsbook prices.

| Selection | Games | Accuracy | Brier | Log loss |
|---|---:|---:|---:|---:|
| Three highest-ranked per day | 1505 | 0.7455 | 0.1796 | 0.5405 |
| Every model favorite | 4243 | 0.6585 | 0.2153 | 0.6193 |
| 50% baseline on selected games | 1505 | 0.7455 | 0.2500 | 0.6931 |

Selected days: 534. Day-block accuracy interval: [0.7235176548967355, 0.7662424648359009].

| Winner forecast range | Games | Mean forecast | Observed win rate |
|---|---:|---:|---:|
| 0.50–0.60 | 102 | 0.5601 | 0.5490 |
| 0.60–0.70 | 290 | 0.6591 | 0.6034 |
| 0.70–0.80 | 620 | 0.7518 | 0.7645 |
| 0.80–1.00 | 493 | 0.8491 | 0.8458 |

Selection favors strong favorites and accuracy alone does not establish a pricing advantage. Sources lack original pregame publication timestamps; NBA upstream gambling-use rights remain unresolved. No old outcome is added to the site’s forward winner record.

## Archived sources

- https://boxscorelab.com/downloads/2022-23-team-game-results.csv — 1230 games, SHA-256 `40b9a2c4f50d040396c53a45e86d174dcfcb0af3d8105a1c53f33432cf088a86`, archived 2026-10-28T04:04:05.730265+00:00
- https://boxscorelab.com/downloads/2023-24-team-game-results.csv — 1230 games, SHA-256 `3f181cbcc8bda22aa878e59e34f638fc10961a9af9b6aaf2d622cccb8028afce`, archived 2026-10-28T04:04:05.850963+00:00
- https://boxscorelab.com/downloads/2024-25-team-game-results.csv — 1225 games, SHA-256 `61d696baa530a865f06169be4cfc0992de731c400317e484f9fa146cd6c2321b`, archived 2026-10-28T04:04:06.000392+00:00
- https://boxscorelab.com/downloads/2025-26-team-game-results.csv — 1225 games, SHA-256 `f2872cc98025595469847db9da3210521d7ea52ab5d43ce39ffd4f1e6ffbacf1`, archived 2026-10-28T04:04:06.133243+00:00
- https://boxscorelab.com/downloads/2026-27-team-game-results.csv — 339 games, SHA-256 `240c202016048c274ffd3d328b4301b7ddd1662b818d1c559fb7d3b939102bba`, archived 2026-12-08T13:47:09.398056+00:00
- https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv — 4470 games, SHA-256 `5357a754c00d97c448ba366226b024afb96afbae980a88f0c1a188c456b8033d`, archived 2026-10-28T04:03:50.008929+00:00

## Machine-readable results

```json
{
  "accuracy_day_block_interval": [
    0.7235176548967355,
    0.7662424648359009
  ],
  "all_model_favorites": {
    "accuracy": 0.658496346924346,
    "brier": 0.21534705277408167,
    "games": 4243,
    "log_loss": 0.6192670496536898
  },
  "by_calendar_year": {
    "2024": {
      "accuracy": 0.746641074856046,
      "brier": 0.17941961690136699,
      "games": 521,
      "log_loss": 0.5387270553134316
    },
    "2025": {
      "accuracy": 0.7377358490566037,
      "brier": 0.18601209404444927,
      "games": 530,
      "log_loss": 0.5545914891820531
    },
    "2026": {
      "accuracy": 0.7533039647577092,
      "brier": 0.172404616317237,
      "games": 454,
      "log_loss": 0.5259898531307785
    }
  },
  "by_league": {
    "NBA": {
      "accuracy": 0.7524528301886793,
      "brier": 0.17700172556379035,
      "games": 1325,
      "log_loss": 0.5346144427344844
    },
    "NFL": {
      "accuracy": 0.6944444444444444,
      "brier": 0.1989357760287427,
      "games": 180,
      "log_loss": 0.5835863432387084
    }
  },
  "first_test_date": "2024-01-01",
  "reliability": [
    {
      "actual_win_rate": 0.5490196078431373,
      "games": 102,
      "mean_forecast": 0.5601343345825969,
      "range": "0.50\u20130.60"
    },
    {
      "actual_win_rate": 0.603448275862069,
      "games": 290,
      "mean_forecast": 0.6590908325813216,
      "range": "0.60\u20130.70"
    },
    {
      "actual_win_rate": 0.7645161290322581,
      "games": 620,
      "mean_forecast": 0.7517923716771583,
      "range": "0.70\u20130.80"
    },
    {
      "actual_win_rate": 0.845841784989858,
      "games": 493,
      "mean_forecast": 0.8490702340284122,
      "range": "0.80\u20131.00"
    }
  ],
  "sample_game_ids": [
    "nba:2024-01-01:CHA:DEN",
    "nba:2024-01-01:DET:HOU",
    "nba:2024-01-01:IND:MIL",
    "nba:2024-01-02:CHA:SAC",
    "nba:2024-01-02:SAS:MEM"
  ],
  "selected": {
    "accuracy": 0.7455149501661129,
    "brier": 0.17962506714763848,
    "games": 1505,
    "log_loss": 0.5404715471137272
  },
  "selected_days": 534,
  "source_games": 9719,
  "uninformative_50_percent": {
    "accuracy": 0.7455149501661129,
    "brier": 0.25,
    "games": 1505,
    "log_loss": 0.6931471805599453
  }
}
```
