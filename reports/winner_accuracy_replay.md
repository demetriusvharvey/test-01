# Retrospective top-three winner ranking

A chronological day-start replay of fixed NBA/NFL Elo on archived final scores. The archive was retrieved after these games: this is not the live published forecast record, an untouched holdout, a verified pregame injury test, or proof of wagering profit. The model does not use injuries or sportsbook prices.

| Selection | Games | Accuracy | Brier | Log loss |
|---|---:|---:|---:|---:|
| Three highest-ranked per day | 1519 | 0.7433 | 0.1808 | 0.5433 |
| Every model favorite | 4283 | 0.6577 | 0.2158 | 0.6203 |
| 50% baseline on selected games | 1519 | 0.7433 | 0.2500 | 0.6931 |

Selected days: 539. Day-block accuracy interval: [0.7210702341137124, 0.7642857142857142].

| Winner forecast range | Games | Mean forecast | Observed win rate |
|---|---:|---:|---:|
| 0.50–0.60 | 103 | 0.5597 | 0.5437 |
| 0.60–0.70 | 292 | 0.6592 | 0.6027 |
| 0.70–0.80 | 625 | 0.7517 | 0.7632 |
| 0.80–1.00 | 499 | 0.8491 | 0.8417 |

Selection favors strong favorites and accuracy alone does not establish a pricing advantage. Sources lack original pregame publication timestamps; NBA upstream gambling-use rights remain unresolved. No old outcome is added to the site’s forward winner record.

## Archived sources

- https://boxscorelab.com/downloads/2022-23-team-game-results.csv — 1230 games, SHA-256 `40b9a2c4f50d040396c53a45e86d174dcfcb0af3d8105a1c53f33432cf088a86`, archived 2026-10-28T04:04:05.730265+00:00
- https://boxscorelab.com/downloads/2023-24-team-game-results.csv — 1230 games, SHA-256 `3f181cbcc8bda22aa878e59e34f638fc10961a9af9b6aaf2d622cccb8028afce`, archived 2026-10-28T04:04:05.850963+00:00
- https://boxscorelab.com/downloads/2024-25-team-game-results.csv — 1225 games, SHA-256 `61d696baa530a865f06169be4cfc0992de731c400317e484f9fa146cd6c2321b`, archived 2026-10-28T04:04:06.000392+00:00
- https://boxscorelab.com/downloads/2025-26-team-game-results.csv — 1225 games, SHA-256 `f2872cc98025595469847db9da3210521d7ea52ab5d43ce39ffd4f1e6ffbacf1`, archived 2026-10-28T04:04:06.133243+00:00
- https://boxscorelab.com/downloads/2026-27-team-game-results.csv — 379 games, SHA-256 `980f31b9e4327b85923fcdf846fa01d8fc9007c021471232ebf8d764f57bd5dc`, archived 2026-12-15T13:53:27.786300+00:00
- https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv — 4470 games, SHA-256 `5357a754c00d97c448ba366226b024afb96afbae980a88f0c1a188c456b8033d`, archived 2026-10-28T04:03:50.008929+00:00

## Machine-readable results

```json
{
  "accuracy_day_block_interval": [
    0.7210702341137124,
    0.7642857142857142
  ],
  "all_model_favorites": {
    "accuracy": 0.6577165538174177,
    "brier": 0.21576174424748704,
    "games": 4283,
    "log_loss": 0.6202747368138357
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
      "accuracy": 0.7457264957264957,
      "brier": 0.17646022372206305,
      "games": 468,
      "log_loss": 0.5357498161462627
    }
  },
  "by_league": {
    "NBA": {
      "accuracy": 0.7498132935026139,
      "brier": 0.1783711540447514,
      "games": 1339,
      "log_loss": 0.5379355169964671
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
      "actual_win_rate": 0.5436893203883495,
      "games": 103,
      "mean_forecast": 0.5596909578223361,
      "range": "0.50\u20130.60"
    },
    {
      "actual_win_rate": 0.6027397260273972,
      "games": 292,
      "mean_forecast": 0.6591761334848008,
      "range": "0.60\u20130.70"
    },
    {
      "actual_win_rate": 0.7632,
      "games": 625,
      "mean_forecast": 0.7516507779223057,
      "range": "0.70\u20130.80"
    },
    {
      "actual_win_rate": 0.8416833667334669,
      "games": 499,
      "mean_forecast": 0.8491379944974992,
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
    "accuracy": 0.7432521395655036,
    "brier": 0.18080804144245938,
    "games": 1519,
    "log_loss": 0.5433450948263575
  },
  "selected_days": 539,
  "source_games": 9759,
  "uninformative_50_percent": {
    "accuracy": 0.7432521395655036,
    "brier": 0.25,
    "games": 1519,
    "log_loss": 0.6931471805599453
  }
}
```
