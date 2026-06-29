# main.py

from ui import UI
from game_engine import GameEngine
from database import DatabaseConnection
from score_repository import ScoreRepository
from history_ui import HistoryUI


def main():
    db   = DatabaseConnection()
    repo = ScoreRepository(db)
    hist = HistoryUI()

    UI.show_welcome()

    while True:
        print("\n  ── Main Menu ─────────────────────")
        print("  1.  Play Game")
        print("  2.  History & Leaderboard ")
        print("  q.  Quit")
        print("  ──────────────────────────────────")

        ch = input("  Choice: ").strip().lower()

        if ch == '1':
            user   = UI.get_user_profile()
            engine = GameEngine(user)
            result = engine.run()

            UI.show_result(result)

            if result.total_questions > 0:
                repo.save(result, user)
                print("  💾  Score saved!")

            if not UI.ask_replay():
                continue

        elif ch == '2':
            hist.menu()

        elif ch == 'q':
            print("\n  Thanks for playing! Goodbye! 👋\n")
            break

        else:
            print("  ⚠️  Invalid choice!")


if __name__ == "__main__":
    main()
