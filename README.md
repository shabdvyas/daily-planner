# Daily Planner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Plan today hour by hour and track what actually gets done.

## Features

- Add tasks with a time (`HH:MM`) and priority (low / medium / high)
- Tasks auto-sorted by time, with renumbered IDs
- Mark tasks done and see a live progress percentage
- Today's plan saved to `daily_plan.json` so it survives restarts
- Demo mode and an interactive menu

## How to Run

```bash
python3 daily_planner.py --demo
python3 daily_planner.py add "Gym" 07:00
python3 daily_planner.py list
python3 daily_planner.py done 1
python3 daily_planner.py
```

## Example output

```
Daily Plan - 2026-12-07  (1/4 done)
--------------------------------------------------
 1. [x] 07:00  Morning revision  (high)
 2. [ ] 09:00  School / study block  (high)
 3. [ ] 17:00  Build a Python project  (medium)
 4. [ ] 20:00  Read 20 pages  (low)
--------------------------------------------------
Progress: 1/4 (25%)
```

## Author

Author: Shabd Vyas
