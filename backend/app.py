from flask import Flask, jsonify, request
from flask_cors import CORS

from controller import (
    get_gateway_status,
    add_policy,
    get_all_policies,
    deploy_policy
)

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "project": "TrustPath",
        "message": "TrustPath Backend is running!"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Backend is working properly"
    })


@app.route("/api/gateways")
def gateways():
    return jsonify(get_gateway_status())


@app.route("/api/policies", methods=["GET", "POST"])
def policies():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}

        source_ip = data.get("source_ip")
        port = data.get("port")
        action = data.get("action")

        if not source_ip or port is None or not action:
            return jsonify({
                "error": "source_ip, port and action are required"
            }), 400

        if not isinstance(port, int) or not 1 <= port <= 65535:
            return jsonify({
                "error": "Port must be between 1 and 65535"
            }), 400

        if action not in ["BLOCK", "ALLOW"]:
            return jsonify({
                "error": "Action must be BLOCK or ALLOW"
            }), 400

        policy = add_policy(source_ip, port, action)

        return jsonify({
            "message": "Policy created successfully",
            "policy": policy
        }), 201

    return jsonify(get_all_policies())


@app.route("/api/deploy/<int:policy_id>", methods=["POST"])
def deploy(policy_id):
    result = deploy_policy(policy_id)

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)