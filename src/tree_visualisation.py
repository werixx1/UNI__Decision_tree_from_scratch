from graphviz import Digraph


def draw_tree(tree, output_path):
    graph = Digraph(comment='Decision Tree')

    graph.attr(
        'graph',
        rankdir='TB',
        splines='polyline'
    )

    graph.attr('node', fontname='Caviar Dreams')
    graph.attr('edge', fontname='Consolas Bold')

    node_counter = 0

    def add_node(subtree, parent_id=None, edge_label=None):
        nonlocal node_counter

        node_id = str(node_counter)
        node_counter += 1

        if subtree['type'] == 'leaf':
            graph.node(
                node_id,
                label=f"D: {subtree['class']}",
                shape='ellipse',
                style='filled',
                fillcolor='#FFEB96'
            )
        else:
            attribute = subtree['attribute']

            if attribute.startswith('a'):
                attribute_label = f"Atrybut: {attribute[1:]}"
            else:
                attribute_label = attribute

            graph.node(
                node_id,
                label=attribute_label,
                shape='box',
                style='filled, rounded',
                fillcolor='lightgreen',
                penwidth='2.0'
            )

        if parent_id is not None:
            graph.edge(parent_id, node_id, label=str(edge_label),
                       fontcolor='#66017A', 
                        fontsize='14')

        if subtree['type'] == 'decision':
            for value, child in subtree['children'].items():
                add_node(child, node_id, value)

    add_node(tree)

    graph.render(
        filename=output_path,
        format='png',
        cleanup=True
    )