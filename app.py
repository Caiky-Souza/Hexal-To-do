import os
from flask import *
from helpers import *

app = Flask(__name__)
app.secret_key = os.urandom(24)

@app.route("/")
def index():
    try: 
        id = session["user_id"]
        return redirect("/home")
    except:
        return render_template("index.html")

@app.route("/register", methods=["POST","GET"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        senha = request.form.get("senha")

        if not name or not senha:
            return render_template("error.html", message="Ops, um dos campos está vazio.")
        
        elif not name.isalnum() or not senha.isalnum():
            return render_template("error.html", message="Um dos campos possuem carácteres especiais, o que não é permitido.")
        
        elif have_user(name):
            return render_template("error.html", message="Esse usuário já está registrado.")
        
        hash = gen_hash(senha) 
        id = gen_id()

        add_user(name, hash, id)

        session["user_id"] = id 

        return redirect("/home")
        

    return render_template("register.html")

@app.route("/logout")
def logout():
    session.pop("user_id")
    return redirect("/")

@app.route("/login",methods=["POST","GET"])
def login():
    if request.method == "POST":
        name = request.form.get("name")
        senha = request.form.get("senha")
        
        if check_hash(name, senha):
            return redirect("/home")
        else:
            return render_template("error.html", message="O usuário não está registrado ou a senha é invalida")

    return render_template("login.html")

@app.route("/home",methods=["POST","GET"])
@login_required
def home():
    if request.method == "POST":
        task_name = request.form.get("taskname")
        task_desc = request.form.get("taskdesc")

        list = {
            "taskname":task_name,
            "taskdesc":task_desc
        }
        try:
            start_date = request.form.get("taskstart")
            list["taskstart"] = start_date
        except:
            list["taskstart"] = None
        
        try:
            end_date = request.form.get("taskend")
            list["taskend"] = end_date
        except:
            list["taskend"] = None

        try:
            start_time = request.form.get("tasktimestart")
            list["tasktimestart"] = start_time
        except:
            list["tasktimestart"] = None

        try:
            end_time = request.form.get("tasktimeend")
            list["tasktimeend"] = end_time
        except:
            list["tasktimeend"] = None

        try:
            tags = request.form.get("tasktags")
            tags = get_tags(tags)

            list["tasktags"] = tags
        except:
            list["tasktags"] = None
        
        add_task(list)

    id = int(session["user_id"])

    return render_template("home.html", tasks=get_today_tasks(), user = get_name(id))

@app.route("/api/change_status", methods=["POST"])
def task_change_status():
    data = request.json

    try: 
        taskid = data["taskid"]
        status = data["new_status"]
        change_status(taskid, status)

    except:
        pass

    return redirect("/")

@app.route("/api/update_task", methods=["POST"])
def task_update():
    if request.method == "POST":
        task_name = request.form.get("taskname")
        task_desc = request.form.get("taskdesc")
        task_id = request.form.get("taskid")
        
        list = {
            "taskname":task_name,
            "taskdesc":task_desc,
            "taskid":task_id
        }

        try:
            start_date = request.form.get("taskstart")
            list["taskstart"] = start_date
        except:
            list["taskstart"] = None
        
        try:
            end_date = request.form.get("taskend")
            list["taskend"] = end_date
        except:
            list["taskend"] = None

        try:
            start_time = request.form.get("tasktimestart")
            list["tasktimestart"] = start_time
        except:
            list["tasktimestart"] = None

        try:
            end_time = request.form.get("tasktimeend")
            list["tasktimeend"] = end_time
        except:
            list["tasktimeend"] = None

        try:
            tags = request.form.get("tasktags")
            tags = get_tags(tags)

            list["tasktags"] = tags
        except:
            list["tasktags"] = None
        
        update_task(list)
        
        return redirect("/home")

@app.route("/api/get_task", methods= ["POST"])
def task_get():
    data = request.json

    try:
        taskid = data["taskid"]
        task = get_task(taskid)
        
        return jsonify(task)
    except:
        pass



@app.route("/api/delete_task", methods= ["POST"])
def task_delete():
    data = request.json

    try:
        taskid = data["taskid"]
        delete_task(taskid)
    except:
        pass

    print(data)
    return jsonify({
        "status_code": 200
        })

@app.route("/profile")
@login_required
def profile():
    pass
if __name__ == "__main__":
    app.run(debug=True)