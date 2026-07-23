from bottle import route, run, template, view, static_file
@route('/')
def main():
    return "Welcome"


@route('/me')
def index():
    return template('me')

@route('/static/<filename>')
def server_static(filename):
    return static_file(filename, root='./static')

run(host='localhost', port=8080, reloader=True)