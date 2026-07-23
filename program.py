from bottle import route, run, template, view, static_file
@route('/')
def main():
    return "Welcome"


@route('/me')
@view('me')
def hello():
    return template('me.tpl')
run(host='localhost', port=8080, reloader=True)
