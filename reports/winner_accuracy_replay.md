# Retrospective top-three winner ranking

A chronological day-start replay of fixed NBA/NFL Elo on archived final scores. The archive was retrieved after these games: this is not the live published forecast record, an untouched holdout, a verified pregame injury test, or proof of wagering profit. The model does not use injuries or sportsbook prices.

| Selection | Games | Accuracy | Brier | Log loss |
|---|---:|---:|---:|---:|
| Three highest-ranked per day | 1554 | 0.7420 | 0.1811 | 0.5440 |
| Every model favorite | 4380 | 0.6571 | 0.2159 | 0.6206 |
| 50% baseline on selected games | 1554 | 0.7420 | 0.2500 | 0.6931 |

Selected days: 551. Day-block accuracy interval: [0.7202039515615042, 0.7636010362694301].

| Winner forecast range | Games | Mean forecast | Observed win rate |
|---|---:|---:|---:|
| 0.50–0.60 | 109 | 0.5603 | 0.5321 |
| 0.60–0.70 | 301 | 0.6591 | 0.6080 |
| 0.70–0.80 | 633 | 0.7517 | 0.7615 |
| 0.80–1.00 | 511 | 0.8492 | 0.8415 |

Selection favors strong favorites and accuracy alone does not establish a pricing advantage. Sources lack original pregame publication timestamps; NBA upstream gambling-use rights remain unresolved. No old outcome is added to the site’s forward winner record.

## Archived sources

- https://boxscorelab.com/downloads/2022-23-team-game-results.csv — 1230 games, SHA-256 `40b9a2c4f50d040396c53a45e86d174dcfcb0af3d8105a1c53f33432cf088a86`, archived 2026-10-28T04:04:05.730265+00:00
- https://boxscorelab.com/downloads/2023-24-team-game-results.csv — 1230 games, SHA-256 `3f181cbcc8bda22aa878e59e34f638fc10961a9af9b6aaf2d622cccb8028afce`, archived 2026-10-28T04:04:05.850963+00:00
- https://boxscorelab.com/downloads/2024-25-team-game-results.csv — 1225 games, SHA-256 `61d696baa530a865f06169be4cfc0992de731c400317e484f9fa146cd6c2321b`, archived 2026-10-28T04:04:06.000392+00:00
- https://boxscorelab.com/downloads/2025-26-team-game-results.csv — 1225 games, SHA-256 `f2872cc98025595469847db9da3210521d7ea52ab5d43ce39ffd4f1e6ffbacf1`, archived 2026-10-28T04:04:06.133243+00:00
- https://boxscorelab.com/downloads/2026-27-team-game-results.csv — 476 games, SHA-256 `4093d944f7e3618e2256106806af48c9dc7764de219827b9beb3425a4fd9fe61`, archived 2026-12-29T00:42:18.374201+00:00
- https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv — 4470 games, SHA-256 `5357a754c00d97c448ba366226b024afb96afbae980a88f0c1a188c456b8033d`, archived 2026-10-28T04:03:50.008929+00:00

## Machine-readable results

```json
{
  "accuracy_day_block_interval": [
    0.7202039515615042,
    0.7636010362694301
  ],
  "all_model_favorites": {
    "accuracy": 0.6570776255707762,
    "brier": 0.2159266865896065,
    "games": 4380,
    "log_loss": 0.6205983884999217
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
      "accuracy": 0.7415506958250497,
      "brier": 0.17779715887341088,
      "games": 503,
      "log_loss": 0.5383254919903169
    }
  },
  "by_league": {
    "NBA": {
      "accuracy": 0.7481804949053857,
      "brier": 0.17881190791653734,
      "games": 1374,
      "log_loss": 0.5388227552932663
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
      "actual_win_rate": 0.5321100917431193,
      "games": 109,
      "mean_forecast": 0.5603231203818795,
      "range": "0.50\u20130.60"
    },
    {
      "actual_win_rate": 0.6079734219269103,
      "games": 301,
      "mean_forecast": 0.659088733028835,
      "range": "0.60\u20130.70"
    },
    {
      "actual_win_rate": 0.7614533965244866,
      "games": 633,
      "mean_forecast": 0.7517220777842439,
      "range": "0.70\u20130.80"
    },
    {
      "actual_win_rate": 0.8414872798434442,
      "games": 511,
      "mean_forecast": 0.8492292971446207,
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
    "accuracy": 0.741956241956242,
    "brier": 0.18114285789092405,
    "games": 1554,
    "log_loss": 0.5440077268699585
  },
  "selected_days": 551,
  "source_games": 9856,
  "uninformative_50_percent": {
    "accuracy": 0.741956241956242,
    "brier": 0.25,
    "games": 1554,
    "log_loss": 0.6931471805599454
  }
}
```
