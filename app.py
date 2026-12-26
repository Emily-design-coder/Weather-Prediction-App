from flask import Flask, render_template, request
import json
import urllib.request
from urllib.parse import quote

app = Flask(__name__)

@app.route("/getweather", methods=["POST", "GET"])
def weather():
    if request.method == 'POST':
        location = request.form['city']
    else:
        location = 'chennai'

    api = "049854e660b87d9701cff0e9b20ec942"

    try:
        source = urllib.request.urlopen('http://api.openweathermap.org/data/2.5/weather?q='+location+'&appid='+api).read()

        response_data = json.loads(source)
    
        data = {
            "country_code": str(response_data['sys']['country']),
            "temp": str(round(response_data['main']['temp'] - 273.15, 2)) + ' °C',
            "location": str(response_data['name']),
        }

        return render_template('index.html', data=data)

    except (Exception):

        return render_template('index.html', error="Give the correct location")

@app.route('/',)
def index():
    return render_template('index.html')

app.run(host='0.0.0.0', port=8080)