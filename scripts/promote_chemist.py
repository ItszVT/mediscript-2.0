"""Manually promote a verified existing account to the chemist role.

Run only by an administrator with direct access to the production database:
    python scripts/promote_chemist.py verified@example.com
"""
from __future__ import annotations

import argparse

from app.core.database import SessionLocal
from app.models.user import User


def main() -> None:
    parser = argparse.ArgumentParser(description="Promote an existing user to chemist")
    parser.add_argument("email", type=str)
    args = parser.parse_args()

    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == args.email.strip().lower()).first()
        if not user:
            raise SystemExit("No account exists for that email.")
        user.role = "chemist"
        db.commit()
        print(f"Promoted {user.email} to chemist.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
