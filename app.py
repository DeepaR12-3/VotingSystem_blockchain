from flask import Flask, render_template, request
from blockchain import VoteBlockchain
import hashlib
import time

app = Flask(__name__)
blockchain = VoteBlockchain()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/vote", methods=["POST"])
def vote():
    voter_id = request.form["voter_id"]
    product_id = request.form["product_id"]
    vote_value = int(request.form["vote_value"])

    voter_hash = hashlib.sha256(voter_id.encode()).hexdigest()

    if blockchain.has_voted(voter_hash, product_id):
        return "❌ You already voted on this product. <a href='/'>Go back</a>"

    vote_data = {
        "voter_id": voter_hash,
        "product_id": product_id,
        "vote_value": vote_value,
        "timestamp": time.time()
    }

    blockchain.add_vote(vote_data)
    return "✅ Vote successfully added! <a href='/'>Go back</a>"

@app.route("/chain")
def chain():
    return render_template("chain.html", chain=blockchain.chain)

if __name__ == "__main__":
    # show message so you know the server started
    print("Starting Flask server on http://127.0.0.1:5000")
    app.run(debug=True, host="127.0.0.1", port=5000)
