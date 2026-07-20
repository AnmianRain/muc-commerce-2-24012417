from functools import wraps
from pathlib import Path
import pandas as pd
from flask import send_file, Flask, flash, jsonify, redirect, render_template, request, session, url_for
from io import BytesIO
from services.data_service import load_dashboard_data
from services.qa_service import answer_question


BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
app.config["SECRET_KEY"] = "day07-classroom-demo-key"


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "username" not in session:
            flash("请先登录后再访问数据看板。", "warning")
            return redirect(url_for("login"))
        return view(*args, **kwargs)

    return wrapped_view


@app.route("/")
def index():
    return redirect(url_for("dashboard") if "username" in session else url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if username == "student" and password == "day07":
            session["username"] = username
            flash("登录成功，欢迎进入电商用户分析系统。", "success")
            return redirect(url_for("dashboard"))
        flash("账号或密码错误。演示账号：student / day07", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("你已安全退出。", "success")
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    category = request.args.get("category", "全部")
    dashboard_data = load_dashboard_data(BASE_DIR, category)
    return render_template(
        "dashboard.html",
        username=session["username"],
        selected_category=category,
        **dashboard_data,
    )


@app.route("/assistant")
@login_required
def assistant():
    return render_template("assistant.html", username=session["username"])


@app.route("/api/ask", methods=["POST"])
@login_required
def ask():
    payload = request.get_json(silent=True) or {}
    question = str(payload.get("question", "")).strip()
    if not question:
        return jsonify({"ok": False, "answer": "请输入一个与项目数据有关的问题。"}), 400
    return jsonify({"ok": True, "answer": answer_question(BASE_DIR, question)})


@app.errorhandler(404)
def page_not_found(_error):
    return render_template("404.html"), 404
@app.route("/download")
def download_category():
    # 读取品类参数，和dashboard筛选逻辑完全一致
    selected_category = request.args.get("category", "全部")
    data_dir = Path(__file__).parent / "data"
    category_df = pd.read_csv(data_dir / "category_analysis.csv", encoding="utf-8-sig")

    # 筛选逻辑和看板保持一致
    if selected_category != "全部":
        category_df = category_df[category_df["PreferedOrderCat"] == selected_category].copy()

    # 内存生成CSV，不落地本地文件
    output_buffer = BytesIO()
    category_df.to_csv(output_buffer, index=False, encoding="utf-8-sig")
    output_buffer.seek(0)

    # 文件名带品类标识，兼容中文文件名不乱码
    filename = f"品类筛选结果_{selected_category}.csv"
    return send_file(
        output_buffer,
        mimetype="text/csv",
        as_attachment=True,
        download_name=filename.encode("utf-8").decode("latin-1")
    )

if __name__ == "__main__":
    app.run(debug=False, port=5000)
