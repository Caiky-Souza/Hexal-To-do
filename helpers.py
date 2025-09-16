from flask import session,redirect, render_template
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
from functools import wraps
import random
import os
from datetime import date

connection = sqlite3.connect("todo_database.db", check_same_thread=False)
cur = connection.cursor()

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            if session["user_id"]:
                pass
        except:
            return redirect("/login")
        
        return func(*args, **kwargs)

    return wrapper

def have_user(name):

    if cur.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone():
        print(cur.execute("SELECT * FROM users WHERE name = ?", (name,)).fetchone())
        return True
    
    return False

def get_name(id):
    return cur.execute("SELECT name FROM users WHERE user_id = ?", (id,)).fetchone()[0]

def gen_id():
    while True:
        id = random.randint(1,10000)

        ids_list = cur.execute("SELECT user_id FROM users").fetchall()

        if not id in ids_list:
            return id

def add_user(name, hash, id):
    cur.execute("INSERT INTO users (name, hash, user_id) VALUES (?, ?, ?)", (name, hash, id))
    connection.commit()

def check_hash(name, senha):
    try:
        row = cur.execute("SELECT user_id, hash FROM users WHERE name = ?", (name, )).fetchone()
        id, hash = row
    except:
        return False

    if check_password_hash(hash, senha):
        session["user_id"] = id
        return True
 
    return False

def gen_hash(senha):
    return generate_password_hash(senha)

def add_task(dict):
    id = session["user_id"]
    
    cur.execute("INSERT INTO tasks (user_id, taskname, taskdesc, startdate, enddate, starttime, endtime, status, tags) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (id, dict["taskname"], dict["taskdesc"], dict["taskstart"], dict["taskend"], dict["tasktimestart"], dict["tasktimeend"], "Incomplete", dict["tasktags"]))
    connection.commit()

def get_tasks():
    id = session["user_id"]

    tasks = cur.execute("SELECT * FROM tasks WHERE user_id = ?", (id, )).fetchall()

    return tasks

def get_today_tasks():
    id = session["user_id"]
    today = date.today()

    today = today.strftime("%Y-%m-%d")

    tasks = cur.execute("SELECT * FROM tasks WHERE user_id = ? AND enddate = ? OR enddate = ''", (id, today)).fetchall()

    return tasks

def change_status(taskid, new_status):
    try:
        cur.execute("UPDATE tasks SET status = ? WHERE id = ?",(new_status, int(taskid)))
        connection.commit()
    except:
        print("HOUVE UM ERRO")

def delete_task(taskid):
    cur.execute("DELETE FROM tasks WHERE id = ?", (int(taskid),))
    connection.commit()

def update_task(dict):
    cur.execute("UPDATE tasks SET taskname = ?, taskdesc = ?, startdate = ?, enddate = ?, starttime = ?, endtime = ?, status = ?, tags = ? WHERE id = ?", (dict["taskname"], dict["taskdesc"], dict["taskstart"], dict["taskend"], dict["tasktimestart"], dict["tasktimeend"], "Incomplete", dict["tasktags"], dict["taskid"]))
    connection.commit()

def get_task(taskid):
    task = cur.execute("SELECT * FROM tasks WHERE id = ?", (int(taskid), )).fetchone()
    print(task)
    return {
        "taskid": task[0],
        "taskname": task[2],
        "taskdesc": task[3],
        "startdate": task[4],
        "enddate": task[5],
        "starttime": task[6],
        "endtime": task[7],
        "status": task[8],
        "tags": task[9],
    }
def get_tags(string):
    tags = ""

    unf_tags = string.split(",")

    for tag in unf_tags:
        tags += "^" + tag.strip()
    
    return tags