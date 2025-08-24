from flask import Flask, request, jsonify, send_from_directory
app = Flask(__name__)

locations = []

@app.route("/update_location", methods=["POST"])
def update_location():
    data = request.json
    lat = data.get("lat")
    lon = data.get("lon")
    locations.append({"lat": lat, "lon": lon})
    return jsonify({"status": "success"})

@app.route("/locations", methods=["GET"])
def get_locations():
    return jsonify(locations)

@app.route("/")
def serve_frontend():
    return send_from_directory('../frontend', 'index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)