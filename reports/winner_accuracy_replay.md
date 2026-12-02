# Retrospective top-three winner ranking

A chronological day-start replay of fixed NBA/NFL Elo on archived final scores. The archive was retrieved after these games: this is not the live published forecast record, an untouched holdout, a verified pregame injury test, or proof of wagering profit. The model does not use injuries or sportsbook prices.

| Selection | Games | Accuracy | Brier | Log loss |
|---|---:|---:|---:|---:|
| Three highest-ranked per day | 1486 | 0.7483 | 0.1779 | 0.5364 |
| Every model favorite | 4206 | 0.6595 | 0.2149 | 0.6182 |
| 50% baseline on selected games | 1486 | 0.7483 | 0.2500 | 0.6931 |

Selected days: 527. Day-block accuracy interval: [0.7249666221628839, 0.7703156480859638].

| Winner forecast range | Games | Mean forecast | Observed win rate |
|---|---:|---:|---:|
| 0.50–0.60 | 99 | 0.5603 | 0.5455 |
| 0.60–0.70 | 286 | 0.6590 | 0.6049 |
| 0.70–0.80 | 615 | 0.7516 | 0.7675 |
| 0.80–1.00 | 486 | 0.8492 | 0.8498 |

Selection favors strong favorites and accuracy alone does not establish a pricing advantage. Sources lack original pregame publication timestamps; NBA upstream gambling-use rights remain unresolved. No old outcome is added to the site’s forward winner record.

## Archived sources

- https://boxscorelab.com/downloads/2022-23-team-game-results.csv — 1230 games, SHA-256 `40b9a2c4f50d040396c53a45e86d174dcfcb0af3d8105a1c53f33432cf088a86`, archived 2026-10-28T04:04:05.730265+00:00
- https://boxscorelab.com/downloads/2023-24-team-game-results.csv — 1230 games, SHA-256 `3f181cbcc8bda22aa878e59e34f638fc10961a9af9b6aaf2d622cccb8028afce`, archived 2026-10-28T04:04:05.850963+00:00
- https://boxscorelab.com/downloads/2024-25-team-game-results.csv — 1225 games, SHA-256 `61d696baa530a865f06169be4cfc0992de731c400317e484f9fa146cd6c2321b`, archived 2026-10-28T04:04:06.000392+00:00
- https://boxscorelab.com/downloads/2025-26-team-game-results.csv — 1225 games, SHA-256 `f2872cc98025595469847db9da3210521d7ea52ab5d43ce39ffd4f1e6ffbacf1`, archived 2026-10-28T04:04:06.133243+00:00
- https://boxscorelab.com/downloads/2026-27-team-game-results.csv — 302 games, SHA-256 `6b9b356eee6e5f320032390760d223b35dfd70ea286aaa1e4bc39ee71a2aaf6d`, archived 2026-12-02T08:14:41.621568+00:00
- https://github.com/nflverse/nflverse-data/releases/download/schedules/games.csv — 4470 games, SHA-256 `5357a754c00d97c448ba366226b024afb96afbae980a88f0c1a188c456b8033d`, archived 2026-10-28T04:03:50.008929+00:00

## Machine-readable results

```json
{
  "accuracy_day_block_interval": [
    0.7249666221628839,
    0.7703156480859638
  ],
  "all_model_favorites": {
    "accuracy": 0.6595339990489777,
    "brier": 0.2148972051851873,
    "games": 4206,
    "log_loss": 0.6182149917054449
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
      "accuracy": 0.7632183908045977,
      "brier": 0.16616214164462667,
      "games": 435,
      "log_loss": 0.5115458575096468
    }
  },
  "by_league": {
    "NBA": {
      "accuracy": 0.7557427258805512,
      "brier": 0.1749893737974037,
      "games": 1306,
      "log_loss": 0.5299289366910528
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
      "actual_win_rate": 0.5454545454545454,
      "games": 99,
      "mean_forecast": 0.5602632464280431,
      "range": "0.50\u20130.60"
    },
    {
      "actual_win_rate": 0.6048951048951049,
      "games": 286,
      "mean_forecast": 0.6589766171113122,
      "range": "0.60\u20130.70"
    },
    {
      "actual_win_rate": 0.767479674796748,
      "games": 615,
      "mean_forecast": 0.7516489389409937,
      "range": "0.70\u20130.80"
    },
    {
      "actual_win_rate": 0.8497942386831275,
      "games": 486,
      "mean_forecast": 0.8492085716131464,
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
    "accuracy": 0.7483176312247645,
    "brier": 0.1778900147137166,
    "games": 1486,
    "log_loss": 0.5364284879552371
  },
  "selected_days": 527,
  "source_games": 9682,
  "uninformative_50_percent": {
    "accuracy": 0.7483176312247645,
    "brier": 0.25,
    "games": 1486,
    "log_loss": 0.6931471805599453
  }
}
```
