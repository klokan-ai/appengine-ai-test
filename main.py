from app import create_app

app = create_app()


@app.route("/health")
def health():
    return "OK", 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=9099, debug=True)
