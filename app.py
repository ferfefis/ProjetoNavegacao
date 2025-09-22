from flask import Flask, render_template,  url_for

app = Flask (__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/pessoa')
def pessoa():
    return render_template('pessoa.html')

@app.route('/animal')
def animal():
    return render_template('animal.html')

if __name__ == '__main__':
    app.run(debug=True)