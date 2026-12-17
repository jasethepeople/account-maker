import os

from api import app


def main(host=None, port=None):
    server_host = host if host is not None else os.environ.get("HOST", "0.0.0.0")
    server_port = int(os.environ.get("PORT", "80")) if port is None else int(port)
    app.run(host=server_host, port=server_port, debug=False)


if __name__ == "__main__":
    main()
