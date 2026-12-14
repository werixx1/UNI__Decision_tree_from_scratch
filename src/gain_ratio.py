import numpy as np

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