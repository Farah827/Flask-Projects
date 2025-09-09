from flask import Flask , session , render_template , redirect ,request
from itsdangerous import URLSafeTimedSerializer

app = Flask(__name__)
app.secret_key="sdfghjkl"

cookie_value ="eyJjb3VudGVyIjo0NSwidmlzaXQiOjEyfQ.aJ3qFg.bO-oI0YuE5HrbTNSPErqUBZ4GTA"

serializer = URLSafeTimedSerializer(app.secret_key)

try:
    data = serializer.loads(cookie_value)
    print("Decoded session data:", data)
except Exception as e:
    print("Error decoding cookie:", e)



@app.route('/')
def index():
    if 'visit' not in session:
        session['visit'] =0
    if 'counter' not in session:
        session['counter'] = 0

    session['visit'] += 1
    session['counter'] +=1
    
    return render_template('index.html' , visit = session['visit'] , counter = session['counter'])



@app.route('/add2')
def add2():
    if 'counter' in session:
        session['counter'] += 1

    return redirect('/') 

@app.route('/reset') 
def resetCounter():
    session['counter'] =0
    return redirect('/')  


@app.route('/increment' , methods=['POST'])
def increment():
    incrementValue = int(request.form['increment'])
    if 'counter' not in session:
        session['counter']=0
    session['counter'] += incrementValue
    return redirect('/')    


@app.route('/destroy-session')
def destroySession():
    session.clear()
    return redirect('/')




if __name__ == "__main__":
    app.run(debug=True)