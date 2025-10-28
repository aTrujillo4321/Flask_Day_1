from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
app = Flask(__name__)
bootstrap = Bootstrap5(app)

@app.route('/')
def hello():
  html = """
  <h1>Favorite acronyms</h1>
  <p> Kyle. P = Q.U.I.T </p>
"""
  return html

@app.route('/Alexander')
def acronym():
  html = """
  <h1> My Acronym </h1>
  <p> Alexander. T = S.H.I.T </p>
  """
  return html

@app.route('/my_template')
def image():
  return render_template('templates.html')

#Git Repository
#