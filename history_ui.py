# history_ui.py

from score_repository import ScoreRepository
from database import DatabaseConnection


class HistoryUI:

    def __init__(self):
        db        = DatabaseConnection()
        self.repo = ScoreRepository(db)

    @staticmethod
    def _line(char="─", width=70):
        print(char * width)

    @staticmethod
    def _fmt_time(seconds: float) -> str:
        m, s = divmod(int(seconds), 60)
        return f"{m:02d}:{s:02d}"

    def show_all_history(self):
        rows = self.repo.get_all()

        if not rows:
            print("\n  No history found.")
            return

        print("\n" + "═" * 70)
        print(f"  {'#':<4} {'Player':<12} {'Cat':<7} {'Mode':<8} "
              f"{'Q':<5} {'✅':<5} {'%':<7} {'Time':<7} {'Date'}")
        self._line()

        for i, r in enumerate(rows, 1):
            print(f"  {i:<4} {r['player_name']:<12} {r['category']:<7} "
                  f"{r['mode']:<8} {r['total_questions']:<5} "
                  f"{r['correct_answers']:<5} {r['percentage']:<7.1f} "
                  f"{self._fmt_time(r['time_played']):<7} "
                  f"{r['played_at'][:16]}")

        print("═" * 70)
        print(f"  Total games: {len(rows)}")

    
    def show_player_history(self):
        name = input("\n  Enter player name: ").strip()
        if not name:
            print("  Name cannot be empty!")
            return

        rows = self.repo.get_by_player(name)

        if not rows:
            print(f"\n  No history found for '{name}'.")
            return

        stats = self.repo.get_stats(name)

        print(f"\n  📋  History for: {name.title()}")
        print("═" * 65)
        print(f"  {'#':<4} {'Cat':<7} {'Mode':<8} {'Q':<5} "
              f"{'✅':<5} {'%':<7} {'Time':<7} {'Date'}")
        self._line(width=65)

        for i, r in enumerate(rows, 1):
            print(f"  {i:<4} {r['category']:<7} {r['mode']:<8} "
                  f"{r['total_questions']:<5} {r['correct_answers']:<5} "
                  f"{r['percentage']:<7.1f} "
                  f"{self._fmt_time(r['time_played']):<7} "
                  f"{r['played_at'][:16]}")

        if stats:
            self._line(width=65)
            print(f"   Games Played  : {stats['total_games']}")
            print(f"   Total Correct : {stats['total_correct']} / {stats['total_questions']}")
            print(f"   Best Score    : {stats['best_percentage']:.1f}%")
            print(f"   Average       : {stats['avg_percentage']:.1f}%")

        print("═" * 65)

    
    def show_leaderboard(self):
        rows = self.repo.get_leaderboard(10)

        if not rows:
            print("\n  No scores yet. Play a game first!")
            return

        print("\n" + "═" * 55)
        print(f"  {' LEADERBOARD':^53}")
        print("═" * 55)
        print(f"  {'Rank':<6} {'Player':<15} {'Best %':<10} "
              f"{'Best Score':<12} {'Games'}")
        self._line(width=55)

        medals = {1: '🥇', 2: '🥈', 3: '🥉'}

        for i, r in enumerate(rows, 1):
            medal = medals.get(i, f"  {i}.")
            print(f"  {medal:<6} {r['player_name']:<15} "
                  f"{r['best_pct']:<10.1f} "
                  f"{r['best_score']:<12} "
                  f"{r['games_played']}")

        print("═" * 55)


    def menu(self):
        while True:
            print("\n  ── History Menu ──────────────────")
            print("  1.  All History")
            print("  2.  My History (by name)")
            print("  3.  Leaderboard ")
            print("  b.  Back")
            print("  ──────────────────────────────────")

            ch = input("  Choice: ").strip().lower()

            if ch == '1':
                self.show_all_history()
            elif ch == '2':
                self.show_player_history()
            elif ch == '3':
                self.show_leaderboard()
            elif ch == 'b':
                break
            else:
                print("  ⚠️  Invalid choice!")

            input("\n  Press Enter to continue...")
