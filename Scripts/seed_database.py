import csv
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.database import Base, SessionLocal, engine
from app.models import DesignFactor, GltGrade

Base.metadata.create_all(bind=engine)

SEEDS_DIR = PROJECT_ROOT / "app" / "seeds"
grades_csv = SEEDS_DIR / "glulam_grades.csv"
factors_csv = SEEDS_DIR / "design_factors.csv"


def seed():
    db = SessionLocal()
    try:
        with grades_csv.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                existing = db.query(GltGrade).filter_by(code=row["code"]).first()
                if not existing:
                    db.add(
                        GltGrade(
                            code=row["code"],
                            display=row["display"],
                            type=row["type"],
                            fm_k=float(row["fb"]),
                            fv_k=float(row["fv"]),
                            E=float(row["E"]),
                            G=float(row["G"]),
                            kappa=float(row["kappa"]),
                        )
                    )

        with factors_csv.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                existing = db.query(DesignFactor).filter_by(code=row["code"]).first()
                if not existing:
                    db.add(
                        DesignFactor(
                            code=row["code"],
                            gammaM=float(row["gammaM"]),
                            ksys=float(row["ksys"]),
                            kh=float(row["kh"]),
                            kv=float(row["kv"]),
                            kcr=float(row["kcr"]),
                            kmod=float(row["kmod"]),
                        )
                    )

        db.commit()
        print("Database seeded successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()