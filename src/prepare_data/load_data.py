import os
import glob

'''
W pierwszej kolejności konieczne jest odpowiednie wczytanie danych. 
Zakładamy, że dane do analizy będą zapisane w postaci pliku tekstowego, przykładowo jak dane z plików ZIP:
http://www.jkozak.pl/przedmioty-ue/systemy-uczace-sie/

Następnie należy wykonać obliczenia statystyczne dotyczące wyznaczenia liczby
możliwych wartości każdego atrybutu i jednocześnie liczby wystąpień przypadków z taką wartością. 
Początkowo jest to potrzebne tylko dla atrybutu decyzyjnego, ale w przyszłości przyda się to dla 
wszystkich atrybutów, stąd proszę o zachowanie uniwersalnego rozwiązania.
'''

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

# function just to see if load_and_prepare_data works
def load_and_print_data(data_path, file_format='txt'):
    os.chdir(data_path)
    files_list = glob.glob('*.{}'.format(file_format)) # load all files from a path that are a certain format
    for file in files_list:
        print(f'File name: {file}')
        matrix, attributes_count = load_and_prepare_data(file)
        print('Features matrix:')
        for line in matrix:
             print(line)
        print('Unique values count (for each feature):')
        print(attributes_count)
        print('='*50)

    return

file_format='txt'
data_path = '../../data/temp_test'
load_and_print_data(data_path, file_format)



