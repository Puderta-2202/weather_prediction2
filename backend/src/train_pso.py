import numpy as np
import pandas as pd
import os
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import MinMaxScaler

# ===============================
# PATH
# ===============================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")
MODEL_DIR = os.path.join(BASE_DIR, "model")

os.makedirs(MODEL_DIR, exist_ok=True)

# ===============================
# LOAD DATA
# ===============================
train_df = pd.read_csv(os.path.join(DATASET_DIR, "train.csv"))
test_df  = pd.read_csv(os.path.join(DATASET_DIR, "test.csv"))

X_train = train_df[["TAVG", "RH", "WS"]].values
y_train = train_df["RR"].values.reshape(-1, 1)

X_test  = test_df[["TAVG", "RH", "WS"]].values
y_test  = test_df["RR"].values.reshape(-1, 1)

# ===============================
# SCALING
# ===============================
scaler_X = MinMaxScaler()
scaler_y = MinMaxScaler()

X_train = scaler_X.fit_transform(X_train)
X_test  = scaler_X.transform(X_test)

y_train = scaler_y.fit_transform(y_train)
y_test  = scaler_y.transform(y_test)

# ===============================
# NN STRUCTURE
# ===============================
n_input = 3
n_hidden = 6
n_output = 1

def relu(x):
    return np.maximum(0, x)

def forward_nn(X, weights):
    idx = 0
    W1 = weights[idx:idx+n_input*n_hidden].reshape(n_input, n_hidden)
    idx += n_input*n_hidden
    b1 = weights[idx:idx+n_hidden]
    idx += n_hidden
    W2 = weights[idx:idx+n_hidden*n_output].reshape(n_hidden, n_output)
    idx += n_hidden*n_output
    b2 = weights[idx:idx+n_output]

    hidden = relu(np.dot(X, W1) + b1)
    output = np.dot(hidden, W2) + b2
    return output

# ===============================
# FITNESS FUNCTION (RMSE)
# ===============================
def fitness(weights):
    y_pred = forward_nn(X_train, weights)
    return np.sqrt(mean_squared_error(y_train, y_pred))

# ===============================
# PSO PARAMETERS
# ===============================
n_particles = 30
n_iterations = 50
dim = n_input*n_hidden + n_hidden + n_hidden*n_output + n_output

w = 0.7
c1 = 1.5
c2 = 1.5

# ===============================
# PSO INITIALIZATION
# ===============================
particles = np.random.uniform(-1, 1, (n_particles, dim))
velocities = np.zeros((n_particles, dim))

pbest = particles.copy()
pbest_scores = np.array([fitness(p) for p in particles])

gbest_idx = np.argmin(pbest_scores)
gbest = pbest[gbest_idx].copy()
gbest_score = pbest_scores[gbest_idx]

# ===============================
# PSO LOOP
# ===============================
for it in range(n_iterations):
    for i in range(n_particles):
        r1, r2 = np.random.rand(), np.random.rand()
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - particles[i])
            + c2 * r2 * (gbest - particles[i])
        )
        particles[i] += velocities[i]

        score = fitness(particles[i])

        if score < pbest_scores[i]:
            pbest[i] = particles[i]
            pbest_scores[i] = score

            if score < gbest_score:
                gbest = particles[i]
                gbest_score = score

    print(f"Iterasi {it+1}/{n_iterations} - RMSE: {gbest_score:.4f}")

# ===============================
# SAVE MODEL
# ===============================
np.save(os.path.join(MODEL_DIR, "pso_nn_weights.npy"), gbest)

# ===============================
# EVALUATION
# ===============================
y_pred_scaled = forward_nn(X_test, gbest)
y_pred = scaler_y.inverse_transform(y_pred_scaled)
y_true = scaler_y.inverse_transform(y_test)

rmse = np.sqrt(mean_squared_error(y_true, y_pred))
mae  = mean_absolute_error(y_true, y_pred)

print("\n✅ PSO-NN Evaluation")
print("RMSE:", rmse)
print("MAE :", mae)
print("💾 Model PSO-NN disimpan")
# ===============================
# SIMPAN PREDIKSI PSO-NN
# ===============================
np.save(os.path.join(BASE_DIR, "model", "pred_pso.npy"), y_pred)

print("📦 Prediksi PSO-NN disimpan")
