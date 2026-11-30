import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


data = pd.read_csv("products.csv")
features = data[["feature1", "feature2", "feature3"]]
labels = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    features,
    labels,
    test_size=0.2,
    random_state=42,
)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)
print(f"Accuracy: {accuracy}")


def recommend(product_features):
    product_array = np.asarray(product_features).reshape(1, -1)
    product_data = pd.DataFrame(product_array, columns=features.columns)
    return model.predict(product_data)[0]


example_recommendation = recommend([1.0, 2.0, 3.0])
print(f"Recommended label: {example_recommendation}")