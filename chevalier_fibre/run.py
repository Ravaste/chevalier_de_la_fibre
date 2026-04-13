from app import create_app

app = create_app()

if __name__ == "__main__":
    # Host 127.0.0.1 pour être accessible sur le réseau local (Wi-Fi/Portail)
    app.run(host='127.0.0.1', port=5000, debug=True)