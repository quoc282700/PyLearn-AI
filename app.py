
from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, jsonify
)
import sqlite3
import os
import ast
import subprocess
import sys
from datetime import date, datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or os.urandom(32)
DATABASE = os.path.join(app.root_path, "database.db")

LESSONS = {
    1: {
        "title": "Giới thiệu Python",
        "icon": "💻",
        "level": "Cơ bản",
        "duration": "35 phút",
        "short": "Làm quen với Python, cú pháp và chương trình đầu tiên.",
        "intro": "Hiểu Python là gì, vì sao phổ biến và viết chương trình đầu tiên.",
        "sections": [
            {
                "title": "1. Python là gì?",
                "paragraphs": [
                    "Python là ngôn ngữ lập trình có cú pháp rõ ràng, dễ đọc và phù hợp với người mới.",
                    "Python được sử dụng trong phát triển web, tự động hóa, dữ liệu và trí tuệ nhân tạo."
                ]
            },
            {
                "title": "2. Chương trình đầu tiên",
                "paragraphs": [
                    "Hàm print() dùng để hiển thị dữ liệu ra màn hình."
                ],
                "code": 'print("Hello, PyLearn AI!")',
                "output": "Hello, PyLearn AI!"
            },
            {
                "title": "3. Biến đầu tiên",
                "paragraphs": [
                    "Biến giúp lưu giá trị để có thể sử dụng lại trong chương trình."
                ],
                "code": 'name = "Nhân"\nprint("Xin chào", name)',
                "output": "Xin chào Nhân"
            }
        ],
        "practice": 'name = "Nhân"\nprint("Tôi đang học", name)',
        "tip": "Đổi giá trị name thành tên của bạn rồi chạy lại."
    },

    2: {
        "title": "Biến & kiểu dữ liệu",
        "icon": "🔢",
        "level": "Cơ bản",
        "duration": "45 phút",
        "short": "String, Integer, Float, Boolean và cách sử dụng biến.",
        "intro": "Học cách lưu dữ liệu bằng biến và phân biệt các kiểu dữ liệu cơ bản trong Python.",
        "sections": [
            {
                "title": "1. Biến",
                "paragraphs": [
                    "Biến là tên đại diện cho một giá trị.",
                    "Trong Python, dấu = được sử dụng để gán giá trị cho biến."
                ],
                "code": 'name = "Nhân"\nage = 19\nprint(name)\nprint(age)',
                "output": "Nhân\n19"
            },
            {
                "title": "2. Kiểu dữ liệu cơ bản",
                "paragraphs": [
                    "str dùng cho văn bản, int dùng cho số nguyên, float dùng cho số thực và bool dùng cho True hoặc False."
                ],
                "code": 'name = "Python"\nage = 19\nscore = 8.5\nis_student = True\nprint(name, age, score, is_student)',
                "output": "Python 19 8.5 True"
            },
            {
                "title": "3. Đặt tên biến",
                "paragraphs": [
                    "Tên biến nên có ý nghĩa, không bắt đầu bằng số và không chứa khoảng trắng."
                ]
            }
        ],
        "practice": 'name = "Nhân"\nage = 19\nscore = 8.5\nprint("Tên:", name)\nprint("Tuổi:", age)\nprint("Điểm:", score)',
        "tip": "Thay name, age và score bằng thông tin của bạn."
    },

    3: {
        "title": "Điều kiện If - Else",
        "icon": "🔀",
        "level": "Quan trọng",
        "duration": "50 phút",
        "short": "Cho chương trình đưa ra quyết định dựa trên điều kiện.",
        "intro": "Sử dụng if, elif và else để chương trình lựa chọn hành động dựa trên điều kiện.",
        "sections": [
            {
                "title": "1. Câu lệnh if",
                "paragraphs": [
                    "Khối if chạy khi điều kiện là True.",
                    "Python sử dụng thụt lề để xác định các câu lệnh thuộc cùng một khối."
                ],
                "code": 'age = 19\nif age >= 18:\n    print("Đủ 18 tuổi")',
                "output": "Đủ 18 tuổi"
            },
            {
                "title": "2. If - Else",
                "paragraphs": [
                    "else được thực hiện khi điều kiện trong if không đúng."
                ],
                "code": 'score = 7\nif score >= 5:\n    print("Đạt")\nelse:\n    print("Chưa đạt")',
                "output": "Đạt"
            },
            {
                "title": "3. Elif",
                "paragraphs": [
                    "elif cho phép kiểm tra thêm nhiều điều kiện."
                ],
                "code": 'score = 8\nif score >= 8:\n    print("Giỏi")\nelif score >= 6.5:\n    print("Khá")\nelse:\n    print("Cần cố gắng")',
                "output": "Giỏi"
            }
        ],
        "practice": 'score = 7.5\nif score >= 8:\n    print("Giỏi")\nelif score >= 6.5:\n    print("Khá")\nelse:\n    print("Cần cố gắng")',
        "tip": "Thử thay score bằng 4, 7 hoặc 9 để xem chương trình đi vào nhánh nào."
    },

    4: {
        "title": "Vòng lặp For & While",
        "icon": "🔁",
        "level": "Quan trọng",
        "duration": "60 phút",
        "short": "Lặp lại công việc với for, while và range().",
        "intro": "Vòng lặp giúp thực hiện một đoạn code nhiều lần mà không cần viết lại.",
        "sections": [
            {
                "title": "1. Vòng lặp for",
                "paragraphs": [
                    "for thường được dùng khi biết trước số lần lặp hoặc muốn duyệt qua nhiều giá trị."
                ],
                "code": 'for i in range(5):\n    print(i)',
                "output": "0\n1\n2\n3\n4"
            },
            {
                "title": "2. Vòng lặp while",
                "paragraphs": [
                    "while tiếp tục chạy khi điều kiện còn True.",
                    "Cần làm thay đổi điều kiện để tránh vòng lặp vô hạn."
                ],
                "code": 'count = 1\nwhile count <= 3:\n    print("Lần", count)\n    count += 1',
                "output": "Lần 1\nLần 2\nLần 3"
            },
            {
                "title": "3. Hàm range()",
                "paragraphs": [
                    "range(1, 6) tạo các số từ 1 đến 5. Giá trị cuối cùng không được lấy."
                ],
                "code": 'for n in range(1, 6):\n    print(n)',
                "output": "1\n2\n3\n4\n5"
            }
        ],
        "practice": 'total = 0\nfor i in range(1, 6):\n    total += i\nprint("Tổng =", total)',
        "tip": "Đổi thành range(1, 11) để tính tổng các số từ 1 đến 10."
    },

    5: {
        "title": "List & Dictionary",
        "icon": "📦",
        "level": "Mở rộng",
        "duration": "70 phút",
        "short": "Lưu trữ và xử lý nhiều dữ liệu trong chương trình.",
        "intro": "List và Dictionary là hai cấu trúc dữ liệu quan trọng giúp lưu và xử lý nhiều giá trị.",
        "sections": [
            {
                "title": "1. List",
                "paragraphs": [
                    "List lưu nhiều phần tử theo thứ tự và chỉ số bắt đầu từ 0."
                ],
                "code": 'subjects = ["Python", "AI", "Web"]\nprint(subjects[0])\nprint(len(subjects))',
                "output": "Python\n3"
            },
            {
                "title": "2. Duyệt List",
                "paragraphs": [
                    "Có thể sử dụng vòng lặp for để duyệt từng phần tử trong List."
                ],
                "code": 'subjects = ["Python", "AI", "Web"]\nfor subject in subjects:\n    print(subject)',
                "output": "Python\nAI\nWeb"
            },
            {
                "title": "3. Dictionary",
                "paragraphs": [
                    "Dictionary lưu dữ liệu theo cặp key và value."
                ],
                "code": 'student = {"name": "Nhân", "age": 19}\nprint(student["name"])\nprint(student["age"])',
                "output": "Nhân\n19"
            }
        ],
        "practice": 'scores = [8, 7, 9, 6]\nprint("Số môn:", len(scores))\nprint("Tổng điểm:", sum(scores))\nprint("Cao nhất:", max(scores))',
        "tip": "Sửa các điểm trong List rồi chạy lại để xem kết quả thay đổi."
    },

    6: {
        "title": "Hàm Function",
        "icon": "⚙️",
        "level": "Mở rộng",
        "duration": "55 phút",
        "short": "Tổ chức chương trình và tái sử dụng code với Function.",
        "intro": "Function giúp gom một nhóm câu lệnh thành một khối có tên để sử dụng nhiều lần.",
        "sections": [
            {
                "title": "1. Tạo hàm",
                "paragraphs": [
                    "Sử dụng từ khóa def, tên hàm, cặp ngoặc () và dấu : để khai báo một hàm."
                ],
                "code": 'def hello():\n    print("Xin chào Python")\n\nhello()',
                "output": "Xin chào Python"
            },
            {
                "title": "2. Tham số",
                "paragraphs": [
                    "Tham số giúp truyền dữ liệu vào bên trong hàm."
                ],
                "code": 'def greet(name):\n    print("Xin chào", name)\n\ngreet("Nhân")',
                "output": "Xin chào Nhân"
            },
            {
                "title": "3. Return",
                "paragraphs": [
                    "return được sử dụng để trả một giá trị từ hàm."
                ],
                "code": 'def add(a, b):\n    return a + b\n\nresult = add(3, 5)\nprint(result)',
                "output": "8"
            }
        ],
        "practice": 'def average(a, b, c):\n    return (a + b + c) / 3\n\nresult = average(8, 7, 9)\nprint("Điểm trung bình:", result)',
        "tip": "Thử đổi ba điểm truyền vào hàm average() rồi xem kết quả."
    }
}

