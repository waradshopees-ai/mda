from database import save_user
from flask import Flask, render_template, request
from pymongo.errors import PyMongoError

app = Flask(__name__, template_folder='../Frontend')


@app.route('/')
def home():
  return render_template('index.html')


@app.route('/login', methods=['POST'])
def login():
  uname = request.form.get('username', '').strip()
  pwd = request.form.get('password', '')

  if not uname or not pwd:
    return render_template(
        'index.html', error='Username and password are required.'
    )

  try:
    save_user(uname, pwd)
  except PyMongoError as exc:
    return render_template('index.html', error=f'Database error: {exc}')

  return render_template('index.html', msg='Data Saved in MongoDB!')


if __name__ == '__main__':
  app.run(debug=True)
