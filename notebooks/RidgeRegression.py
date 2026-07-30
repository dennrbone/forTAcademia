import numpy as np

class RidgeRegressionL2:

    def __init__(self, alpha = 0.01, learning_rate = 0.01, n_epochs = 100):
        self.alpha = alpha
        self.learning_rate = learning_rate
        self.n_epochs = n_epochs
        self.loss_history = []

    def initialize_weights(self, n_features):
        self.weights = np.zeros(n_features)
        self.bias = 0.0

    def compute_loss(self, X, y):
        y_pred = np.dot(X, self.weights) + self.bias
        MSE = (y - y_pred)**2 / y.shape[0]
        l2 = self.alpha * np.sum(self.weights ** 2)
        return MSE + l2
    
    def SGD(self, x_i, y_i):
        y_pred = np.dot(x_i, self.weights) + self.bias
        error = y_pred - y_i

        dw = 2 * error * x_i + 2 * self.alpha * self.weights
        db = 2 * error

        return dw, db

    def fit(self, X, y):
        X = np.array(X)
        y = np.array(y)
        
        self.initialize_weights(X.shape[1])

        for epoch in range(self.n_epochs):

            indices = np.random.permutation(X.shape[0])
            X_shuffled = X[indices]
            y_shuffled = y[indices]

            for i in range(X.shape[0]):
                x_i = X_shuffled[i]
                y_i = y_shuffled[i]
                dw, db = self.SGD(x_i, y_i)

                self.weights -= self.learning_rate * dw
                self.bias -= self.learning_rate * db
            
            loss = self.compute_loss(X, y)
            self.loss_history.append(loss)
        
        return self
    
    def predict(self, X):
        return np.dot(X, self.weights) + self.bias

    