QUIZZES = {
    1: [
        ("Hàm nào dùng để hiển thị dữ liệu ra màn hình?",
         [("A", "input()"), ("B", "print()"), ("C", "show()"), ("D", "display()")],
         "B", "print() được sử dụng để xuất dữ liệu ra màn hình."),
        ("File Python thường có phần mở rộng nào?",
         [("A", ".html"), ("B", ".java"), ("C", ".py"), ("D", ".css")],
         "C", "Mã nguồn Python thường được lưu trong file .py."),
        ('Dòng nào gán chuỗi "Python" cho biến name?',
         [("A", 'name = "Python"'), ("B", 'string name = "Python"'), ("C", 'let name = "Python"'), ("D", 'name == "Python"')],
         "A", "Dấu = được sử dụng để gán giá trị cho biến."),
        ("print(2 + 3) cho kết quả gì?",
         [("A", "23"), ("B", "5"), ("C", "2 + 3"), ("D", "Error")],
         "B", "2 + 3 là phép cộng số nguyên nên kết quả bằng 5."),
        ("Một ưu điểm của Python với người mới là gì?",
         [("A", "Cú pháp khó đọc"), ("B", "Chỉ dùng cho AI"), ("C", "Cú pháp rõ ràng"), ("D", "Không có biến")],
         "C", "Python có cú pháp rõ ràng và dễ tiếp cận.")
    ],

    2: [
        ("Kiểu dữ liệu nào lưu số nguyên?",
         [("A", "str"), ("B", "int"), ("C", "float"), ("D", "bool")],
         "B", "int là kiểu dữ liệu số nguyên."),
        ("Giá trị 8.5 thường thuộc kiểu nào?",
         [("A", "float"), ("B", "int"), ("C", "str"), ("D", "bool")],
         "A", "Số có phần thập phân là float."),
        ('name = "Nhân" có ý nghĩa gì?',
         [("A", "So sánh name"), ("B", "Gán chuỗi cho biến name"), ("C", "Xóa name"), ("D", "In name")],
         "B", "Dấu = được dùng để gán giá trị."),
        ("Giá trị nào thuộc kiểu bool?",
         [("A", "19"), ("B", '"True"'), ("C", "True"), ("D", "8.5")],
         "C", "True và False là hai giá trị Boolean."),
        ("Tên biến nào hợp lệ?",
         [("A", "2score"), ("B", "my score"), ("C", "my_score"), ("D", "class")],
         "C", "my_score không bắt đầu bằng số và không chứa khoảng trắng.")
    ],

    3: [
        ("Khối if chạy khi nào?",
         [("A", "Điều kiện True"), ("B", "Điều kiện False"), ("C", "Luôn luôn"), ("D", "Không bao giờ")],
         "A", "if chạy khi điều kiện có giá trị True."),
        ("else được sử dụng khi nào?",
         [("A", "Để lặp code"), ("B", "Khi điều kiện if sai"), ("C", "Để tạo hàm"), ("D", "Để tạo biến")],
         "B", "else xử lý trường hợp điều kiện if không đúng."),
        ("Python dùng gì để xác định khối lệnh?",
         [("A", "{}"), ("B", "Thụt lề"), ("C", "[]"), ("D", "()")],
         "B", "Python sử dụng indentation hay thụt lề."),
        ("elif được sử dụng để làm gì?",
         [("A", "Kiểm tra thêm điều kiện"), ("B", "Kết thúc chương trình"), ("C", "In dữ liệu"), ("D", "Tạo List")],
         "A", "elif cho phép kiểm tra thêm các điều kiện."),
        ("Với score = 7, điều kiện score >= 5 có giá trị gì?",
         [("A", "True"), ("B", "False"), ("C", "None"), ("D", "Error")],
         "A", "7 lớn hơn hoặc bằng 5 nên điều kiện là True.")
    ],

    4: [
        ("Khi biết trước số lần lặp thường dùng vòng lặp nào?",
         [("A", "for"), ("B", "if"), ("C", "def"), ("D", "else")],
         "A", "for thường phù hợp khi biết trước số lần lặp."),
        ("range(5) tạo các giá trị nào?",
         [("A", "1 đến 5"), ("B", "0 đến 4"), ("C", "0 đến 5"), ("D", "1 đến 4")],
         "B", "range(5) tạo 0, 1, 2, 3, 4."),
        ("while tiếp tục chạy khi nào?",
         [("A", "Điều kiện còn True"), ("B", "Điều kiện False"), ("C", "Chỉ chạy một lần"), ("D", "Không có điều kiện")],
         "A", "while tiếp tục lặp khi điều kiện còn True."),
        ("Nếu điều kiện while luôn True có thể gây ra điều gì?",
         [("A", "SyntaxError"), ("B", "Vòng lặp vô hạn"), ("C", "Mất biến"), ("D", "Đổi kiểu dữ liệu")],
         "B", "Điều kiện luôn True có thể tạo vòng lặp vô hạn."),
        ("range(1, 6) dừng trước giá trị nào?",
         [("A", "1"), ("B", "5"), ("C", "6"), ("D", "7")],
         "C", "Giá trị stop của range không được lấy.")
    ],

    5: [
        ("Cú pháp nào tạo một List đúng?",
         [("A", "[1, 2, 3]"), ("B", "{1:2}"), ("C", "<1,2,3>"), ("D", "1|2|3")],
         "A", "List được tạo bằng dấu ngoặc vuông []."),
        ("Chỉ số đầu tiên của List là bao nhiêu?",
         [("A", "1"), ("B", "0"), ("C", "-1"), ("D", "2")],
         "B", "Chỉ số List bắt đầu từ 0."),
        ("Hàm nào trả về số lượng phần tử?",
         [("A", "size()"), ("B", "length()"), ("C", "len()"), ("D", "countall()")],
         "C", "len() trả về số lượng phần tử."),
        ("Dictionary lưu dữ liệu theo dạng nào?",
         [("A", "Key - Value"), ("B", "Chỉ số duy nhất"), ("C", "Chỉ chuỗi"), ("D", "Chỉ số thực")],
         "A", "Dictionary lưu dữ liệu dưới dạng key và value."),
        ('Với student = {"name": "Nhân"}, cách lấy tên là gì?',
         [("A", 'student["name"]'), ("B", "student(name)"), ("C", "student->name"), ("D", "student:name")],
         "A", "Có thể truy cập value bằng key trong dấu ngoặc vuông.")
    ],

    6: [
        ("Từ khóa nào dùng để khai báo hàm?",
         [("A", "func"), ("B", "function"), ("C", "def"), ("D", "define")],
         "C", "Python sử dụng từ khóa def."),
        ("Tham số của hàm nằm ở đâu?",
         [("A", "Trong ()"), ("B", "Trong []"), ("C", "Trong {}"), ("D", "Sau return")],
         "A", "Tham số được đặt trong cặp ngoặc tròn."),
        ("return được dùng để làm gì?",
         [("A", "Lặp hàm"), ("B", "Trả kết quả"), ("C", "In kết quả"), ("D", "Xóa hàm")],
         "B", "return trả một giá trị từ hàm."),
        ("Cách gọi hàm hello đúng là gì?",
         [("A", "hello"), ("B", "hello[]"), ("C", "hello()"), ("D", "call hello")],
         "C", "Gọi hàm bằng tên hàm kèm cặp ngoặc ()."),
        ("Lợi ích quan trọng của Function là gì?",
         [("A", "Tái sử dụng code"), ("B", "Làm code dài hơn"), ("C", "Không cần biến"), ("D", "Chỉ dùng cho AI")],
         "A", "Function giúp tổ chức và tái sử dụng code.")
    ]
}

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fullname TEXT NOT NULL,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.execute('''
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            lesson_id INTEGER NOT NULL,
            completed INTEGER DEFAULT 0,
            completed_at TIMESTAMP,
            UNIQUE(user_id, lesson_id)
        )
    ''')

    conn.execute('''
        CREATE TABLE IF NOT EXISTS quiz_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            quiz_id INTEGER NOT NULL,
            score INTEGER NOT NULL,
            total INTEGER NOT NULL,
            accuracy INTEGER NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, quiz_id)
        )
    ''')

    conn.commit()
    conn.close()

