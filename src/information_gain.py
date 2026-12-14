import numpy as np

## ================== CALCULATING INFORMATION
def calculate_function_of_information(attributes_count_list, class_labels_count_dict):
    info_f_dict = {}
    mnozniki_dict = {}
    attributes_count_list = attributes_count_list[:-1] # skip decision attribute

    for i, attribute_dict in enumerate(attributes_count_list):
        previous_slice_num = 0

        att_num = i + 1

        number_of_possible_values = len(attribute_dict)
        end_slice = previous_slice_num + number_of_possible_values
        num_of_labels = sum(attribute_dict.values())

        dictionary_slice = dict(
            list(attribute_dict.items())[previous_slice_num:end_slice]
        )

        previous_slice_num = end_slice
        info_curr_att = 0

        list_of_mnozniki = [] 
        for attribute_name, count in dictionary_slice.items(): 
                mnoznik = count / num_of_labels
                list_of_mnozniki.append(mnoznik)

                classes_count_for_attribute = class_labels_count_dict[i][attribute_name]
                # ^^^ will return dictionary class name: count
                max_occurences_of_class_for_attribute = sum(
                     classes_count_for_attribute.values()
                     )
                entropy_for_attribute = 0
                for _, count in classes_count_for_attribute.items():
                    p = count / max_occurences_of_class_for_attribute 
                    if p > 0:
                         entropy_for_attribute += -p * np.log2(p)
                    
                info_for_one_att_name = mnoznik * entropy_for_attribute   
                info_curr_att += info_for_one_att_name
        print(f'Info(a{att_num}, T) = {info_curr_att}')
        info_f_dict[att_num] = info_curr_att
        mnozniki_dict[att_num] = list_of_mnozniki
    
    return info_f_dict, mnozniki_dict

## ================== CALCULATING GAIN
def calculate_gain(entropy, info_f_dict):
    gain_f_dict = {}
    for attribute_num, info in info_f_dict.items():
        gain = entropy - info
        print(f'Gain (a{attribute_num}, T) = {gain}')
        gain_f_dict[attribute_num] = gain

    return gain_f_dict