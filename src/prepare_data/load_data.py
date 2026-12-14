import os
import glob
import numpy as np
from contextlib import redirect_stdout
'''
W pierwszej kolejności konieczne jest odpowiednie wczytanie danych. 
Zakładamy, że dane do analizy będą zapisane w postaci pliku tekstowego, przykładowo jak dane z plików ZIP:
http://www.jkozak.pl/przedmioty-ue/systemy-uczace-sie/

Następnie należy wykonać obliczenia statystyczne dotyczące wyznaczenia liczby
możliwych wartości każdego atrybutu i jednocześnie liczby wystąpień przypadków z taką wartością. 
Początkowo jest to potrzebne tylko dla atrybutu decyzyjnego, ale w przyszłości przyda się to dla 
wszystkich atrybutów, stąd proszę o zachowanie uniwersalnego rozwiązania.
'''

# Source - https://stackoverflow.com/a/29950752
# Posted by dddsnn, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-02, License - CC BY-SA 4.0

np.seterr(divide='ignore')

## =========== LOADING DATA, COUNTING NUM OF CLASS LABELS (AND FEATURES COUNT)

def load_and_prepare_data(file):
        matrix = [] 
        attributes_count = [] # list of dictionares (each dictionary shows unique values and their count for each feature)
        with open(file) as current_file:
            for line in current_file:
                current_line = line.strip().split(',') # read file line, remove commas, add as a list to matrix
                matrix.append(current_line)

        for col_num in range(len(matrix[0])): # iterate through matrix columns
            attributes_dict = {}
            column = [row[col_num] for row in matrix] # get column as a list
            unique_values = set(column) # get unique values only
            for unique_val in unique_values: 
                 attributes_dict[unique_val] = column.count(unique_val) # unique_value : its count
            attributes_count.append(attributes_dict)
            
        return matrix, attributes_count


#matrix, attributes_count = load_and_prepare_data('../../data/temp_test/gielda.txt')

## ================== CALCULATING ENTROPY
def calculate_entropy(attributes_count):
    entropy = 0
    decision_attributes_dict = attributes_count[-1] # last list value is decision attribute (label)
    num_of_labels = sum(decision_attributes_dict.values()) # numbers of 

    for _, count in decision_attributes_dict.items():
         p = count / num_of_labels # probability of occurence
         entropy += -p * np.log2(p) # this fakass formula
    print(f'Entropia zbioru = {entropy}')
    return entropy



## ================= CALCULATING INFORMATION FUNCTION(or whatever it is called)

# turn into function
# result = {}
# columns_count = len(matrix[0]) - 1
# keys_names = list(attributes_count[-1].keys())

# for col in range(columns_count):
#     for row in matrix:
#         value = row[col]

#         if value not in result:

#             result[value] = {key: 0 for key in keys_names}

#         result[value][row[columns_count]] += 1


# move into utils and rename into sth that makes sense because tbh i really dont remember what ts does just that
# its important fucksksc
# def count_attributes(matrix, attributes_count):
#     result = {}
#     columns_count = len(matrix[0]) - 1
#     keys_names = list(attributes_count[-1].keys())

#     for col in range(columns_count):
#         for row in matrix:
#             value = row[col]

#             if value not in result:
#                 result[value] = {key: 0 for key in keys_names}

#             result[value][row[columns_count]] += 1

#     return result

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


def calculate_function_of_information(attributes_count_list, class_labels_count_dict):
    # i am actually a genius for coming up with this (inverted impostor syndrome)
    info_f_dict = {}
    mnozniki_dict = {}
    attributes_count_list = attributes_count_list[:-1] # skip decision attribute

    for i, attribute_dict in enumerate(attributes_count_list):
        previous_slice_num = 0

        att_num = i + 1
        #print(f'Attribute {att_num}')

        number_of_possible_values = len(attribute_dict)
        end_slice = previous_slice_num + number_of_possible_values
        #num_of_labels = sum(attributes_count_list[0].values())
        num_of_labels = sum(attribute_dict.values())

        dictionary_slice = dict(
            list(attribute_dict.items())[previous_slice_num:end_slice]
        )

        previous_slice_num = end_slice
        info_curr_att = 0

        list_of_mnozniki = [] # someday these variables will be renamed promise
        for attribute_name, count in dictionary_slice.items(): ## HERE DIVIDE ALSO BY WHICH ATTRIBUTES ARE IN CERTAIN COLUMNS!!

                mnoznik = count / num_of_labels
                list_of_mnozniki.append(mnoznik)
                #print(f'{count} / {num_of_labels}')
                classes_count_for_attribute = class_labels_count_dict[i][attribute_name]
                #classes_count_for_attribute = class_labels_count_dict[attribute_name] 
                # ^^^ will return dictionary class name: count
                max_occurences_of_class_for_attribute = sum(
                     classes_count_for_attribute.values()
                     )
                entropy_for_attribute = 0
                for _, count in classes_count_for_attribute.items():
                    p = count / max_occurences_of_class_for_attribute 
                    if p > 0:
                         entropy_for_attribute += -p * np.log2(p)
                    #print(f'{count} / {max_occurences_of_class_for_attribute}')
                    
                info_for_one_att_name = mnoznik * entropy_for_attribute   
                info_curr_att += info_for_one_att_name
        print(f'Info(a{att_num}, T) = {info_curr_att}')
        #print(f'Info: {info_curr_att}')
        info_f_dict[att_num] = info_curr_att
        mnozniki_dict[att_num] = list_of_mnozniki

        
    return info_f_dict, mnozniki_dict


