from flask import Flask, request, render_template
import requests
 
app = Flask(__name__)
 
@app.route('/', methods=['GET', 'POST'])
def index():
    geoip_data = None
    if request.method == 'POST':
        ip = request.form.get('ip')
        if ip:
            url = f"http://www.geoplugin.net/json.gp?ip={ip}"
            try:
                response = requests.get(url)
                response.raise_for_status()
                geoip_data = response.json()
            except requests.RequestException as e:
                geoip_data = {"error": str(e)}
    return render_template('index.html', geoip_data=geoip_data)
 
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
