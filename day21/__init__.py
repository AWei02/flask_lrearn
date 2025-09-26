from flask import Flask, request, session, redirect


def auth():
    if request.path.startswith("/static"):
        # 继续向后执行，不拦截
        return

    if request.path == '/login':
        # 继续向后执行，不拦截
        return

    user_info = session.get("user_info")
    if user_info:
        # 继续向后执行，不拦截
        return

    return redirect('/login')


def get_real_name():
    user_info = session.get("user_info")
    return user_info['real_name']


def create_app():
    app = Flask(__name__)
    app.secret_key = 'sdfsdf89ojlkfs23lskdjflksjdlfkjsdfl'

    from .views import account
    from .views import order
    app.register_blueprint(account.ac)
    app.register_blueprint(order.od)

    app.before_request(auth)
    app.template_global()(get_real_name)
    return app
