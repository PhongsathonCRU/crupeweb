import os
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'cru_secret_key_2026')

db_config = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'port': int(os.environ.get('DB_PORT', 3306)),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', ''),
    'database': os.environ.get('DB_NAME', 'cru_club_db')
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        full_name = request.form['full_name'].strip()
        phone = request.form['phone'].strip()
        birth_date = request.form['birth_date']
        email = request.form['email'].strip()
        grade_level = request.form['grade_level']
        club_id = request.form['club_id']

        try:
            cursor.execute("""
                SELECT c.max_seats, COUNT(r.id) AS current_count 
                FROM clubs c 
                LEFT JOIN registrations r ON c.id = r.club_id 
                WHERE c.id = %s GROUP BY c.id
            """, (club_id,))
            club_status = cursor.fetchone()

            if club_status and club_status['current_count'] >= club_status['max_seats']:
                flash('ขออภัย ชุมนุมที่คุณเลือกมีผู้ลงทะเบียนเต็มแล้ว', 'danger')
            else:
                sql = """
                    INSERT INTO registrations (full_name, phone, birth_date, email, grade_level, club_id)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(sql, (full_name, phone, birth_date, email, grade_level, club_id))
                conn.commit()
                flash('ลงทะเบียนกิจกรรมชุมนุมสำเร็จ!', 'success')
                return redirect(url_for('registrations'))

        except mysql.connector.IntegrityError:
            flash('อีเมลนี้ได้ทำการลงทะเบียนในระบบไปแล้ว', 'warning')
        except Error as e:
            flash(f'เกิดข้อผิดพลาด: {e}', 'danger')

    cursor.execute("""
        SELECT c.id, c.club_name, c.max_seats, COUNT(r.id) AS enrolled 
        FROM clubs c 
        LEFT JOIN registrations r ON c.id = r.club_id 
        GROUP BY c.id
    """)
    clubs = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('index.html', clubs=clubs)

@app.route('/registrations')
def registrations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    cursor.execute("""
        SELECT r.id, r.full_name, r.phone, r.birth_date, r.email, r.grade_level, 
               c.club_name, r.registered_at
        FROM registrations r
        JOIN clubs c ON r.club_id = c.id
        ORDER BY r.registered_at DESC
    """)
    students = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return render_template('registrations.html', students=students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
