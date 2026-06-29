# score_repository.py
# اسکور محفوظ کرنا اور پڑھنا — تمام DB آپریشنز یہاں

import datetime
from database import DatabaseConnection
from models import GameResult, UserProfile


class ScoreRepository:
    def __init__(self, db: DatabaseConnection):
        self.db = db
        self._create_table()

    def _create_table(self):
        with self.db.get_session() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS scores (
                    id               INTEGER PRIMARY KEY AUTOINCREMENT,
                    player_name      TEXT    NOT NULL,
                    category         TEXT    NOT NULL,
                    mode             TEXT    NOT NULL,
                    duration         TEXT    NOT NULL,
                    total_questions  INTEGER NOT NULL,
                    correct_answers  INTEGER NOT NULL,
                    percentage       REAL    NOT NULL,
                    time_played      REAL    NOT NULL,
                    played_at        TEXT    NOT NULL
                )
            """)
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_scores_player
                ON scores(player_name)
            """)

    def save(self, result: GameResult, user: UserProfile):
        dur_label = f"{user.duration} min" if user.duration else "Unlimited"
        cat       = getattr(user, 'category', 'math')
        played_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with self.db.get_session() as conn:
            conn.execute("""
                INSERT INTO scores
                (player_name, category, mode, duration,
                 total_questions, correct_answers, percentage,
                 time_played, played_at)
                VALUES (?,?,?,?,?,?,?,?,?)
            """, (
                result.player_name, cat, user.mode, dur_label,
                result.total_questions, result.correct_answers,
                result.get_percentage(), result.time_played, played_at
            ))

    def get_all(self) -> list:
        with self.db.get_session() as conn:
            rows = conn.execute("""
                SELECT * FROM scores
                ORDER BY played_at DESC
            """).fetchall()
            return [dict(r) for r in rows]

    def get_by_player(self, name: str) -> list:
        with self.db.get_session() as conn:
            rows = conn.execute("""
                SELECT * FROM scores
                WHERE LOWER(player_name) = LOWER(?)
                ORDER BY played_at DESC
            """, (name,)).fetchall()
            return [dict(r) for r in rows]

    def get_leaderboard(self, limit: int = 10) -> list:
        with self.db.get_session() as conn:
            rows = conn.execute("""
                SELECT
                    player_name,
                    MAX(percentage)    AS best_pct,
                    MAX(correct_answers) AS best_score,
                    COUNT(*)           AS games_played,
                    category,
                    mode
                FROM scores
                GROUP BY LOWER(player_name)
                ORDER BY best_pct DESC, best_score DESC
                LIMIT ?
            """, (limit,)).fetchall()
            return [dict(r) for r in rows]

    def get_stats(self, name: str) -> dict | None:
        with self.db.get_session() as conn:
            row = conn.execute("""
                SELECT
                    COUNT(*)             AS total_games,
                    SUM(correct_answers) AS total_correct,
                    SUM(total_questions) AS total_questions,
                    MAX(percentage)      AS best_percentage,
                    AVG(percentage)      AS avg_percentage
                FROM scores
                WHERE LOWER(player_name) = LOWER(?)
            """, (name,)).fetchone()
            return dict(row) if row and row['total_games'] else None
