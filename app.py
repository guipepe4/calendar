from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from datetime import datetime, date
import calendar

app = Flask(__name__)

MONTH_NAMES_PT = {
    1: 'Janeiro', 2: 'Fevereiro', 3: 'Março', 4: 'Abril',
    5: 'Maio', 6: 'Junho', 7: 'Julho', 8: 'Agosto',
    9: 'Setembro', 10: 'Outubro', 11: 'Novembro', 12: 'Dezembro'
}

EXPENSE_CATEGORIES = [
    {"value": "Alimentação", "label": "Alimentação"},
    {"value": "Transporte", "label": "Transporte"},
    {"value": "Lazer", "label": "Lazer"},
    {"value": "Saúde", "label": "Saúde"},
    {"value": "Educação", "label": "Educação"},
    {"value": "Outros", "label": "Outros"}
]

def init_db():
    conn = sqlite3.connect('calendar.db')
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            content TEXT,
            time TEXT,
            is_favorite BOOLEAN DEFAULT 0
        )
    """)

    c.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            description TEXT,
            amount REAL,
            category TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

def get_month_details(year=None, month=None):
    if year is None or month is None:
        today = datetime.today()
        year = today.year
        month = today.month

    first_day = date(year, month, 1)
    days_in_month = calendar.monthrange(year, month)[1]
    first_day_weekday = (first_day.weekday() + 1) % 7
    month_name = MONTH_NAMES_PT[month]

    prev_month = month - 1 if month > 1 else 12
    prev_year = year if month > 1 else year - 1
    next_month = month + 1 if month < 12 else 1
    next_year = year if month < 12 else year + 1

    conn = sqlite3.connect('calendar.db')
    c = conn.cursor()

    c.execute("""
        SELECT DISTINCT substr(date, 9, 2)
        FROM notes
        WHERE substr(date, 1, 7) = ?
    """, (f"{year}-{month:02d}",))
    days_with_notes = [int(day[0]) for day in c.fetchall()]

    c.execute("""
        SELECT content, time, date
        FROM notes
        WHERE is_favorite = 1
        AND substr(date, 1, 7) = ?
        ORDER BY date DESC, time DESC
    """, (f"{year}-{month:02d}",))
    favorite_notes = [{
        'content': note[0],
        'time': note[1],
        'date': note[2],
    } for note in c.fetchall()]

    c.execute("""
        SELECT DISTINCT substr(date, 9, 2)
        FROM expenses
        WHERE substr(date, 1, 7) = ?
    """, (f"{year}-{month:02d}",))
    days_with_expenses = [int(day[0]) for day in c.fetchall()]

    c.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM expenses
        WHERE substr(date, 1, 7) = ?
    """, (f"{year-1}-{month:02d}",))
    prev_year_total = float(c.fetchone()[0])

    c.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM expenses
        WHERE substr(date, 1, 4) = ?
    """, (f"{year}",))
    current_year_total = float(c.fetchone()[0])

    c.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM expenses
        WHERE substr(date, 1, 4) = ?
    """, (f"{year-1}",))
    prev_full_year_total = float(c.fetchone()[0])

    conn.close()

    return {
        'year': year,
        'month': month,
        'month_name': month_name,
        'days_in_month': days_in_month,
        'first_day_of_week': first_day_weekday,
        'days_with_notes': days_with_notes,
        'days_with_expenses': days_with_expenses,
        'favorite_notes': favorite_notes,
        'previous_month': prev_month,
        'previous_year': prev_year,
        'next_month': next_month,
        'next_year': next_year,
        'prev_year_total':prev_year_total,
        'current_year_total': current_year_total,
        'prev_full_year_total': prev_full_year_total
    }

@app.route('/')
@app.route('/calendar')
def index():
    today = datetime.today()
    year = int(request.args.get('year', today.year))
    month = int(request.args.get('month', today.month))
    current_day = today.day if year == today.year and month == today.month else None

    month_details = get_month_details(year, month)
    current_year_totals = []
    prev_years_totals = []

    conn = sqlite3.connect('calendar.db')
    c = conn.cursor()

    # Favorite
    c.execute("""
        SELECT
            CAST(substr(date, 9, 2) AS INTEGER) as day,
            content,
            time
        FROM notes
        WHERE substr(date, 1, 7) = ?
            AND is_favorite = 1
        ORDER BY time
    """, (f"{year}-{month:02d}",))

    favorite_notes_by_day = {}
    for row in c.fetchall():
        day = row[0]
        if day not in favorite_notes_by_day:
            favorite_notes_by_day[day] = []
        favorite_notes_by_day[day].append({
            'content': row[1],
            'time': row[2]
        })

    # Monthly expenses
    c.execute("""
        SELECT COALESCE(SUM(amount), 0) as total
        FROM expenses
        WHERE substr(date, 1, 7) = ?
    """, (f"{year}-{month:02d}",))
    monthly_total = float(c.fetchone()[0])

    c.execute("""
        SELECT category, COALESCE(SUM(amount), 0) as total
        FROM expenses
        WHERE substr(date, 1, 7) = ?
        GROUP BY category
        ORDER BY total DESC
    """, (f"{year}-{month:02d}",))
    expenses_by_category = c.fetchall()

    # Yearly total
    for m in range(1,13):
        # Current year total
        c.execute("""
            SELECT COALESCE(SUM(amount), 0) as total
            FROM expenses
            WHERE substr(date, 1, 7) = ?
        """, (f"{year}-{m:02d}",))
        current_year_totals.append(float(c.fetchone()[0]))

        # Previous year total
        c.execute("""
            SELECT COALESCE(SUM(amount), 0) as total
            FROM expenses
            WHERE substr(date, 1, 7) = ?
        """, (f"{year-1}-{m:02d}",))
        prev_years_totals.append(float(c.fetchone()[0]))


    conn.close()

    return render_template('index.html',
                         favorite_notes_by_day=favorite_notes_by_day,
                         current_day=current_day,
                         monthly_total=monthly_total,
                         expenses_by_category=expenses_by_category,
                         current_year_totals=current_year_totals,
                         prev_years_totals=prev_years_totals,
                         **month_details)

