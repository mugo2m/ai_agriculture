from flask import Flask, render_template, request, abort
import json
import os

app = Flask(__name__)

# Load crop data once at startup
DATA_PATH = os.path.join("data", "crop_info.json")
with open(DATA_PATH, encoding="utf-8") as f:
    crop_data = json.load(f)

@app.route("/", methods=["GET", "POST"])
def index():
    crops = list(crop_data.keys())
    selected_crop = None
    crop_info = None

    if request.method == "POST":
        selected_crop = request.form.get("crop")
        if selected_crop not in crop_data:
            abort(404, description="Crop not found")
        crop_info = crop_data[selected_crop]

    return render_template("index.html", crops=crops, selected_crop=selected_crop, crop_info=crop_info)

if __name__ == "__main__":
    app.run(debug=True)
