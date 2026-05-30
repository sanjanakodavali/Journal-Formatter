from datetime import date, timedelta
from app import create_app
from app.models import db
from app.models.grants import Agency, Investigator, FiscalYear, Grant

app = create_app()
with app.app_context():
    db.drop_all(); db.create_all()

    nsf, nih   = Agency(name="NSF"), Agency(name="NIH")
    fy24       = FiscalYear(label="FY24")
    smith, tay = Investigator(name="Dr. Smith"), Investigator(name="Dr. Taylor")

    grants = [
        Grant(title="Grant A", budget=1_000_000, spent=750_000,
              deadline=date.today()+timedelta(days=70), agency=nsf, pi=smith, fy=fy24),
        Grant(title="Grant B", budget=500_000, spent=250_000,
              deadline=date.today()+timedelta(days=10), agency=nih, pi=tay, fy=fy24),
        Grant(title="Grant C", budget=800_000, spent=480_000,
              deadline=date.today()+timedelta(days=45), agency=nsf, pi=tay, fy=fy24),
        Grant(title="Grant D", budget=900_000, spent=720_000,
              deadline=date.today()+timedelta(days=14), agency=nih, pi=smith, fy=fy24)
    ]
    db.session.add_all([nsf, nih, fy24, smith, tay, *grants])
    db.session.commit(); print("Seeded 4 demo grants ✅")
