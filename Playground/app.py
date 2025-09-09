from flask import Flask , render_template

app = Flask(__name__)

@app.route('/play')
def playLevel1():
    return render_template("play.html" , times=3 , box_color= "blue" )

@app.route('/play/<int:x>')
def playLevel2(x):
    return render_template("play.html" , times=x , box_color = "blue")


@app.route('/play/<int:x>/<color>/')
def play(x=3, color='blue'):
    return render_template("play.html" ,times= x , box_color=color)

if __name__=="__main__":
    app.run(debug=True ,port=1222)