@app.route('/day/<int:year>/<int:month>/<int:day>')
def day_detail(year, month, day):
    date_str = f"{year}-{month:02d}-{day:02d}"
    active_tab = request.args.get('tab', 'notes')

    conn = sqlite3.connect('calendar.db')
    c = conn.cursor()

    # Notes
    c.execute("""
        SELECT id, content, time, date
        FROM notes
        WHERE date = ?
    """, (date_str,))
    notes = [{
        'id': note[0],
        'content': note[1],
        'time': note[2],
        'date': note[3],
    } for note in c.fetchall()]

    # Expenses
    c.execute("""
        SELECT id, description, amount, category
        FROM expenses
        WHERE date = ?
    """, (date_str,))
    expenses = [{
        'id': expense[0],
        'description': expense[1],
        'amount': expense[2],
        'category': expense[3],
    } for expense in c.fetchall()]

    total_expenses = sum(expense['amount'] for expense in expenses)

    conn.close()

    return render_template('day_detail.html',
                         year=year,
                         month=month,
                         day=day,
                         notes=notes,
                         expenses=expenses,
                         total_expenses=total_expenses,
                         active_tab=active_tab,
                         MONTH_NAMES_PT=MONTH_NAMES_PT,
                         EXPENSE_CATEGORIES=EXPENSE_CATEGORIES)

@app.route('/add_note/<int:year>/<int:month>/<int:day>', methods=['POST'])
def add_note(year, month, day):
    try:
        date_str = f"{year}-{month:02d}-{day:02d}"
        content = request.form.get('content')
        hour = request.form.get('hour')
        minute = request.form.get('minute')

        if not content or not hour or not minute:
            return redirect(url_for('day_detail', year=year, month=month, day=day, tab='notes'))

        time_str = f"{hour}:{minute}"
        is_favorite = 1 if request.form.get('is_favorite') else 0

        conn = sqlite3.connect('calendar.db')
        c = conn.cursor()
        c.execute("""
            INSERT INTO notes (date, content, time, is_favorite)
            VALUES (?, ?, ?, ?)
        """, (date_str, content, time_str, is_favorite))
        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Não adicionou por: {str(e)}")

    return redirect(url_for('day_detail', year=year, month=month, day=day, tab='notes'))

@app.route('/add_expense/<int:year>/<int:month>/<int:day>', methods=['POST'])
def add_expense(year, month, day):
    try:
        date_str = f"{year}-{month:02d}-{day:02d}"
        description = request.form.get('description')
        amount = float(request.form.get('amount', '0'))
        category = request.form.get('category')

        if not description or not amount or not category:
            return redirect(url_for('day_detail', year=year, month=month, day=day, tab='expenses'))

        conn = sqlite3.connect('calendar.db')
        c = conn.cursor()
        c.execute("""
            INSERT INTO expenses (date, description, amount, category)
            VALUES (?, ?, ?, ?)
        """, (date_str, description, amount, category))
        conn.commit()
        conn.close()

    except Exception as e:
        print(f"Não adicionou por: {str(e)}")

    return redirect(url_for('day_detail', year=year, month=month, day=day, tab='expenses'))

@app.route('/delete_note/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    try:
        conn = sqlite3.connect('calendar.db')
        c = conn.cursor()

        c.execute('SELECT date FROM notes WHERE id = ?', (note_id,))
        note = c.fetchone()

        if not note:
            return redirect(url_for('index'))

        date_str = note[0]
        year, month, day = map(int, date_str.split('-'))

        c.execute('DELETE FROM notes WHERE id = ?', (note_id,))
        conn.commit()
        conn.close()

        return redirect(url_for('day_detail', year=year, month=month, day=day, tab='notes'))

    except Exception as e:
        print(f"Não deletou por: {str(e)}")
        return redirect(url_for('index'))

@app.route('/delete_expense/<int:expense_id>', methods=['POST'])
def delete_expense(expense_id):
    try:
        conn = sqlite3.connect('calendar.db')
        c = conn.cursor()

        c.execute('SELECT date FROM expenses WHERE id = ?', (expense_id,))
        expense = c.fetchone()

        if not expense:
            return redirect(url_for('index'))

        date_str = expense[0]
        year, month, day = map(int, date_str.split('-'))

        c.execute('DELETE FROM expenses WHERE id = ?', (expense_id,))
        conn.commit()
        conn.close()

        return redirect(url_for('day_detail', year=year, month=month, day=day, tab='expenses'))

    except Exception as e:
        print(f"Não deletou por: {str(e)}")
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
