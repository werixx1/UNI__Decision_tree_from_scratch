import os
import glob
from contextlib import redirect_stdout
from src.data_loader import load_and_prepare_data
from src.create_tree import build_tree
from src.tree_visualisation import draw_tree
from src.print_tree import print_tree


## ================== RUNNING ALGORITHM ON TEST DATA
def load_and_print_data(data_path, file_format=["txt"]):
    #print(data_path)
    os.chdir(data_path)
    files_list = glob.glob(("*"))
    # glob.glob('*.{}'.format(['txt'])) + glob.glob('*.{}'.format(['data']))
    runner_dir = os.path.dirname(os.path.abspath(__file__))
    log_dir = os.path.join(runner_dir, "..", "results/log_files")
    image_visualisation_dir = os.path.join(
        runner_dir, "..", "results/image_visualisation"
    )
    text_viualisation_dir = os.path.join(runner_dir, "..", "results/text_visualisation")

    for file in files_list:
        # log_file = os.path.splitext(file)[0] + '_log.txt'

        log_file = os.path.join(log_dir, os.path.splitext(file)[0] + "_log.txt")
        visualisation_image_file = os.path.join(
            image_visualisation_dir, os.path.splitext(file)[0] + "_visualisation"
        )
        visualisation_text_file = os.path.join(
            text_viualisation_dir, os.path.splitext(file)[0] + "_visualisation.txt"
        )

        with open(log_file, "w", encoding="utf-8") as log:
            with redirect_stdout(log):

                print(f"File name: {file}")

                matrix, attributes_count = load_and_prepare_data(file)
                # entropy = calculate_entropy(attributes_count)

                # result = count_attributes(matrix, attributes_count)

                # info_f_dict, mnozniki_dict = calculate_function_of_information(
                #     attributes_count, result
                # )

                # gain_f_dict = calculate_gain(entropy, info_f_dict)

                # gain_ratio_f_dict = calculate_gain_ratio(gain_f_dict, mnozniki_dict)

                # picked_attribute = choose_attribute(gain_ratio_f_dict)

                # print(
                #     f"Choosed attribute {picked_attribute[0]}, "
                #     f"because of highest gain ratio: {picked_attribute[1]}"
                # )
                tree = build_tree(matrix)
                draw_tree(tree, visualisation_image_file)

        with open(visualisation_text_file, "w", encoding="utf-8") as tree_file:
            with redirect_stdout(tree_file):
                print_tree(tree)

        print(f"Log saved: {log_file}")
