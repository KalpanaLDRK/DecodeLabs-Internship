# ============================================================
# Import Libraries
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def main():
    print("All libraries imported successfully!")

    # ============================================================
    # Load Dataset
    # ============================================================

    iris = load_iris()

    # ============================================================
    # Convert Dataset into DataFrame
    # ============================================================

    df = pd.DataFrame(iris.data, columns=iris.feature_names)

    df["target"] = iris.target
    df["flower_name"] = df["target"].apply(lambda x: iris.target_names[x])

    # ============================================================
    # Explore Dataset
    # ============================================================

    print("\nFirst 5 rows of the dataset:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nFlower classes:")
    print(iris.target_names)

    # ============================================================
    # Split Data
    # ============================================================

    X = df[iris.feature_names]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    print("\nTraining data shape:")
    print(X_train.shape)

    print("\nTesting data shape:")
    print(X_test.shape)

    # ============================================================
    # Feature Scaling
    # ============================================================

    scaler = StandardScaler()

    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    print("\nFeature scaling completed.")

    # ============================================================
    # Train Model
    # ============================================================

    knn = KNeighborsClassifier(n_neighbors=5)

    knn.fit(X_train_scaled, y_train)

    print("\nKNN model trained successfully.")

    # ============================================================
    # Prediction
    # ============================================================

    y_pred = knn.predict(X_test_scaled)

    print("\nPredicted values:")
    print(y_pred)

    print("\nActual values:")
    print(y_test.values)

    # ============================================================
    # Model Evaluation
    # ============================================================

    accuracy = accuracy_score(y_test, y_pred)

    print("\nModel Accuracy:")
    print(f"{accuracy:.2f}")

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=iris.target_names))

    # ============================================================
    # Compare Different K Values
    # ============================================================

    k_values = range(1, 11)
    accuracies = []

    print("\nAccuracy for different K values:")

    for k in k_values:
        model = KNeighborsClassifier(n_neighbors=k)

        model.fit(X_train_scaled, y_train)

        predictions = model.predict(X_test_scaled)

        k_accuracy = accuracy_score(y_test, predictions)

        accuracies.append(k_accuracy)

        print(f"K = {k}, Accuracy = {k_accuracy:.2f}")

    # ============================================================
    # Sample Prediction
    # ============================================================

    sample = pd.DataFrame(
        [[5.1, 3.5, 1.4, 0.2]],
        columns=iris.feature_names
    )

    sample_scaled = scaler.transform(sample)
    sample_prediction = knn.predict(sample_scaled)

    print("\nSample Prediction:")
    print(f"Input values: {sample.values[0]}")
    print(f"Predicted flower: {iris.target_names[sample_prediction[0]]}")

    # ============================================================
    # Plot Accuracy Graph
    # ============================================================

    plt.figure(figsize=(8, 5))

    plt.plot(k_values, accuracies, marker="o")

    plt.xlabel("K Value")
    plt.ylabel("Accuracy")
    plt.title("KNN Accuracy for Different K Values")

    plt.xticks(k_values)
    plt.grid(True)

    plt.savefig("knn_accuracy_plot.png")
    plt.show()


if __name__ == "__main__":
    main()
