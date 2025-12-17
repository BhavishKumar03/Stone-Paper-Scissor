import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical
from sklearn.model_selection import train_test_split

data = pd.read_csv("rps_dataset.csv")

X = data[["move1", "move2", "move3"]].values
y = to_categorical(data["next_move"].values, num_classes=3)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = Sequential([
    Dense(16, activation="relu", input_shape=(3,)),
    Dense(16, activation="relu"),
    Dense(3, activation="softmax")
])

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(X_train, y_train, epochs=50, batch_size=16, verbose=1)

loss, acc = model.evaluate(X_test, y_test)
print(f"✅ Model accuracy: {acc*100:.2f}%")

model.save("rps_ann_model.keras")

print("✅ Model saved as rps_ann_model.h5")
