## ================== A WAY OF VISUALISING THE TREE
def print_tree(tree, prefix="", is_last=True, branch_label=""):
    connector = "└── " if is_last else "├── "

    if tree["type"] == "leaf":
        print(prefix + connector + f"{branch_label} -> {tree['class']}")
        return

    attribute = tree["attribute"]
    gain_ratio = float(tree["gain_ratio"])

    if branch_label:
        print(
            prefix
            + connector
            + f"{branch_label} -> {attribute} (Gain Ratio = {gain_ratio:.3f})"
        )
    else:
        print(f"{attribute} (Gain Ratio = {gain_ratio:.3f})")

    children = list(tree["children"].items())

    child_prefix = prefix + ("    " if is_last else "│   ")

    for index, (value, child) in enumerate(children):
        is_last_child = index == len(children) - 1
        print_tree(
            child, prefix=child_prefix, is_last=is_last_child, branch_label=value
        )