def logged():
    return "user_id" in session

def completed_ids(user_id):
    conn = get_db()

    rows = conn.execute('''
        SELECT lesson_id
        FROM progress
        WHERE user_id = ?
        AND completed = 1
    ''', (user_id,)).fetchall()

    conn.close()

    return {
        row["lesson_id"]
        for row in rows
    }

def quiz_map(user_id):
    conn = get_db()

    rows = conn.execute('''
        SELECT *
        FROM quiz_results
        WHERE user_id = ?
        ORDER BY quiz_id
    ''', (user_id,)).fetchall()

    conn.close()

    return {
        row["quiz_id"]: dict(row)
        for row in rows
    }

def unlocked(user_id, lesson_id):
    if lesson_id == 1:
        return True

    previous = lesson_id - 1

    return (
        previous in completed_ids(user_id)
        and previous in quiz_map(user_id)
    )

def activity_streak(user_id):
    conn = get_db()

    rows = conn.execute('''
        SELECT d
        FROM (
            SELECT DATE(completed_at) AS d
            FROM progress
            WHERE user_id = ?
            AND completed = 1

            UNION

            SELECT DATE(submitted_at) AS d
            FROM quiz_results
            WHERE user_id = ?
        )
        WHERE d IS NOT NULL
        ORDER BY d DESC
    ''', (user_id, user_id)).fetchall()

    conn.close()

    days = [
        datetime.strptime(
            row["d"],
            "%Y-%m-%d"
        ).date()
        for row in rows
    ]

    if not days:
        return 0

    today = date.today()

    if days[0] not in {
        today,
        today - timedelta(days=1)
    }:
        return 0

    count = 1
    expected = days[0] - timedelta(days=1)

    for activity_day in days[1:]:
        if activity_day == expected:
            count += 1
            expected -= timedelta(days=1)

        elif activity_day < expected:
            break

    return count

@app.route("/")
def home():
    return render_template("home.html")

