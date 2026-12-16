<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Graphviz](https://img.shields.io/badge/Graphviz-009688?style=for-the-badge&logo=fastapi&logoColor=white)

</div>

# UNI__Decision_tree_from_scratch

Uni ML course project, simple python implementation of decision tree algorithm as a means of data representation. 

> Compsci course: Fourth year, first semester

The program builds a decision tree using the C4.5 algorithm. It analyzes the dataset by calculating entropy, information gain, and gain ratio to select the best attribute for each split. The process continues recursively until the data is classified or no useful split is possible. The final tree is displayed as a text structure and a graph visualization, while execution details (statistics for each attribute) are saved to log files.
- no external libraries used, exept for numpy to calculate log and graphviz for tree visualisation

## Features
- Entropy calculation, information gain calculation, gain ratio calculation.
- Automatic selection of the best splitting attribute.
- Recursive decision tree construction (with stop conditions).
- Creation of decision leaves representing class labels.
- Majority class prediction when no further split is possible.
- Removal of used attributes from subsequent subsets.
- Saving algorithm execution logs to text files (results for each split and its attribute gain ratio).
- Generating a text-based representation of the decision tree.
- Visualizing the decision tree using Graphviz (PNG).

## Examples of results

testowaTabDec.txt |  test.txt
:-------------------------:|:-------------------------:
![obraz](results/image_visualisation/testowaTabDec_visualisation.png)  |  ![obraz](results/image_visualisation/test_visualisation.png) 


--- 

## Installation

1.  Clone the repository:
    
    ```
    git clone https://github.com/werixx1/UNI__Decision_tree_from_scratch.git>
    cd <project-directory>
    ```
    
2.  Create virtual enviroment:
    
    ```
    python3 -m venv venv
    source venv/bin/activate
    ```
    
3.  Download required packages:
    
    ```
    pip install -r requirements.txt
    ```       
## Usage

1. Add your data into 'data' directory (or create your own directory and specify its path in main.py (data_path variable)).
> The program assumes that the values are separated by commas and last column is the decision class.

2. Run the application:

```
python3 main.py
```

## Project Structure

```
project/
├── src/              # Application source code
├── data/             # Stored datasets
├── results/          # Results - logs, txt tree, images
│   └── images_visualisation/             
│   └── log_files/             
│   └── text_visualisation/             
├── main.py           
├── .gitignore
├── requirements.txt
└── README.md
```
## License

This project is distributed under the MIT license.