def calculate_gain(entropy, info_f_dict):
    gain_f_dict = {}
    for attribute_num, info in info_f_dict.items():
        gain = entropy - info
        print(f'Gain (a{attribute_num}, T) = {gain}')
        gain_f_dict[attribute_num] = gain

    return gain_f_dict
 
def calculate_gain_ratio(gain_f_dict, mnozniki_dict):
     gain_ratio_f_dict = {}

     for att_name, gain in gain_f_dict.items():
          entropy_for_attribute = 0
          for mnoznik_att_name, mnoznik_list in mnozniki_dict.items():
               if mnoznik_att_name == att_name:
                for mnoznik in mnoznik_list:
                        if mnoznik > 0:
                            entropy_for_attribute += -mnoznik * np.log2(mnoznik)
                        else:
                            gain_ratio = 0
          print(f'SplitInfo(a{att_name}, T) = {entropy_for_attribute}')
          gain_ratio = gain / entropy_for_attribute
          print(f'GainRatio(a{att_name}, T) = {gain_ratio}')
          gain_ratio_f_dict[att_name] = gain_ratio
     return gain_ratio_f_dict


def choose_attribute(gain_ratio_f_dict):
    # Source - https://stackoverflow.com/a/3282871
    # Posted by Mark Rushakoff, modified by community. See post 'Timeline' for change history
    # Retrieved 2026-12-14, License - CC BY-SA 4.0

    return max(gain_ratio_f_dict.items(), key=lambda x: x[1]) 

## ================== TESTING
def load_and_print_data(data_path, file_format=['txt']):
    os.chdir(data_path)
    files_list = glob.glob(('*'))
    #glob.glob('*.{}'.format(['txt'])) + glob.glob('*.{}'.format(['data']))
    log_dir = '../log_files'
    for file in files_list:
        #log_file = os.path.splitext(file)[0] + '_log.txt'

        log_file = os.path.join(
            log_dir,
            os.path.splitext(file)[0] + '_log.txt'
        )

        with open(log_file, 'w', encoding='utf-8') as log:
            with redirect_stdout(log):

                print(f'File name: {file}')

                matrix, attributes_count = load_and_prepare_data(file)
                entropy = calculate_entropy(attributes_count)

                result = count_attributes(matrix, attributes_count)

                info_f_dict, mnozniki_dict = calculate_function_of_information(
                    attributes_count, result
                )

                gain_f_dict = calculate_gain(entropy, info_f_dict)

                gain_ratio_f_dict = calculate_gain_ratio(
                    gain_f_dict, mnozniki_dict
                )

                picked_attribute = choose_attribute(gain_ratio_f_dict)

                print(
                    f'Choosed attribute {picked_attribute[0]}, '
                    f'because of highest gain ratio: {picked_attribute[1]}'
                )

        print(f'Log saved: {log_file}')

        # print(f'File name: {file}')
        # matrix, attributes_count = load_and_prepare_data(file)
        # entropy = calculate_entropy(attributes_count)
        # result = count_attributes(matrix, attributes_count)
        # info_f_dict, mnozniki_dict = calculate_function_of_information(attributes_count, result)
        # gain_f_dict = calculate_gain(entropy, info_f_dict)    
        # gain_ratio_f_dict = calculate_gain_ratio(gain_f_dict, mnozniki_dict)
        # picked_attribute = choose_attribute(gain_ratio_f_dict)
        # print(f'Choosed attribute {picked_attribute[0]}, because of highest gain ratio: {picked_attribute[1]}')
        # print('='*50)

        
file_format='txt'
data_path = '../../data/temp_test'
load_and_print_data(data_path, file_format)
               
