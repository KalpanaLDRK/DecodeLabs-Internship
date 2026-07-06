# Iris Flower Classification using KNN

This project builds a simple supervised machine learning classification model using the Iris dataset. It uses the K-Nearest Neighbors (KNN) algorithm to classify iris flowers into three species based on sepal and petal measurements.

## Project Overview

The goal of this project is to demonstrate the basic machine learning workflow:

- Load and understand a dataset
- Split data into training and testing sets
- Scale feature values
- Train a classification model
- Evaluate model performance
- Compare accuracy for different K values
- Visualize model accuracy using a graph

## Dataset

This project uses the built-in Iris dataset from scikit-learn, so no separate dataset file is required.

The dataset contains three flower classes:

- Setosa
- Versicolor
- Virginica

Each sample includes four features:

- Sepal length
- Sepal width
- Petal length
- Petal width

## Technologies Used

- Python
- pandas
- NumPy
- Matplotlib
- scikit-learn

## How to Run the Project

1. Clone this repository or download the project files.

2. Install the required Python libraries:

```bash
pip install -r requirements.txt
```

3. Run the Python script:

```bash
python iris_classification_knn.py
```

## Expected Output

The program will display:

- First five rows of the dataset
- Dataset shape
- Flower classes
- Training and testing data shapes
- Predicted and actual values
- Model accuracy
- Confusion matrix
- Classification report
- Accuracy comparison for K values from 1 to 10
- A line graph showing KNN accuracy for different K values

## Model Used

The project uses the K-Nearest Neighbors classifier with n_neighbors=5 as the main model. It also tests K values from 1 to 10 to compare accuracy.

## Project Structure

```text
Task-2-KalpanaLiyanage/
|-- iris_classification_knn.py
|-- README.md
|-- requirements.txt
`-- .gitignore
```

## Conclusion

This project shows how a basic classification model can be trained and evaluated using supervised learning. It is a beginner-friendly example of data handling, model training, prediction, and performance evaluation.
