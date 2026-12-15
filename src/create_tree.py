from src.entropy import calculate_entropy
from src.information_gain import calculate_function_of_information, calculate_gain
from src.gain_ratio import calculate_gain_ratio
from src.utils import count_attributes

## ================== CHOOSING ATTRIBUTE BASED ON MAX GAIN RATIO VALUE
def choose_attribute(gain_ratio_f_dict):
    # Source - https://stackoverflow.com/a/3282871
    # Posted by Mark Rushakoff, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-14, License - CC BY-SA 4.0

    return max(gain_ratio_f_dict.items(), key=lambda x: x[1])


## ================== BUILD DECISION TREE (RECURENCY)
# this shouldve been a class<///3 will be added in future (prolly wont)
def build_tree(matrix, attribute_names=None):

    # initialize attribute names for the root node
    if attribute_names is None:
        attribute_names = [
            f'a{i + 1}' for i in range(len(matrix[0]) - 1)
        ]

    # get names of decision labels
    decision_column = [row[-1] for row in matrix]

    # find the most common decision class (if the algorithm cannot split data further, we pick
    # the most common decision class as a class that will be at the node)
    majority_class = max(set(decision_column), key=decision_column.count)

    # === STOP CONDITION 1: all records belong to the same class (cannot split further)
    if len(set(decision_column)) == 1:
        return {
            'type': 'leaf',
            'class': decision_column[0]
        }

    # STOP CONDITION 2: no attributes left for splitting
    if not attribute_names:
        return {
            'type': 'leaf',
            'class': majority_class
        }

    # recalculate statistics for current subset intide of node
    attributes_count = calculate_attributes_count(matrix)

    entropy = calculate_entropy(attributes_count)

    result = count_attributes(matrix, attributes_count)

    info_f_dict, mnozniki_dict = calculate_function_of_information(
        attributes_count, result
    )

    gain_f_dict = calculate_gain(entropy, info_f_dict)

    gain_ratio_f_dict = calculate_gain_ratio(
        gain_f_dict, mnozniki_dict
    )

    # find the best attribute
    picked_attribute = choose_attribute(gain_ratio_f_dict)

    best_attribute_num = picked_attribute[0]
    best_gain_ratio = picked_attribute[1]

    # !!!! from project description !!!!
    # === STOP CONDITION 3: max(GainRatio) == 0
    if best_gain_ratio <= 1e-12: # 0.000000000001
        return {
            'type': 'leaf',
            'class': majority_class
        }

    # convert attribute number to zero-based column index
    best_attribute_index = best_attribute_num - 1

    best_attribute_name = attribute_names[best_attribute_index]

    # create decision node
    tree_node = {
        'type': 'decision',
        'attribute': best_attribute_name,
        'gain_ratio': best_gain_ratio,
        'children': {}
    }

    # get all possible values of the selected attribute
    attribute_values = set(
        row[best_attribute_index] for row in matrix
    )

    # create child nodes recursively
    for value in attribute_values:

        # select only records belonging to this branch!!
        child_matrix = [
            [
                item for index, item in enumerate(row)
                if index != best_attribute_index
            ]
            for row in matrix
            if row[best_attribute_index] == value
        ]

        # remove the already used attribute (wont be counted in splitting)
        child_attribute_names = [
            name for index, name in enumerate(attribute_names)
            if index != best_attribute_index
        ]

        # !! recursive call
        tree_node['children'][value] = build_tree(
            child_matrix,
            child_attribute_names
        )

    return tree_node

def calculate_attributes_count(matrix):
    attributes_count = []

    for col_num in range(len(matrix[0])):
        attributes_dict = {}
        column = [row[col_num] for row in matrix]

        unique_values = set(column)

        for unique_val in unique_values:
            attributes_dict[unique_val] = column.count(unique_val)

        attributes_count.append(attributes_dict)

    return attributes_count

