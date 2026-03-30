# epdcat <<EOF > README.md
# ASL Alphabet to Text Converter ✋📖

An AI-powered Sign Language recognition system that converts American Sign Language (ASL) hand gestures into real-time text and speech.

## 🛠️ Features
- **Real-time Detection:** Uses MediaPipe for high-speed hand landmark tracking.
- **Machine Learning:** Trained using a Random Forest Classifier for high accuracy.
- **Text-to-Speech:** Integrated voice output for recognized sentences.
- **UI Overlay:** Live webcam feed with character predictions and suggestions.

## ⚙️ Installation
1. Install dependencies: \`pip install -r requirements.txt\`
2. Run data collector: \`python src/collect_data.py\`
3. Train model: \`python src/train_model.py\`
4. Run app: \`python src/main_app.py\`

## 📂 Project Structure
- \`data/\`: Hand landmark coordinates.
- \`src/collect_data.py\`: Script to record hand gestures.
- \`src/train_model.py\`: Script to train the ML model.
- \`src/main_app.py\`: The final real-time application.
EOF