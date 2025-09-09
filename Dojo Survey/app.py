from flask import Flask ,render_template ,request

app = Flask(__name__)

@app.route('/')
def displayForm():
    return render_template("index.html")

@app.route('/result' , methods=['POST'])
def createUser():
    print(request.form)
    name_from_form = request.form['name']
    location_from_form = request.form['location']
    language_from_form =request.form['language']
    comment_from_form =request.form['comments']
    gender_from_form = request.form['gender']
    hobbies_from_form = request.form['hobbies']

    return render_template("info.html" , hobbies=hobbies_from_form , gender=gender_from_form ,name= name_from_form ,location=location_from_form ,language=language_from_form ,comment=comment_from_form )




if __name__  == "__main__":
    app.run(debug=True, port=5001)