@app.route(
    "/register",
    methods=["GET", "POST"]
)
def register():
    if logged():
        return redirect(
            url_for("dashboard")
        )

    if request.method == "POST":
        fullname = request.form.get(
            "fullname",
            ""
        ).strip()

        username = request.form.get(
            "username",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        confirm_password = request.form.get(
            "confirm_password",
            ""
        )

        if not all([
            fullname,
            username,
            email,
            password
        ]):
            flash(
                "Vui lòng nhập đầy đủ thông tin.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if len(password) < 6:
            flash(
                "Mật khẩu phải có ít nhất 6 ký tự.",
                "error"
            )

            return render_template(
                "register.html"
            )

        if password != confirm_password:
            flash(
                "Mật khẩu nhập lại không khớp.",
                "error"
            )

            return render_template(
                "register.html"
            )

        try:
            conn = get_db()

            conn.execute('''
                INSERT INTO users
                (
                    fullname,
                    username,
                    email,
                    password
                )
                VALUES (?, ?, ?, ?)
            ''', (
                fullname,
                username,
                email,
                generate_password_hash(
                    password
                )
            ))

            conn.commit()
            conn.close()

            flash(
                "🎉 Đăng ký thành công! Hãy đăng nhập.",
                "success"
            )

            return redirect(
                url_for("login")
            )

        except sqlite3.IntegrityError:
            flash(
                "Username hoặc email đã được sử dụng.",
                "error"
            )

    return render_template(
        "register.html"
    )

@app.route(
    "/login",
    methods=["GET", "POST"]
)
def login():
    if logged():
        return redirect(
            url_for("dashboard")
        )

    if request.method == "POST":
        account = request.form.get(
            "account",
            ""
        ).strip()

        password = request.form.get(
            "password",
            ""
        )

        conn = get_db()

        user = conn.execute('''
            SELECT *
            FROM users
            WHERE username = ?
            OR email = ?
        ''', (
            account,
            account.lower()
        )).fetchone()

        conn.close()

        if (
            user
            and
            check_password_hash(
                user["password"],
                password
            )
        ):
            session["user_id"] = user["id"]
            session["fullname"] = user["fullname"]
            session["username"] = user["username"]

            return redirect(
                url_for("dashboard")
            )

        flash(
            "Tài khoản hoặc mật khẩu không chính xác.",
            "error"
        )

    return render_template(
        "login.html"
    )

@app.route("/dashboard")
def dashboard():
    if not logged():
        return redirect(
            url_for("login")
        )

    user_id = session["user_id"]

    done = completed_ids(
        user_id
    )

    quizzes = quiz_map(
        user_id
    )

    correct = sum(
        item["score"]
        for item in quizzes.values()
    )

    total = sum(
        item["total"]
        for item in quizzes.values()
    )

    accuracy = (
        int(correct / total * 100)
        if total
        else 0
    )

    xp = (
        len(done) * 100
        +
        correct * 20
    )

    progress_percent = int(
        len(done)
        /
        len(LESSONS)
        *
        100
    )

    next_id = 6

    for lesson_id in LESSONS:
        if (
            lesson_id not in done
            or
            lesson_id not in quizzes
        ):
            next_id = lesson_id
            break

    if not quizzes:
        recommendation = (
            "Hãy hoàn thành Bài 01 và Quiz đầu tiên "
            "để PyLearn AI bắt đầu phân tích kết quả học tập."
        )

    else:
        weak_id = min(
            quizzes,
            key=lambda lesson_id:
                quizzes[lesson_id]["accuracy"]
        )

        weak_accuracy = (
            quizzes[weak_id]["accuracy"]
        )

        if weak_accuracy < 80:
            recommendation = (
                f"Bạn nên ôn lại "
                f"{LESSONS[weak_id]['title']} "
                f"vì độ chính xác hiện tại là "
                f"{weak_accuracy}%."
            )

        elif (
            len(done) == 6
            and
            len(quizzes) == 6
        ):
            recommendation = (
                "Bạn đã hoàn thành toàn bộ khóa Python cơ bản. "
                "Hãy luyện lại các Quiz để tăng độ chính xác."
            )

        else:
            recommendation = (
                f"Kết quả khá tốt. "
                f"Hãy tiếp tục "
                f"{LESSONS[next_id]['title']}."
            )

    cards = []

    for lesson_id, lesson in LESSONS.items():
        cards.append({
            "id": lesson_id,
            "title": lesson["title"],
            "icon": lesson["icon"],
            "short": lesson["short"],
            "completed": lesson_id in done,
            "quiz_done": lesson_id in quizzes,
            "quiz_score": (
                quizzes[lesson_id]["score"]
                if lesson_id in quizzes
                else None
            ),
            "unlocked": unlocked(
                user_id,
                lesson_id
            )
        })

    return render_template(
        "dashboard.html",
        fullname=session.get("fullname"),
        username=session.get("username"),
        completed_count=len(done),
        total_lessons=len(LESSONS),
        progress_percent=progress_percent,
        accuracy=accuracy,
        xp=xp,
        streak=activity_streak(user_id),
        recommendation=recommendation,
        next_lesson_id=next_id,
        next_lesson=LESSONS[next_id],
        lesson_cards=cards
    )

def render_lesson(lesson_id):
    if not logged():
        return redirect(
            url_for("login")
        )

    if lesson_id not in LESSONS:
        return (
            "Không tìm thấy bài học.",
            404
        )

    if not unlocked(
        session["user_id"],
        lesson_id
    ):
        flash(
            "🔒 Hãy hoàn thành bài và Quiz trước đó để mở bài này.",
            "error"
        )

        return redirect(
            url_for("dashboard")
        )

    return render_template(
        "lesson.html",
        lesson_id=lesson_id,
        lesson=LESSONS[lesson_id],
        lessons=LESSONS,
        completed_ids=completed_ids(
            session["user_id"]
        ),
        quiz_results=quiz_map(
            session["user_id"]
        )
    )

@app.route(
    "/lesson/1",
    endpoint="lesson_one"
)
def lesson_one_route():
    return render_lesson(
        1
    )

@app.route(
    "/lesson/<int:lesson_id>"
)
def lesson_page(lesson_id):
    return render_lesson(
        lesson_id
    )

def mark_lesson_complete(lesson_id):
    if not logged():
        return redirect(
            url_for("login")
        )

    if lesson_id not in LESSONS:
        return redirect(
            url_for("dashboard")
        )

    if not unlocked(
        session["user_id"],
        lesson_id
    ):
        return redirect(
            url_for("dashboard")
        )

    conn = get_db()

    conn.execute('''
        INSERT INTO progress
        (
            user_id,
            lesson_id,
            completed,
            completed_at
        )
        VALUES (
            ?,
            ?,
            1,
            CURRENT_TIMESTAMP
        )

        ON CONFLICT(user_id, lesson_id)
        DO UPDATE SET
            completed = 1,
            completed_at = CURRENT_TIMESTAMP
    ''', (
        session["user_id"],
        lesson_id
    ))

    conn.commit()
    conn.close()

    flash(
        f"🎉 Hoàn thành Bài {lesson_id:02d}! "
        f"Làm Quiz để mở bài tiếp theo.",
        "success"
    )

    return redirect(
        url_for(
            "quiz_page",
            lesson_id=lesson_id
        )
    )

@app.route(
    "/lesson/1/complete",
    methods=["POST"],
    endpoint="complete_lesson_one"
)
def complete_lesson_one_route():
    return mark_lesson_complete(
        1
    )

@app.route(
    "/lesson/<int:lesson_id>/complete",
    methods=["POST"]
)
def complete_lesson(lesson_id):
    return mark_lesson_complete(
        lesson_id
    )

def render_quiz(lesson_id):
    if not logged():
        return redirect(
            url_for("login")
        )

    if lesson_id not in QUIZZES:
        return (
            "Không tìm thấy Quiz.",
            404
        )

    if lesson_id not in completed_ids(
        session["user_id"]
    ):
        flash(
            "Bạn cần hoàn thành bài học trước.",
            "error"
        )

        return redirect(
            url_for(
                "lesson_page",
                lesson_id=lesson_id
            )
        )

    questions = QUIZZES[
        lesson_id
    ]

    result = None
    review = None

    if request.method == "POST":
        score = 0
        review = []

        for (
            index,
            (
                question,
                choices,
                answer,
                explanation
            )
        ) in enumerate(
            questions,
            1
        ):
            selected = request.form.get(
                f"q{index}",
                ""
            )

            is_correct = (
                selected == answer
            )

            if is_correct:
                score += 1

            selected_text = next(
                (
                    text
                    for letter, text in choices
                    if letter == selected
                ),
                "Chưa chọn"
            )

            correct_text = next(
                text
                for letter, text in choices
                if letter == answer
            )

            review.append({
                "number": index,
                "question": question,
                "selected_text": selected_text,
                "correct": answer,
                "correct_text": correct_text,
                "is_correct": is_correct,
                "explanation": explanation
            })

        total = len(
            questions
        )

        accuracy = int(
            score
            /
            total
            *
            100
        )

        conn = get_db()

        conn.execute('''
            INSERT INTO quiz_results
            (
                user_id,
                quiz_id,
                score,
                total,
                accuracy,
                submitted_at
            )
            VALUES (
                ?,
                ?,
                ?,
                ?,
                ?,
                CURRENT_TIMESTAMP
            )

            ON CONFLICT(user_id, quiz_id)
            DO UPDATE SET
                score = excluded.score,
                total = excluded.total,
                accuracy = excluded.accuracy,
                submitted_at = CURRENT_TIMESTAMP
        ''', (
            session["user_id"],
            lesson_id,
            score,
            total,
            accuracy
        ))

        conn.commit()
        conn.close()

        result = {
            "score": score,
            "total": total,
            "accuracy": accuracy,
            "xp": score * 20
        }

    return render_template(
        "quiz.html",
        lesson_id=lesson_id,
        lesson=LESSONS[lesson_id],
        questions=questions,
        result=result,
        review=review
    )

@app.route(
    "/quiz/1",
    methods=["GET", "POST"],
    endpoint="quiz_one"
)
def quiz_one_route():
    return render_quiz(
        1
    )

@app.route(
    "/quiz/<int:lesson_id>",
    methods=["GET", "POST"]
)
def quiz_page(lesson_id):
    return render_quiz(
        lesson_id
    )



# =====================================================
# PYLEARN AI - OLLAMA LOCAL AI
# =====================================================

OLLAMA_BASE_URL = (
    os.environ.get(
        "PYLEARN_OLLAMA_URL",
        "http://127.0.0.1:11435"
    )
    .rstrip("/")
)

OLLAMA_MODEL = (
    os.environ.get(
        "PYLEARN_OLLAMA_MODEL",
        "qwen2.5-coder:1.5b"
    )
    .strip()
)


def ollama_request(
    path,
    payload=None,
    timeout=300
):

    import json
    import urllib.request
    import urllib.error

    url = (
        OLLAMA_BASE_URL
        +
        path
    )

    headers = {
        "Content-Type":
            "application/json"
    }

    data = None

    method = "GET"

    if payload is not None:

        data = json.dumps(
            payload,
            ensure_ascii=False
        ).encode(
            "utf-8"
        )

        method = "POST"


    request_object = urllib.request.Request(
        url,
        data=data,
        headers=headers,
        method=method
    )


    try:

        with urllib.request.urlopen(
            request_object,
            timeout=timeout
        ) as response:

            raw = response.read()

            if not raw:

                return {}

            return json.loads(
                raw.decode(
                    "utf-8",
                    errors="replace"
                )
            )


    except urllib.error.HTTPError as error:

        try:

            body = (
                error.read()
                .decode(
                    "utf-8",
                    errors="replace"
                )
            )

        except Exception:

            body = ""


        raise RuntimeError(
            f"Ollama HTTP {error.code}: "
            f"{body or error.reason}"
        )



def ensure_pylearn_cpu_ollama():

    try:
        ollama_request(
            "/api/tags",
            timeout=1.5
        )
        return True
    except Exception:
        pass

    import shutil
    import time

    ollama_exe = shutil.which(
        "ollama"
    )

    if not ollama_exe:
        local_app_data = os.environ.get(
            "LOCALAPPDATA",
            ""
        )

        candidates = [
            os.path.join(
                local_app_data,
                "Programs",
                "Ollama",
                "ollama.exe"
            ),
            os.path.join(
                local_app_data,
                "Ollama",
                "ollama.exe"
            )
        ]

        for candidate in candidates:
            if os.path.exists(candidate):
                ollama_exe = candidate
                break

    if not ollama_exe:
        return False

    env = os.environ.copy()
    env["OLLAMA_HOST"] = "127.0.0.1:11435"
    env["CUDA_VISIBLE_DEVICES"] = "-1"
    env["OLLAMA_VULKAN"] = "0"
    env["OLLAMA_LLM_LIBRARY"] = "cpu_avx2"

    flags = 0

    if os.name == "nt":
        flags = getattr(
            subprocess,
            "CREATE_NO_WINDOW",
            0
        )

    try:
        subprocess.Popen(
            [
                ollama_exe,
                "serve"
            ],
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=flags
        )
    except Exception:
        return False

    for _ in range(20):
        time.sleep(0.5)

        try:
            ollama_request(
                "/api/tags",
                timeout=1.5
            )
            return True
        except Exception:
            pass

    return False

def ollama_status():

    ensure_pylearn_cpu_ollama()

    try:

        data = ollama_request(
            "/api/tags",
            timeout=1.5
        )

        models = []

        for item in data.get(
            "models",
            []
        ):

            name = (
                item.get(
                    "name"
                )
                or
                item.get(
                    "model"
                )
                or
                ""
            )

            if name:

                models.append(
                    name
                )


        return {
            "online":
                True,

            "models":
                models,

            "model_ready":
                (
                    OLLAMA_MODEL
                    in models
                )
        }


    except Exception:

        return {
            "online":
                False,

            "models":
                [],

            "model_ready":
                False
        }


def get_learning_context(
    user_id
):

    done = completed_ids(
        user_id
    )

    quizzes = quiz_map(
        user_id
    )

    current_lesson_id = 1


    for lesson_id in LESSONS:

        if (
            lesson_id not in done
            or
            lesson_id not in quizzes
        ):

            current_lesson_id = (
                lesson_id
            )

            break

    else:

        current_lesson_id = 6


    weak_lesson_id = None

    weak_accuracy = None


    if quizzes:

        weak_lesson_id = min(
            quizzes,
            key=lambda item:
                quizzes[item]["accuracy"]
        )

        weak_accuracy = (
            quizzes[
                weak_lesson_id
            ][
                "accuracy"
            ]
        )


    lines = [
        "Thông tin học tập của sinh viên:",
        (
            "- Họ tên: "
            +
            str(
                session.get(
                    "fullname",
                    "Sinh viên"
                )
            )
        ),
        (
            "- Bài đang nên học: "
            +
            f"Bài {current_lesson_id:02d} - "
            +
            LESSONS[
                current_lesson_id
            ][
                "title"
            ]
        ),
        (
            "- Số bài đã hoàn thành: "
            +
            f"{len(done)}/6"
        )
    ]


    for lesson_id, lesson in LESSONS.items():

        learned = (
            "đã học"
            if lesson_id in done
            else "chưa hoàn thành"
        )


        if lesson_id in quizzes:

            quiz_text = (
                f"Quiz "
                f"{quizzes[lesson_id]['score']}"
                f"/"
                f"{quizzes[lesson_id]['total']}"
                f" "
                f"({quizzes[lesson_id]['accuracy']}%)"
            )

        else:

            quiz_text = (
                "chưa làm Quiz"
            )


        lines.append(
            f"- Bài {lesson_id:02d} "
            f"{lesson['title']}: "
            f"{learned}; "
            f"{quiz_text}"
        )


    if (
        weak_lesson_id is not None
        and
        weak_accuracy is not None
    ):

        lines.append(
            "- Bài có điểm Quiz thấp nhất: "
            f"Bài {weak_lesson_id:02d} - "
            f"{LESSONS[weak_lesson_id]['title']} "
            f"({weak_accuracy}%)."
        )


    return {

        "text":
            "\n".join(
                lines
            ),

        "current_lesson_id":
            current_lesson_id,

        "weak_lesson_id":
            weak_lesson_id,

        "weak_accuracy":
            weak_accuracy
    }


def build_ollama_system_prompt(
    learning_context
):

    return (
        "Bạn là PyLearn AI, trợ lý dạy lập trình Python "
        "cho sinh viên mới bắt đầu.\n\n"

        "QUY TẮC TRẢ LỜI:\n"
        "- Trả lời bằng tiếng Việt dễ hiểu.\n"
        "- Nếu người học gửi code lỗi: chỉ ra lỗi, "
        "giải thích nguyên nhân, rồi đưa code đã sửa.\n"
        "- Khi giải thích code: ưu tiên giải thích từng dòng.\n"
        "- Khi tạo bài tập: chỉ đưa đề trước, "
        "chưa đưa đáp án nếu chưa được hỏi.\n"
        "- Ưu tiên cách đơn giản, đúng mức người mới.\n"
        "- Khi viết code, dùng code block Python.\n"
        "- Không bịa kết quả học tập.\n"
        "- Chỉ dùng dữ liệu học tập được cung cấp.\n"
        "- Câu trả lời nên gọn, rõ, có ví dụ khi cần.\n"
        "- Nếu người dùng hỏi ngoài Python, trả lời ngắn "
        "rồi hướng về việc học Python.\n\n"

        "KHÓA HỌC PYLEARN:\n"
        "Bài 01: Giới thiệu Python.\n"
        "Bài 02: Biến & kiểu dữ liệu.\n"
        "Bài 03: Điều kiện If - Else.\n"
        "Bài 04: Vòng lặp For & While.\n"
        "Bài 05: List & Dictionary.\n"
        "Bài 06: Hàm Function.\n\n"

        +
        learning_context
    )


@app.route("/ai")
def ai_assistant():

    if not logged():

        return redirect(
            url_for(
                "login"
            )
        )


    learning = get_learning_context(
        session[
            "user_id"
        ]
    )

    status = ollama_status()

    current_lesson_id = (
        learning[
            "current_lesson_id"
        ]
    )

    weak_lesson_id = (
        learning[
            "weak_lesson_id"
        ]
    )


    return render_template(
        "ai.html",

        fullname=
            session.get(
                "fullname",
                "Bạn"
            ),

        ai_ready=
            (
                status[
                    "online"
                ]
                and
                status[
                    "model_ready"
                ]
            ),

        ollama_online=
            status[
                "online"
            ],

        model_ready=
            status[
                "model_ready"
            ],

        ai_model=
            OLLAMA_MODEL,

        current_lesson_id=
            current_lesson_id,

        current_lesson=
            LESSONS[
                current_lesson_id
            ],

        weak_lesson_id=
            weak_lesson_id,

        weak_lesson=(
            LESSONS[
                weak_lesson_id
            ]
            if weak_lesson_id
            else None
        ),

        weak_accuracy=
            learning[
                "weak_accuracy"
            ]
    )


@app.route(
    "/ai/status"
)
def ai_status():

    if not logged():

        return jsonify({
            "online": False,
            "model_ready": False
        }), 401


    status = ollama_status()


    return jsonify({
        "online":
            status[
                "online"
            ],

        "model_ready":
            status[
                "model_ready"
            ],

        "model":
            OLLAMA_MODEL
    })


@app.route(
    "/ai/chat",
    methods=["POST"]
)
def ai_chat():

    if not logged():

        return jsonify({
            "success": False,
            "error":
                "Bạn cần đăng nhập trước."
        }), 401


    data = (
        request.get_json(
            silent=True
        )
        or
        {}
    )

    message = (
        data.get(
            "message",
            ""
        )
        .strip()
    )

    history = data.get(
        "history",
        []
    )


    if not message:

        return jsonify({
            "success": False,
            "error":
                "Bạn chưa nhập câu hỏi."
        }), 400


    if len(message) > 8000:

        return jsonify({
            "success": False,
            "error":
                "Tin nhắn quá dài. Hãy rút gọn một chút."
        }), 400


    status = ollama_status()


    if not status[
        "online"
    ]:

        return jsonify({
            "success": False,
            "error":
                "Ollama chưa chạy trên máy. "
                "Hãy mở Ollama rồi thử lại."
        }), 503


    if not status[
        "model_ready"
    ]:

        return jsonify({
            "success": False,
            "error":
                f"Chưa có model {OLLAMA_MODEL}. "
                f"Chạy: ollama pull {OLLAMA_MODEL}"
        }), 503


    learning = get_learning_context(
        session[
            "user_id"
        ]
    )

    system_prompt = (
        build_ollama_system_prompt(
            learning[
                "text"
            ]
        )
    )


    messages = [
        {
            "role":
                "system",

            "content":
                system_prompt
        }
    ]


    if isinstance(
        history,
        list
    ):

        for item in history[-10:]:

            if not isinstance(
                item,
                dict
            ):

                continue


            role = item.get(
                "role"
            )

            content = item.get(
                "content"
            )


            if (
                role
                not in {
                    "user",
                    "assistant"
                }
                or
                not isinstance(
                    content,
                    str
                )
            ):

                continue


            content = (
                content
                .strip()
            )


            if not content:

                continue


            messages.append({
                "role":
                    role,

                "content":
                    content[
                        :6000
                    ]
            })


    messages.append({
        "role":
            "user",

        "content":
            message
    })


    try:

        response = ollama_request(
            "/api/chat",
            payload={
                "model":
                    OLLAMA_MODEL,

                "messages":
                    messages,

                "stream":
                    False,

                "keep_alive":
                    "10m",

                "options": {
                    "temperature":
                        0.35,

                    "num_ctx":
                        2048,

                    "num_predict":
                        512
                }
            },
            timeout=180
        )


        answer = (
            response.get(
                "message",
                {}
            )
            .get(
                "content",
                ""
            )
            .strip()
        )


        if not answer:

            answer = (
                "Mình chưa tạo được câu trả lời. "
                "Bạn thử hỏi lại theo cách khác nhé."
            )


        return jsonify({
            "success":
                True,

            "answer":
                answer,

            "model":
                OLLAMA_MODEL,

            "local":
                True
        })


    except Exception as error:

        print(
            "OLLAMA AI ERROR:",
            error
        )


        return jsonify({
            "success":
                False,

            "error":
                ("AI local gặp lỗi: " + str(error)[:300])
        }), 500




@app.route(
    "/run-code",
    methods=["POST"]
)
def run_code():
    if not logged():
        return jsonify({
            "success": False,
            "output":
                "Bạn cần đăng nhập trước."
        }), 401

    data = request.get_json(
        silent=True
    ) or {}

    code = data.get(
        "code",
        ""
    ).strip()

    if not code:
        return jsonify({
            "success": False,
            "output":
                "Bạn chưa nhập code."
        })

    if len(code) > 4000:
        return jsonify({
            "success": False,
            "output":
                "Code quá dài."
        })

    safe_functions = {
        "print",
        "len",
        "range",
        "int",
        "float",
        "str",
        "bool",
        "list",
        "tuple",
        "dict",
        "set",
        "sum",
        "min",
        "max",
        "abs",
        "round",
        "enumerate",
        "zip"
    }

    try:
        tree = ast.parse(
            code
        )

        blocked_nodes = (
            ast.Import,
            ast.ImportFrom,
            ast.With,
            ast.AsyncWith,
            ast.ClassDef,
            ast.Lambda,
            ast.Try,
            ast.Raise,
            ast.Global,
            ast.Nonlocal,
            ast.Delete,
            ast.Attribute,
            ast.Await,
            ast.Yield,
            ast.YieldFrom
        )

        user_functions = {
            node.name
            for node in ast.walk(tree)
            if isinstance(
                node,
                ast.FunctionDef
            )
        }

        for node in ast.walk(tree):
            if isinstance(
                node,
                blocked_nodes
            ):
                return jsonify({
                    "success": False,
                    "output":
                        "Lệnh này chưa được phép sử dụng trong khu vực luyện tập."
                })

            if (
                isinstance(
                    node,
                    ast.Name
                )
                and
                node.id.startswith("__")
            ):
                return jsonify({
                    "success": False,
                    "output":
                        "Không được sử dụng tên đặc biệt."
                })

            if isinstance(
                node,
                ast.Call
            ):
                if not isinstance(
                    node.func,
                    ast.Name
                ):
                    return jsonify({
                        "success": False,
                        "output":
                            "Hàm này chưa được hỗ trợ."
                    })

                if (
                    node.func.id
                    not in safe_functions
                    and
                    node.func.id
                    not in user_functions
                ):
                    return jsonify({
                        "success": False,
                        "output":
                            f"Hàm '{node.func.id}' chưa được phép sử dụng."
                    })

    except SyntaxError as error:
        return jsonify({
            "success": False,
            "output":
                f'  File "playground.py", line {error.lineno}\n'
                f'SyntaxError: {error.msg}'
        })

    wrapper = f'''
import sys

sys.stdout.reconfigure(
    encoding="utf-8"
)

sys.stderr.reconfigure(
    encoding="utf-8"
)

CODE = {code!r}

SAFE_BUILTINS = {{

    "print": print,
    "len": len,
    "range": range,

    "int": int,
    "float": float,
    "str": str,
    "bool": bool,

    "list": list,
    "tuple": tuple,
    "dict": dict,
    "set": set,

    "sum": sum,
    "min": min,
    "max": max,

    "abs": abs,
    "round": round,

    "enumerate": enumerate,
    "zip": zip

}}

safe_globals = {{

    "__builtins__":
        SAFE_BUILTINS

}}

exec(

    compile(

        CODE,

        "playground.py",

        "exec"

    ),

    safe_globals,

    safe_globals

)
'''

    environment = os.environ.copy()

    environment[
        "PYTHONIOENCODING"
    ] = "utf-8"

    environment[
        "PYTHONUTF8"
    ] = "1"

    try:
        result = subprocess.run(
            [
                sys.executable,
                "-X",
                "utf8",
                "-I",
                "-c",
                wrapper
            ],
            capture_output=True,
            text=True,
            timeout=2,
            encoding="utf-8",
            errors="replace",
            env=environment
        )

        if result.returncode != 0:
            output = (
                result.stderr.strip()
                or
                "Code xảy ra lỗi."
            )

            return jsonify({
                "success": False,
                "output":
                    output[:5000]
            })

        output = result.stdout

        if not output.strip():
            output = (
                "Code chạy thành công nhưng "
                "không có dữ liệu được in ra."
            )

        return jsonify({
            "success": True,
            "output":
                output[:5000]
        })

    except subprocess.TimeoutExpired:
        return jsonify({
            "success": False,
            "output":
                "Code chạy quá lâu và đã được tự động dừng."
        })

    except Exception as error:
        print(
            "RUNNER ERROR:",
            error
        )

        return jsonify({
            "success": False,
            "output":
                "Có lỗi khi chạy code."
        })

@app.route("/logout")
def logout():
    session.clear()

    return redirect(
        url_for("home")
    )

# =====================================================
# PYLEARN ADMIN PANEL
# =====================================================

from functools import wraps as _pylearn_wraps
import os as _pylearn_os
import sqlite3 as _pylearn_sqlite3

_PYLEARN_ADMIN_DB = _pylearn_os.path.join(
    _pylearn_os.path.dirname(_pylearn_os.path.abspath(__file__)),
    "database.db"
)

def _admin_db():
    conn = _pylearn_sqlite3.connect(_PYLEARN_ADMIN_DB)
    conn.row_factory = _pylearn_sqlite3.Row
    return conn

def _admin_current_user_row():
    user_id = session.get("user_id")
    if not user_id:
        return None
    conn = _admin_db()
    try:
        return conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    finally:
        conn.close()

@app.before_request
def _pylearn_sync_user_role():
    if not session.get("user_id"):
        return None

    if request.endpoint in {"static", "logout"}:
        return None

    row = _admin_current_user_row()

    if row is None:
        session.clear()
        return redirect(url_for("login"))

    role = row["role"] if "role" in row.keys() else "user"
    active = row["is_active"] if "is_active" in row.keys() else 1

    session["role"] = role or "user"

    if not int(active if active is not None else 1):
        session.clear()
        flash("Tài khoản của bạn đã bị khóa.", "error")
        return redirect(url_for("login"))

    return None

def admin_required(func):
    @_pylearn_wraps(func)
    def wrapped(*args, **kwargs):
        if not session.get("user_id"):
            return redirect(url_for("login"))
        if session.get("role") != "admin":
            return "Bạn không có quyền truy cập trang Admin.", 403
        return func(*args, **kwargs)
    return wrapped

def _admin_login_value(row):
    for key in ("username", "email", "user_name"):
        if key in row.keys() and row[key]:
            return str(row[key])
    return f"user#{row['id']}"

def _admin_fullname_value(row):
    for key in ("fullname", "full_name", "name"):
        if key in row.keys() and row[key]:
            return str(row[key])
    return _admin_login_value(row)

def _admin_progress_for_user(user_id):
    try:
        done = set(completed_ids(user_id))
    except Exception:
        done = set()

    try:
        quizzes = quiz_map(user_id)
        if not isinstance(quizzes, dict):
            quizzes = {}
    except Exception:
        quizzes = {}

    correct = 0
    total = 0

    for info in quizzes.values():
        if not isinstance(info, dict):
            continue
        try:
            correct += int(info.get("score", 0) or 0)
            total += int(info.get("total", 0) or 0)
        except Exception:
            pass

    return {
        "done": done,
        "quizzes": quizzes,
        "completed_count": len(done),
        "progress_percent": round(len(done) / 6 * 100),
        "quiz_correct": correct,
        "quiz_total": total,
        "quiz_accuracy": round(correct / total * 100) if total else 0,
        "xp": len(done) * 100 + correct * 20
    }

def _admin_user_dict(row):
    progress = _admin_progress_for_user(row["id"])
    result = {
        "id": row["id"],
        "login": _admin_login_value(row),
        "fullname": _admin_fullname_value(row),
        "role": (row["role"] if "role" in row.keys() else "user") or "user",
        "is_active": bool(row["is_active"] if "is_active" in row.keys() else 1),
        "is_self": row["id"] == session.get("user_id")
    }
    result.update(progress)
    return result

@app.route("/admin")
@admin_required
def admin_dashboard():
    conn = _admin_db()
    try:
        rows = conn.execute("SELECT * FROM users ORDER BY id DESC").fetchall()
    finally:
        conn.close()

    users = [_admin_user_dict(row) for row in rows]
    correct = sum(user["quiz_correct"] for user in users)
    total = sum(user["quiz_total"] for user in users)

    stats = {
        "total_users": len(users),
        "active_users": sum(1 for user in users if user["is_active"]),
        "completed_lessons": sum(user["completed_count"] for user in users),
        "quiz_accuracy": round(correct / total * 100) if total else 0
    }

    ai_online = False
    try:
        fn = globals().get("ollama_status")
        if callable(fn):
            status = fn()
            ai_online = bool(status.get("online") and status.get("model_ready", True))
    except Exception:
        pass

    return render_template("admin.html", users=users, stats=stats, ai_online=ai_online)

@app.route("/admin/user/<int:user_id>")
@admin_required
def admin_user_detail(user_id):
    conn = _admin_db()
    try:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    finally:
        conn.close()

    if row is None:
        return "Không tìm thấy người dùng.", 404

    user = _admin_user_dict(row)
    lessons = []

    for lesson_id in sorted(LESSONS):
        lesson = LESSONS[lesson_id]
        lessons.append({
            "id": lesson_id,
            "title": lesson.get("title", f"Bài {lesson_id}"),
            "completed": lesson_id in user["done"],
            "quiz": user["quizzes"].get(lesson_id)
        })

    return render_template("admin_user.html", user=user, lessons=lessons)

@app.route("/admin/user/<int:user_id>/toggle", methods=["POST"])
@admin_required
def admin_toggle_user(user_id):
    if user_id == session.get("user_id"):
        flash("Không thể khóa tài khoản admin đang đăng nhập.", "error")
        return redirect(url_for("admin_user_detail", user_id=user_id))

    conn = _admin_db()
    try:
        row = conn.execute(
            "SELECT id, is_active FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if row is None:
            return "Không tìm thấy người dùng.", 404

        new_value = 0 if int(row["is_active"] or 0) else 1
        conn.execute(
            "UPDATE users SET is_active = ? WHERE id = ?",
            (new_value, user_id)
        )
        conn.commit()
    finally:
        conn.close()

    flash("Đã mở khóa tài khoản." if new_value else "Đã khóa tài khoản.", "success")
    return redirect(url_for("admin_user_detail", user_id=user_id))

@app.route("/admin/user/<int:user_id>/delete", methods=["POST"])
@admin_required
def admin_delete_user(user_id):
    if user_id == session.get("user_id"):
        flash("Không thể xóa tài khoản admin đang đăng nhập.", "error")
        return redirect(url_for("admin_user_detail", user_id=user_id))

    conn = _admin_db()
    try:
        user_row = conn.execute(
            "SELECT id, role FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()

        if user_row is None:
            return "Không tìm thấy người dùng.", 404

        if user_row["role"] == "admin":
            flash("Không xóa tài khoản Admin từ giao diện này.", "error")
            return redirect(url_for("admin_user_detail", user_id=user_id))

        tables = conn.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchall()

        for t in tables:
            table_name = t["name"]
            if table_name == "users":
                continue

            safe = str(table_name).replace('"', '""')
            cols = conn.execute(f'PRAGMA table_info("{safe}")').fetchall()
            names = {c["name"] for c in cols}

            if "user_id" in names:
                conn.execute(
                    f'DELETE FROM "{safe}" WHERE user_id = ?',
                    (user_id,)
                )

        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
    finally:
        conn.close()

    flash("Đã xóa tài khoản và dữ liệu học tập.", "success")
    return redirect(url_for("admin_dashboard"))

# =====================================================
# END PYLEARN ADMIN PANEL
# =====================================================

if __name__ == "__main__":
    init_db()

    app.run(
        debug=True
    )
