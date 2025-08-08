from flask import Flask, request, render_template
import joblib
import numpy as np

# Cargar modelos y escaladores
model = joblib.load('./model/insurance-ml.pkl')
sc_x = joblib.load('./model/scaler_x.pkl')
sc_y = joblib.load('./model/scaler_y.pkl')

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    edad = None
    
    if request.method == 'POST':
        try:
            edad = int(request.form['edad'])
            edad_sc = sc_x.transform(np.array([[edad]]))
            prediction = model.predict(edad_sc)
            prediction_sc = sc_y.inverse_transform(prediction) * 1000
            result = round(prediction_sc[0][0], 2)
        except ValueError:
            result = "Por favor ingrese un valor numérico válido."
        
    return render_template('index.html', result=result, edad=edad)

if __name__ == '__main__':
    app.run(debug=True)
