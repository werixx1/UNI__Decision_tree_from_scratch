## ================== GET UNIQUE LABELS FOR EACH ATTRIBUTE
def count_attributes(matrix, attributes_count):
    result = {}
    columns_count = len(matrix[0]) - 1
    keys_names = list(attributes_count[-1].keys())

    for col in range(columns_count):
        result[col] = {}

        for row in matrix:
            value = row[col]

            if value not in result[col]:
                result[col][value] = {key: 0 for key in keys_names}

            result[col][value][row[columns_count]] += 1

    return result
