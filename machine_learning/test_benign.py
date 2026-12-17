
import joblib
import pandas as pd
from sklearn.datasets import load_breast_cancer

# Load dataset and trained model
data = load_breast_cancer()
model = joblib.load('machine_learning/breast_cancer_model.pkl')

# Select the same 10 features used during training
features = [
    'mean radius',
    'mean texture',
    'mean perimeter',
    'mean area',
    'mean smoothness',
    'mean compactness',
    'mean concavity',
    'mean concave points',
    'mean symmetry',
    'mean fractal dimension'
]

X = pd.DataFrame(data.data, columns=data.feature_names)[features]

# Find a benign sample correctly classified by the model
for i in range(len(X)):
    if data.target[i] == 1 and model.predict(X.iloc[[i]])[0] == 1:
        print("Verified Benign test values:")
        for name, value in X.iloc[i].items():
            print(f"{name}: {value}")
        print("\nModel prediction: Benign")
        break
