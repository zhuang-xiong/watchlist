from flask import Flask
from flask import url_for
from markupsafe import escape
app = Flask(__name__)

@app.route('/')
def hello():
    return 'hello world'


@app.route('/user/<name>')
def user_page(name):
    return f'User: {escape(name)}'


@app.route('/test')
def test_for_url():
    print(url_for('user_page',name = 'xz'))
    # 输出/user/xz

    # 输出/
    print(url_for('hello'))

    print(url_for('test_for_url',num = 2))
    return 'test page'



if __name__ == '__main__':
    app.run()
