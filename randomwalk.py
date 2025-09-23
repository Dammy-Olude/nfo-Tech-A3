#Dammy Olude 100888626
import networkx as nx
import matplotlib.pyplot as plt
import random


def RandomWalkDest(graph, root, dest):
    """
    Performs a Random Walk on the graph from the root to the dest node.
    Returns the list of the nodes in the order they were visited and a
    graph to visualize it
    Each run should return a different path.
    """
    #Your code here
    # Validate inputs: both root and dest must exist in the graph
    if root not in graph or dest not in graph:
        raise ValueError("Both 'root' and 'dest' must be nodes in the graph.")
    current =root     # Start the walk at the root node
    path = [current] # this keeps tracks of the sequence of visited nodes (path)
    while current != dest: #this allows it to continue walking until we reach the destination (or hit a dead end)
        neighbors = list(graph.neighbors(current)) #gets all the neighbors of the current node
        if not neighbors: #it shows that when there are no neighbors, we hit a deadend, therefore, stop the walk
            break
        next_node = random.choice(neighbors) #this randomly chooses one neighbor to move to
        path.append(next_node) # this adds the chosen neighbor to the path so we can keep a record of visiting it
        current = next_node # this update CURRENT to point to this neighbor, this the walk has now moved there
    subgraph = nx.Graph() # this is the same type as the main graph here (undirected)
    subgraph.add_nodes_from(path) # this adds all visited nodes
    subgraph.add_edges_from((path[i], path[i + 1]) for i in range(len(path) - 1)) # Connect each node to the next one in the path so the walk looks like a chain

    return subgraph, path

def RandomWalkHops(graph, root, hops):
    """
    Performs a Random Walk on the graph from the root and makes a given number
    of random hops through the graph.
    Returns the list of the nodes in the order they were visited and a
    graph to visualize it
    Each run should return a different path.
    """
    #Your code here
    current =root     # Start the walk at the root node
    path = [current] # this keeps tracks of the sequence of visited nodes (path)
    for i in range(hops): # this repeats the random walk steps 'hops' number of times
        neighbors = list(graph.neighbors(current)) #gets all the neighbors of the current node
        if not neighbors: #it shows that when there are no neighbors, we hit a deadend, therefore, stop the walk
            break
        next_node = random.choice(neighbors) #this randomly chooses one neighbor to move to
        path.append(next_node) # this adds the chosen neighbor to the path so we can keep a record of visiting it
        current = next_node # this update 'current' to point to this neighbor, this the walk has now moved there
    subgraph = nx.Graph() # this is the same type as the main graph here (undirected)
    subgraph.add_nodes_from(path) # this adds all visited nodes
    subgraph.add_edges_from((path[i], path[i + 1]) for i in range(len(path) - 1)) # Connect each node to the next one in the path so the walk looks like a chain

    return subgraph, path

"""
CODE TO TEST YOUR FUNCTIONS BEGINS HERE (DON'T MODIFY)
"""

graph = nx.erdos_renyi_graph(20, 0.4, 4170)
plt.subplot(111)
nx.draw(graph, with_labels=True, font_weight='bold')
plt.show()


RandomGraph, RandomSeq = RandomWalkDest(graph, 0, 19)
plt.subplot(111)
nx.draw(RandomGraph, with_labels=True, font_weight='bold')
print ("Random Walk Sequence: ", RandomSeq)
plt.show()
   
RandomGraph, RandomSeq = RandomWalkHops(graph, 0, 20)
plt.subplot(111)
nx.draw(RandomGraph, with_labels=True, font_weight='bold')
print ("Random Walk Sequence: ", RandomSeq)
plt.show()
