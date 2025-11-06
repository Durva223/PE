from flask import Flask, render_template, request

app = Flask(__name__)

def advice(data):
    tips = []

    if data['bulbs'] == 'incandescent':
        tips.append("Replace incandescent bulbs with LED bulbs to save up to 80% energy.")

    if int(data['ac_hours']) > 8:
        tips.append("Reduce AC usage or use temperature control mode to save electricity.")

    if data['standby'] == 'yes':
        tips.append("Unplug devices or use smart strips to avoid standby power loss.")

    if int(data['geyser']) > 30:
        tips.append("Use solar water heating or reduce geyser time to save energy.")

    if not tips:
        return ["Your electricity usage seems efficient. Keep it up!"]
    
    return tips

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    form_data = {
        'bulbs': request.form.get('bulbs'),
        'ac_hours': request.form.get('ac_hours'),
        'standby': request.form.get('standby'),
        'geyser': request.form.get('geyser')
    }
    suggestions = advice(form_data)
    return render_template('result.html', tips=suggestions)

if __name__ == '__main__':
    app.run(debug=True)
