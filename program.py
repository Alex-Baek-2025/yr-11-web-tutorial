from bottle import route, run, template, static_file
@route('/')
def main():
    return template('home')


@route('/me')
def index():
    return template('me')

@route('/contact')
def index():
    return template('contact')

@route('/about')
def index():
    return template('about')


@route('/static/<filename>')
def server_static(filename):
    return static_file(filename, root='./static')
    

run(host='localhost', port=8080, reloader=True)