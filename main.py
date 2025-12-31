from flask import Flask, request
import base64

app = Flask(__name__)

@app.route("/", methods=["POST"])
def process_upload():
    envelope = request.get_json()
    if not envelope:
        return "Bad Request: no JSON", 400

    # Handle Pub/Sub message
    if "message" in envelope and "data" in envelope["message"]:
        data = base64.b64decode(envelope["message"]["data"]).decode("utf-8")
        print("RECEIVED:", data)
    else:
        print("No message data found")

    return "OK", 200

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
