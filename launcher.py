
import threading
import webbrowser

from app import app


if __name__ == "__main__":
    url = "http://127.0.0.1:5000"

    threading.Timer(
        1.0,
        lambda: webbrowser.open(url)
    ).start()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False,
    )
