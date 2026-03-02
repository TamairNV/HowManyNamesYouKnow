from flask import Blueprint, render_template, request, redirect, url_for
from flask import jsonify, session
#temp stuff
main = Blueprint('main', __name__)

from flask import Flask, render_template, request

import logging
from datetime import datetime, timedelta
from flask import Blueprint, render_template, redirect, url_for, request, flash, session, current_app
from app.forms import *

from flask_bcrypt import Bcrypt
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from . import limiter


from flask import Flask, jsonify, request

import csv
fakeAmount = 0.1
proportions = [
    {"amount":0.2,
    "bounds": [ 0,0.01]},
        {"amount":0.25,
    "bounds": [ 0.01,0.1]},
        {"amount":0.4,
    "bounds": [ 0.1,0.9]
    }

]
from faker import Faker

fake = Faker()

with open('name_popularity_results.csv', 'r', encoding='utf-8') as f:
    row_count = sum(1 for row in f)
    
print(row_count)

@main.route('/api/getNames')
def get_names():
    
    count = request.args.get('count', type= int,default=50)
    print(f"getting {count} names")
    indexes = getNameIndexs(count)
    i = 0
    names = []
    with open('name_popularity_results.csv', 'r',encoding='utf-8') as file:
        reader = csv.reader(file)
        for row in reader:
            if i in indexes:
                
                n = row[0].strip("," " ").replace("_"," ")
                if "(" in n:
                    n = n[:n.index("(")]
                names.append({"name": n,"index": i,"linksNumber":row[1]})

            i +=1
    
    for i in range(int(fakeAmount * count)):
        names.append({"name": fake.name(),"index": -1,"linksNumber": -1})
    random.shuffle(names)

    return jsonify({"names": names})



from scripts.sqlManager import *


@main.route('/login', methods=['GET', 'POST'])
def login():
    

    form = loginForm()
 
    if form.validate_on_submit():
        
        name = form.username.data
        password = form.password.data
        loginAtt = login_user_sql(name,password)

        if loginAtt:
            session.clear()
        
            flash('Login successful!')
            session['username'] = name

            session['id'] = loginAtt
            print(f"DEBUG: Session set to {session.get('id')}")
        


     
            return redirect(url_for('main.KnowNames'))
        else:
            flash('Invalid username or password.')
    else:
        f'VALIDATION FAILURE from IP {request.remote_addr}.'

    return render_template('login.html',form=form,)

@main.route('/', methods=['GET', 'POST'])
def register():
    form = Register()
    client_ip = request.remote_addr
    usernameTaken = False
    if form.validate_on_submit():
        if is_username_free(form.username.data):
            create_user(form.username.data,form.confirmPassword.data)
            return redirect(url_for("main.login"))
        else:
            usernameTaken = True
            flash('Invalid username or password.')
            return render_template('register.html', form = form,name = form.username.data,error = usernameTaken)
   
    return render_template('register.html', form = form,name = form.username.data,error = usernameTaken)



@main.route("/KnowNames")
def KnowNames():
        # In KnowNames
    print(f"DEBUG: Session received as {session.get('id')}")

        
    if not session.get('id'):
        return redirect(url_for("main.login"))
    return render_template('Knowing.html')
import random
def getNameIndexs(count):
    nameIndexs = []
    for pro in proportions:
        amount = int(count*pro['amount'])
    
        bounds = pro['bounds']
    
        for i in range(amount):
            rowIndex = random.randint(int(bounds[0]*row_count),int(bounds[1]*row_count))
            nameIndexs.append(rowIndex)



    return nameIndexs



@main.route('/nameData', methods=['POST'])
def saveKnowData():
    data = request.get_json()
    print(data)
    if not data:
        print("Raw data received:", request.data)
        return {"status": "error", "message": "Invalid JSON"}, 400
    print(session['id'],data['name'],data['linksNumber'],data['index'],data['result'])
    log_user_vote(session['id'],data['name'],data['linksNumber'],data['index'],data['result'])
    return {"status": "success", "message": "Location received"}
