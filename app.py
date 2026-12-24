from flask import Flask, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def webhook():
  if request.method == "GET":
    if request.args.get("hub.verify_token") == "8600":
      return request.args.get("hub.challenge"), 200
    return "Invalid token", 403

  data = request.json
  print(data)
  return "OK", 200
