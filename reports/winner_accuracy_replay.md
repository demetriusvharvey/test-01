# Retrospective top-three winner ranking

A chronological day-start replay of fixed NBA/NFL Elo on archived final scores. The archive was retrieved after these games: this is not the live published forecast record, an untouched holdout, a verified pregame injury test, or proof of wagering profit. The model does not use injuries or sportsbook prices.

| Selection | Games | Accuracy | Brier | Log loss |
|---|---:|---:|---:|---:|
| Three highest-ranked per day | 1536 | 0.7441 | 0.1804 | 0.5425 |
| Every model favorite | 4327 | 0.6575 | 0.2157 | 0.6202 |
| 50% baseline on selected games | 1536 | 0.7441 | 0.2500 | 0.6931 |

Selected days: 545. Day-block accuracy interval: [0.7221860767729343, 0.7653127014829143].

| Winner forecast range | Games | Mean forecast | Observed win rate |
|---|---:|---:|---:|
| 0.50–0.60 | 107 | 0.5599 | 0.5421 |
| 0.60–0.70 | 296 | 0.6591 | 0.6081 |
| 0.70–0.80 | 627 | 0.7517 | 0.7640 |
| 0.80–1.00 | 506 | 0.8493 | 0.8419 |

Selection favors strong favorites and accuracy alone does not establish a pricing advantage. Sources lack original pregame publication timestamps; NBA upstream gambling-use rights remain unresolved. No old outcome is added to the site’s forward winner record.

## Archived sources

- https://boxscorelab.com/downloads/2022-23-team-game-results.csv — 1230 games, SHA-256 `40b9a2c4f50d040396c53a45e86d174dcfcb0af3d8105a1c53f33432cf088a86`, archived 2026-10-28T04:04:05.730265+00:00
- https://boxscorelab.com/downloads/2023-24-team-game-results.csv — 1230 games, SHA-256 `3f181cbcc8bda22aa878e59e34f638fc10961a9af9b6aaf2d622cccb8028afce`, archived 2026-10-28T04:04:05.850963+00:00
- https://boxscorelab.com/downloads/2024-25-team-game-results.csv — 1225 games, SHA-256 `61d696baa530a865f06169be4cfc0992de731c400317e484f9fa146cd6c2321b`, archived 2026-10-28T04:04:06.000392+00:00
- https://boxscorelab.com/downloads/2025-26-team-game-results.csv — 1225 games, SHA-256 `f2872cc98025595469847db9da3210521d7ea52ab5d43ce39ffd4f1e6ffbacf1`, archived 2026-10-28T04:04:06.133243+00:00
- https://boxscorelab.com/downloads/2026-27-team-game-results.csv — 423 games, SHA-256 `bbf446c14d29c0861700f63074030ba8119ecf1e1cb16444d6fdee6b6d15333c`, archived 2026-12-21T23:41:28.319785+00:00
- https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv — 4470 games, SHA-256 `5357a754c00d97c448ba366226b024afb96afbae980a88f0c1a188c456b8033d`, archived 2026-10-28T04:03:50.008929+00:00

## Machine-readable results

```json
{
  "accuracy_day_block_interval": [
    0.7221860767729343,
    0.7653127014829143
  ],
  "all_model_favorites": {
    "accuracy": 0.6574994222324937,
    "brier": 0.2157315963680062,
    "games": 4327,
    "log_loss": 0.6201949185216016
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
      "accuracy": 0.7484536082474227,
      "brier": 0.17538903832143032,
      "games": 485,
      "log_loss": 0.5333173005921312
    }
  },
  "by_league": {
    "NBA": {
      "accuracy": 0.7507374631268436,
      "brier": 0.17796406648222002,
      "games": 1356,
      "log_loss": 0.5370380782367272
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
      "actual_win_rate": 0.5420560747663551,
      "games": 107,
      "mean_forecast": 0.5598734535707343,
      "range": "0.50\u20130.60"
    },
    {
      "actual_win_rate": 0.6081081081081081,
      "games": 296,
      "mean_forecast": 0.6590974401347754,
      "range": "0.60\u20130.70"
    },
    {
      "actual_win_rate": 0.7639553429027113,
      "games": 627,
      "mean_forecast": 0.7517095951622291,
      "range": "0.70\u20130.80"
    },
    {
      "actual_win_rate": 0.841897233201581,
      "games": 506,
      "mean_forecast": 0.8493252225090967,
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
    "accuracy": 0.744140625,
    "brier": 0.18042168869470313,
    "games": 1536,
    "log_loss": 0.5424929530416469
  },
  "selected_days": 545,
  "source_games": 9803,
  "uninformative_50_percent": {
    "accuracy": 0.744140625,
    "brier": 0.25,
    "games": 1536,
    "log_loss": 0.6931471805599453
  }
}
```
