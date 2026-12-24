from flask import Flask, request, jsonify

app = Flask(name)

@app.route("/", methods=["GET", "POST"])
def webhook():
       if request.method == "GET":

            return "Bot is running", 200

      data = request.json
      print("Received")
      return "OK", 200