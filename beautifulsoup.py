#Dammy Olude 100888626
from bs4 import BeautifulSoup
import requests
import networkx as nx
import matplotlib.pyplot as plt

def findUrls(root):
    #Your code here
    response = requests.get(root, headers={'User-Agent': 'Mozilla/5.0'}) #asks the website for it's html code
    html = BeautifulSoup(response.text, 'html.parser') # turns the raw webpage html into a structured object that you can search and extract data from
    links = html.find_all('a') # finds all a tags, this usually contains links (basicaly, a grabs all the hyperlinks)
    urls = [] # uses a list to collect the links
    for a in links: #this goes through every a tags we found
        href = a.get('href') # (hyperlink reference) this gets the actual link inside the href attribute
        if href and href.startswith('http'): # if it's not empty and starts with http/https keep the link
            urls.append(href) # add the link to the list
    graph = nx.Graph() # this creates an empty graph
    graph.add_node(root) # this adds the root page
    for url in urls: #this goes through each link that is collected
        graph.add_node(root) # this adds the root (which is the starting webpage) at the center of the graph
        graph.add_node(url) # adds the link found as another node in the graph
        graph.add_edge(root, url) # this connects the root page to this link with an edge

    return graph


"""
CODE TO TEST YOUR FUNCTIONS BEGINS HERE (DON'T MODIFY)
"""

url = "http://google.ca"

graph = findUrls(url)
plt.subplot(111)
nx.draw(graph, with_labels=True)
plt.show()
print('\n Graph Nodes = ', graph.nodes)
print('\n Number of URLs = ', len(graph.nodes))
