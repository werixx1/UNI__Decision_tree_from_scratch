## ================== WHYYYY DID I MAKE THIS FUNCTION?????
def count_attributes(matrix, attributes_count):
    result = {}
    columns_count = len(matrix[0]) - 1
    keys_names = list(attributes_count[-1].keys())

    for col in range(columns_count):
        result[col] = {}

        for row in matrix:
            value = row[col]

            if value not in result[col]:
                result[col][value] = {
                    key: 0 for key in keys_names
                }

            result[col][value][row[columns_count]] += 1

    return result

## ================== CHOOSING ATTRIBUTE BASED ON MAX GAIN RATIO VALUE
def choose_attribute(gain_ratio_f_dict):
    # Source - https://stackoverflow.com/a/3282871
    # Posted by Mark Rushakoff, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-14, License - CC BY-SA 4.0

    return max(gain_ratio_f_dict.items(), key=lambda x: x[1]) 