from flask import Flask, render_template, request
from datetime import datetime, date, timedelta
import calendar

app = Flask(__name__)

def calculate_countdown(start_date, exam_date):
    if exam_date < start_date:
        return 0, 0, []
    total_days = (exam_date - start_date).days
    total_hours = total_days * 24

    breakdown = []
    current = start_date
    while current <= exam_date:
        last_day= calendar.monthrange(current.year, current.month)[1]
        month_end=date(current.year, current.month, last_day)

        segment_end=min(month_end, exam_date)
        days=(segment_end - current).days + 1
        breakdown.append({
            "month": current.strftime("%B"),
            "days": days,
            "hours": days * 24
        })

        #move to next month
        if current.month == 12:
            current = date(current.year + 1, 1, 1)
        else:
            current = date(current.year, current.month + 1, 1)
    return total_days, total_hours, breakdown


@app.route("/", methods=["GET", "POST"])
def index():
    today = date.today()
    results = None
    error = None

    if request.method == "POST":
        start_date_str = request.form["start_date"]
        exam_date_str = request.form["exam_date"]

        start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
        exam_date = datetime.strptime(exam_date_str, "%Y-%m-%d").date()

        if exam_date < start_date:
            error = "Exam date should be after start date"
        else:
            total_days, total_hours, breakdown = calculate_countdown(start_date, exam_date)
            results = {
                "start_date": start_date,
                "exam_date": exam_date,
                "total_days": total_days,
                "total_hours": total_hours,
                "breakdown": breakdown
            }

    return render_template("index.html", today=today.isoformat(), results=results, error=error)


if __name__ == "__main__":
    app.run(debug=True)
