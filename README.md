# DefektGuard

<!-- Check out my Project -->

DefektGuard is an AI-powered computer vision system designed to detect damaged goods in real-time during warehouse operations. The solution improves quality control, reduces waste, and boosts warehouse efficiency through smart automation.

## Project Description

### **Overview**

**DefektGuard** is a real-time AI-powered product damage detection system built for enhancing warehouse efficiency and product quality. It leverages computer vision to identify damaged inventory—like dents, leaks, and tears—during loading and unloading operations, reducing manual effort and minimizing inventory loss.

---

## Features

### **1. Real-Time Damage Detection**
*   **Live Video Analysis**: Detects product defects directly from live webcam feeds.
*   **Image Upload**: Allows users to upload static images for instant damage analysis.
*   **Dual-Model Architecture**:
    *   **Deep Learning**: Uses a MobileNetV2-based model (via TensorFlow) for high-accuracy detection.
    *   **Lightweight Fallback**: Includes a Random Forest classifier (via Scikit-Learn) for environments where deep learning resources are unavailable.
*   **Smart Fallbacks**: Implements keyword-based detection on filenames for robust demonstration purposes when models are uncertain.

### **2. Intuitive Staff Dashboard**
*   **Visual Interface**: Built with **React** and **Material UI** for a clean, modern experience.
*   **Stats & Analytics**: View total scanned items, damage counts, and stock levels (powered by simulated data for demonstration).
*   **Inventory Details**: capable of listing scanned items with status, confidence scores, and timestamps.

### **3. Backend Automation**
*   **Flask API**: A lightweight Python backend handling image processing and inference requests.
*   **Flexible Integration**: Designed to be easily extended with real database connections (currently uses `db.json` for frontend simulation).

---

## Technology Stack

*   **Frontend**: React.js, Material UI, React Webcam, Axios, React Router, Bootstrap
*   **Backend**: Flask, Python, Flask-CORS
*   **AI/ML**: TensorFlow (MobileNetV2), Scikit-Learn (Random Forest), NumPy, Pillow (PIL)
*   **Data**: JSON (Simulated Database)

---

## Local Setup

### **Prerequisites**
*   Node.js and npm installed.
*   Python 3.8+ installed.

### **1. Clone the repository**

```bash
git clone https://github.com/medipellysowmya/DefektGuard.git
cd DefektGuard
```

### **2. Backend Setup**

Navigate to the backend directory and install the required Python packages.

```bash
cd backend
# Create a virtual environment (optional but recommended)
# python -m venv venv
# source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install flask flask-cors tensorflow scikit-learn pillow numpy joblib

# Run the server
python app.py
```
*The backend server will start on `http://localhost:5000`.*

### **3. Frontend Setup**

Open a new terminal, navigate to the frontend directory, and start the React app.

```bash
cd ../frontend
npm install
npm start
```
*The application will open in your browser at `http://localhost:3000`.*

---

## 🚀 How to Use

1.  **Dashboard**: View the overview of warehouse operations and recent scans.
2.  **Scan Page**: 
    *   Use the **Camera** tab to scan items in real-time.
    *   Use the **Upload** tab to select an image file from your device.
3.  **Analysis**: The system will process the image and display the result: "Damaged" or "Intact" along with a confidence score.

---

## 🎯 Benefits

1.  **Real-Time Damage Detection:** Instant identification of defects during warehouse operations.
2.  **Reduced Manual Workload:** Automates inspections and frees up staff for higher-value tasks.
3.  **Improved Product Quality:** Ensures only non-damaged items are sent to customers.
4.  **Operational Efficiency:** Reduces returns, customer complaints, and loss of inventory.
5.  **Scalability:** Architecture ready for hardware integration and cloud deployment.

---

## Conclusion

DefektGuard offers a smart, scalable, and cost-effective way to solve the real-world problem of product damage in warehouses. By combining AI, automation, and intuitive design, it sets the stage for smarter inventory handling in retail supply chains.

Feel free to contribute, raise issues, or suggest enhancements. Let’s make warehouse operations smarter—together.

## 🖼️ Screenshots

<div align="center">
  <img src="screenshots/image-1.png" width="800" alt="Dashboard View" />
  <p><em>Real-time Dashboard showing stats and recent scans</em></p>
  <br>

  <img src="screenshots/image-2.png" width="800" alt="Scanning Interface" />
  <p><em>Scanning Interface with Camera and Upload options</em></p>
  <br>

  <img src="screenshots/image-3.png" width="800" alt="Damage Detection Result" />
  <p><em>AI detecting a damaged item with high confidence</em></p>
  <br>

  <img src="screenshots/image-4.png" width="800" alt="Intact Item Result" />
  <p><em>AI confirming an item is intact</em></p>
</div>