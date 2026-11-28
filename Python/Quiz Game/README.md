# Quiz Game Using Python

An interactive multiple-choice quiz game in Python with SQLite persistence for questions and player scores.

## Features
- Play interactive MCQ quiz with input validation (`A/B/C/D`)
- Instant answer feedback and final score/percentage summary
- Leaderboard stored in SQLite (`scores` table)
- Add custom MCQ questions or delete questions by ID

## Database Schema (`quiz_game.db`)
- **questions**: `id` (PK), `prompt`, `opt_a`, `opt_b`, `opt_c`, `opt_d`, `correct_opt`
- **scores**: `id` (PK), `player_name`, `score`, `total`, `played_at`

## Run
```bash
python main.py
```
