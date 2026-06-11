from __future__ import annotations
import random
import sys

class Node:
    
    def __init__(self, name: str):
        self.name: str = name
        self.connections: list[Node] = []
    
    def add_connection(self, node: Node):
        self.connections.append(node)

    def get_random_connection(self):
        return random.choice(self.connections)

    def __str__(self):
        return f"{self.name} => {[node.name for node in self.connections]}"
        
class Network:

    def __init__(self, nodes: list[Node] = []):
        self.traffic: dict[Node, list[int]] = {n: [] for n in nodes}
    
    def add_node(self, node: Node):
        self.traffic[node] = []

    def add_people(self, people: int, node: Node):
        self.traffic[node].append(people)

    def move(self):
        nodes = self.get_nodes()
        traffic: dict[Node, list[int]] = {n: [] for n in nodes}
        for node in traffic.keys():
            for people in self.get_people_at(node):
                next_node = random.choice(node.connections)
                traffic[next_node].append(people)
        self.traffic = traffic

    def get_nodes(self) -> list[Node]:
        return list(self.traffic.keys())

    def get_people_at(self, node: Node):
        return self.traffic[node]

    def fill_traffic(self, people_amount: int):
        nodes = self.get_nodes()
        for i in range(people_amount):
            self.add_people(i, random.choice(nodes))
    
    def simulate(self, steps: int):
        while steps > 0:
            self.move()
            steps -= 1

    def write(self):
        with open("traffic.csv", 'w') as file:
            lines = []
            for node in self.get_nodes():
                for people in self.get_people_at(node):
                    lines.append(f"{people};{node.name}\n")
            lines.append('\n')
            random.shuffle(lines)
            file.writelines(lines)

    def __str__(self):
        string: str = ""
        for node, peoples in self.traffic.items():
            string += f"{node}\n"
            for people in peoples:
                string += f"{people}\n"
        return string

def parse_network(file):
    nodes: dict[str, Node] = {}
    for line in file:
        name, *connections = line.strip().split(";")
        node = nodes.get(name)
        if node == None:
            node = Node(name)
            nodes[name] = node
        for con_name in connections:
            con = nodes.get(con_name)
            if con == None:
                con = Node(con_name)
                nodes[con_name] = Node(con_name)
            node.add_connection(con)
    return list(nodes.values())

def create_report(path_to_network: str, people_amount: int, steps: int):
    network: Network = read_network(path_to_network)
    network.simulate(steps)
    network.fill_traffic(people_amount)
    
def read_network(path_to_network: str):
    network: Network = Network()
    with open(path_to_network, "r") as file:
        nodes = parse_network(file)
        for node in nodes:
            network.add_node(node)
    return network


def print_usage():
    print("usage: python3 location.py <path/to/network.csv> <people_amount> <steps> <path/to/traffic.csv>")

if __name__ == '__main__':
    random.seed(4096)
    if len(sys.argv) < 3:
        print_usage()
        sys.exit(1)
    source = sys.argv[1] 
    people_amount = int(sys.argv[2])
    steps = int(sys.argv[3])
    create_report(source, people_amount, steps)
