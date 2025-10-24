import random
import math 
import numpy as np
import matplotlib.pyplot as plt

random.seed(42)
np.random.seed(42)

MODELS = {"A_local":{"accuracy":0.70, "latency":0.8,"cost":0.05},
         "B_cloud":{"accuracy":0.85, "latency":2,"cost":0.40},
            "C_hybrid":{"accuracy":0.78, "latency":1.2,"cost":0.15}}

def simulate_model_performance(model_name):
    model = MODELS[model_name]
    
    accuracy = np.clip(np.random.normal(model["accuracy"], 0.05), 0, 1)
    latency = max(0.1,np.random.normal(model["latency"], 0.2)
                  )
    cost  = model["cost"]
    print(f"Model: {model_name}, Accuracy: {accuracy:.2f}, Latency: {latency:.2f}s, Cost: ${cost:.2f}")
    ##return accuracy, latency, cost
