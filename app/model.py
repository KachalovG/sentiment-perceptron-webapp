import numpy as np


class Perceptron:
    def __init__(self, eta=0.1, n_iter=10, random_state=42):
        self.eta = eta
        self.n_iter = n_iter
        self.random_state = random_state
        
    def fit(self, X, y):
        rgen = np.random.RandomState(self.random_state)
        self.w_ = rgen.normal(loc=0.0, scale=0.01, size=X.shape[1])
        self.b_ = 0.0
        self.errors_ = []
        for _ in range(self.n_iter):
            errors = 0
            for xi, target in zip(X, y):
                update = self.eta * (target - self.predict(xi))
                self.w_ += update * xi
                self.b_ += update
                errors += int(update != 0.0)
            self.errors_.append(errors)
        return self

    def net_input(self, X):
        return np.dot(X, self.w_) + self.b_

    def predict(self, X):
        return np.where(self.net_input(X) >= 0.0, 1, 0)


# -------------------------------
# Данные
# -------------------------------

reviews = np.array([
    "good movie", "great film", "excellent acting", "amazing story",
    "wonderful experience", "best movie ever", "I love this film",
    "fantastic plot", "brilliant acting", "perfect story",
    "beautiful movie", "awesome film", "superb acting",
    "enjoyable movie", "very good film", "really great story",
    "amazing acting", "loved this movie", "best acting ever",
    "excellent plot", "wonderful acting", "great experience",
    "perfect film", "awesome story", "fantastic movie",

    "bad movie", "terrible film", "awful acting", "boring story",
    "worst movie ever", "I hate this film", "disappointing plot",
    "poor acting", "dull movie", "stupid story", "weak acting",
    "messy plot", "horrible film", "very bad movie",
    "really boring film", "worst acting ever", "terrible story",
    "awful movie", "disappointing film", "poor plot",
    "dull acting", "stupid movie", "weak story",
    "messy acting", "horrible movie"
])

y = np.array([1]*25 + [0]*25)

vocab = [
    "good","great","excellent","amazing","wonderful","best","love",
    "fantastic","brilliant","perfect","beautiful","awesome","superb",
    "enjoyable","loved",
    "bad","terrible","awful","boring","worst","hate","disappointing",
    "poor","dull","stupid","weak","messy","horrible"
]


def text_to_vector(text):
    text = text.lower()
    return np.array([1 if word in text else 0 for word in vocab])


# -------------------------------
# Обучение модели при старте
# -------------------------------

def load_model():
    X = np.array([text_to_vector(review) for review in reviews])
    model = Perceptron()
    model.fit(X, y)
    return model