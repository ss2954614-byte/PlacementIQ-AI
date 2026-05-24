from flask import Flask, render_template, request
import joblib
import numpy as np
# import mysql.connector

app = Flask(__name__)

# Load trained model
model = joblib.load(
    r'C:\Users\ss295\Desktop\desktop\Data Science\Projects\PlacementIQ — AI-Powered Placement & Salary Prediction System\model\placement_model.pkl'
)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict')
def predict():
    return render_template('predict.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')


@app.route('/result', methods=['POST'])
def result():

    features = [

        float(request.form['cgpa']),
        int(request.form['internships']),
        int(request.form['projects']),
        int(request.form['workshops']),
        int(request.form['aptitude']),
        float(request.form['softskills']),
        int(request.form['extracurricular']),
        int(request.form['training']),
        float(request.form['ssc']),
        float(request.form['hsc'])

    ]

    final_features = np.array([features])

    prediction = model.predict(final_features)

    if prediction[0] == 'Placed':
        result = "Placed"
    else:
        result = "Not Placed"


    # INSERT DATA INTO MYSQL

    # query = """

    # INSERT INTO predictions (

    #     cgpa,
    #     internships,
    #     projects,
    #     workshops,
    #     aptitude_score,
    #     soft_skills,
    #     extracurricular,
    #     placement_training,
    #     ssc_marks,
    #     hsc_marks,
    #     prediction

    # )

    # VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)

    # """

    # values = (

    #     features[0],
    #     features[1],
    #     features[2],
    #     features[3],
    #     features[4],
    #     features[5],
    #     features[6],
    #     features[7],
    #     features[8],
    #     features[9],
    #     result

    # )

    # cursor.execute(query, values)

    # db.commit()


    return render_template('result.html', prediction=result)

# @app.route('/history')
# def history():

#     cursor.execute("SELECT * FROM predictions")

#     data = cursor.fetchall()

#     return render_template('history.html', records=data)
    


# db = mysql.connector.connect(

#     host="localhost",
#     user="root",
#     password="Password",
#     database="placementiq"

# )

# cursor = db.cursor()

if __name__ == '__main__':
    app.run(debug=True)



