from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/save', methods=['POST'])
def save():
    text = request.form['text']
    with open('saved_text.txt', 'a') as f:
        f.write(text + '\n---\n')
    return "Saved!"

if __name__ == '__main__':
    app.run(debug=True)
