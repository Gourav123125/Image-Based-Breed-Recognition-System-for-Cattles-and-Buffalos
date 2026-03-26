from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

app = Flask(__name__)

# ✅ Config
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

IMG_SIZE = (224, 224)

# ✅ Load model
model = tf.keras.models.load_model("model/cattle_breed_cnn_model.h5")

# ✅ Class labels
labels = ['Vechur','Umbalachery','Toda','Tharparkar','Surti','Sahiwal',
          'Red_Sindhi','Red_Dane','Rathi','Pulikulam','Ongole','Nimari','Nili_Ravi']


# ✅ Home route
@app.route("/")
def home():
    return render_template("index.html")


# ✅ Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files['file']

    if file.filename == "":
        return jsonify({"error": "Empty filename"})

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # Preprocess image
    img = image.load_img(filepath, target_size=IMG_SIZE)
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)

    # Prediction
    prediction = model.predict(img_array)[0]

    # 🔥 Top 3 predictions
    top_indices = prediction.argsort()[-3:][::-1]

    all_predictions = []
    for i in top_indices:
        all_predictions.append({
            "label": labels[i],
            "value": round(float(prediction[i]) * 100, 2)
        })

    return jsonify({
        "breed": labels[np.argmax(prediction)],
        "confidence": round(float(np.max(prediction)) * 100, 2),
        "all_predictions": all_predictions
    })


# ✅ Run server
if __name__ == "__main__":
    app.run(debug=True)