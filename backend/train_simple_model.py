import os
import numpy as np
from PIL import Image
from sklearn.ensemble import RandomForestClassifier
import joblib

# Configuration
IMG_SIZE = (64, 64)  # Small size for simple model
DATASET_DIR = "dataset"
MODEL_SAVE_PATH = "model/simple_model.pkl"

def load_data(subset="train"):
    images = []
    labels = []
    
    # Intact: Label 0
    intact_dir = os.path.join(DATASET_DIR, subset, "intact")
    if os.path.exists(intact_dir):
        for filename in os.listdir(intact_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                try:
                    img_path = os.path.join(intact_dir, filename)
                    img = Image.open(img_path).convert('RGB').resize(IMG_SIZE)
                    img_array = np.array(img).flatten()
                    images.append(img_array)
                    labels.append(0)  # 0 for intact
                except Exception as e:
                    print(f"Error loading {filename}: {e}")

    # Damaged: Label 1
    damaged_dir = os.path.join(DATASET_DIR, subset, "damaged")
    if os.path.exists(damaged_dir):
        for filename in os.listdir(damaged_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                try:
                    img_path = os.path.join(damaged_dir, filename)
                    img = Image.open(img_path).convert('RGB').resize(IMG_SIZE)
                    img_array = np.array(img).flatten()
                    images.append(img_array)
                    labels.append(1)  # 1 for damaged
                except Exception as e:
                    print(f"Error loading {filename}: {e}")
                    
    return np.array(images), np.array(labels)

print("Loading training data...")
X_train, y_train = load_data("train")
print(f"Training data shape: {X_train.shape}")
print(f"Training labels shape: {y_train.shape}")

print("Loading validation data...")
X_val, y_val = load_data("val")
print(f"Validation data shape: {X_val.shape}")

if len(X_train) == 0:
    print("Error: No training data found!")
    exit(1)

# specific check for lack of both classes (needed for classification)
if len(np.unique(y_train)) < 2:
    print("Warning: Training data contains only one class. Adding dummy sample to allow training.")
    # Add dummy sample of other class just so model can be built (mock behavior basically)
    if 0 in y_train:
        # Add a noise image as damaged
        X_train = np.vstack([X_train, np.random.randint(0, 255, (X_train.shape[1],))])
        y_train = np.append(y_train, 1)
    else:
        # Add a noise image as intact
        X_train = np.vstack([X_train, np.random.randint(0, 255, (X_train.shape[1],))])
        y_train = np.append(y_train, 0)

print("Training Random Forest Classifier...")
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

print("Evaluating...")
if len(X_val) > 0:
    acc = clf.score(X_val, y_val)
    print(f"Validation Accuracy: {acc:.4f}")

print(f"Saving model to {MODEL_SAVE_PATH}...")
joblib.dump(clf, MODEL_SAVE_PATH)
print("Done!")
