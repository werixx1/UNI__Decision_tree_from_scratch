import os
import glob
import numpy as np
from contextlib import redirect_stdout


## ================== CALCULATING ENTROPY
def calculate_entropy(attributes_count):
    entropy = 0
    decision_attributes_dict = attributes_count[
        -1
    ]  # last list value is decision attribute (label)
    num_of_labels = sum(decision_attributes_dict.values())

    for _, count in decision_attributes_dict.items():
        p = count / num_of_labels  # probability of occurence
        entropy += -p * np.log2(p)
    print(f"Entropy of data = {entropy}")
    return entropy
