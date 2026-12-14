import os
import glob
from contextlib import redirect_stdout
from src.data_loader import load_and_prepare_data
from src.utils import count_attributes
from src.entropy import calculate_entropy
from src.information_gain import calculate_function_of_information, calculate_gain
from src.gain_ratio import calculate_gain_ratio
from src.utils import choose_attribute

## ================== RUNNING ALGORITHM ON TEST DATA 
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