from sklearn.ensemble import IsolationForest
import numpy as np

def detect_anomalies(latencies):
    model = IsolationForest(contamination=0.1)
    latencies = np.array(latencies).reshape(-1, 1)
    model.fit(latencies)
    return model.predict(latencies)