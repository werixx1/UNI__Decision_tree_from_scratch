import numpy as np

np.seterr(divide="ignore")


## =========== LOADING DATA, COUNTING NUM OF CLASS LABELS (AND FEATURES COUNT)
def load_and_prepare_data(file):
    matrix = []
    attributes_count = (
        []
    )  # list of dictionares (each dictionary shows unique values and their count for each feature)
    with open(file) as current_file:
        for line in current_file:
            current_line = line.strip().split(
                ","
            )  # read file line, remove commas, add as a list to matrix
            matrix.append(current_line)

    for col_num in range(len(matrix[0])):  # iterate through matrix columns
        attributes_dict = {}
        column = [row[col_num] for row in matrix]  # get column as a list
        unique_values = set(column)  # get unique values only
        for unique_val in unique_values:
            attributes_dict[unique_val] = column.count(
                unique_val
            )  # unique_value : its count
        attributes_count.append(attributes_dict)

    return matrix, attributes_count
