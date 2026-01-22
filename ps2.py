
# 6.0002 Problem Set 5
# Graph optimization
# Name:
# Collaborators:
# Time:

#
# Finding shortest paths through MIT buildings
#
import unittest
from graph import Digraph, Node, WeightedEdge
import copy

#
# Problem 2: Building up the Campus Map
#
# Problem 2a: Designing your graph
#
# What do the graph's nodes represent in this problem? What
# do the graph's edges represent? Where are the distances
# represented?
#
# Answer:
# Nodes represent buildings (identified by numbers like "32", "36")
# Edges represent a directed path from one building to another
# Distances are stored in the edges: total distance and outdoor distance (e.g., 32 36 70 0 means an edge from 32 to 36 with total distance 70 and outdoor distance 0)


# Problem 2b: Implementing load_map
def load_map(map_filename):
    """
    Parses the map file and constructs a directed graph

    Parameters:
        map_filename : name of the map file

    Assumes:
        Each entry in the map file consists of the following four positive
        integers, separated by a blank space:
            From To TotalDistance DistanceOutdoors
        e.g.
            32 76 54 23
        This entry would become an edge from 32 to 76.

    Returns:
        a Digraph representing the map
    """

    print("Loading map from file...")
    g = Digraph()
    with open(map_filename, 'r', encoding='utf-8') as f:
        for line in f:
            src, dest, total_distance, distance_outdoors = line.split(" ")
            if(not (g.has_node(Node(src)))):
                g.add_node(Node(src))
            if(not(g.has_node(Node(dest)))):
                g.add_node(Node(dest))
            distance_outdoors = distance_outdoors.rstrip()
            edge = WeightedEdge(Node(src), Node(dest), total_distance, distance_outdoors)
            g.add_edge(edge)
    return g
            
            
            

# m = load_map("mit_map.txt")
# print(m)

    

# Problem 2c: Testing load_map
# Include the lines used to test load_map below, but comment them out

# class MyTest(unittest.TestCase):    

#     def test_load_map(self):
#         g = load_map("load_map_test.txt")
#         expected = "a->b (10, 9)\na->c (12, 2)\nb->c (1, 1)"
#         self.assertEqual(str(g), expected)
#         print(g)

# t = MyTest()
# t.test_load_map()

#
# Problem 3: Finding the Shorest Path using Optimized Search Method
#
# Problem 3a: Objective function
#
# What is the objective function for this problem? What are the constraints?
#
# Answer: So my objective function is to go from my starting node to the goal node using the shortest possible distance
# We are trying to minimise the distance travelled while not exceeding the maximum distance outdoors

# Problem 3b: Implement get_best_path
def get_best_path(digraph, start, end, path, max_dist_outdoors, best_dist,
                  best_path):
    """
    Finds the shortest path between buildings subject to constraints.

    Parameters:
        digraph: Digraph instance
            The graph on which to carry out the search
        start: string
            Building number at which to start
        end: string
            Building number at which to end
        path: list composed of [[list of strings], int, int]
            Represents the current path of nodes being traversed. Contains
            a list of node names, total distance traveled, and total
            distance outdoors.
        max_dist_outdoors: int
            Maximum distance spent outdoors on a path
        best_dist: int
            The smallest distance between the original start and end node
            for the initial problem that you are trying to solve
        best_path: list of strings
            The shortest path found so far between the original start
            and end node.

    Returns:
        A tuple with the shortest-path from start to end, represented by
        a list of building numbers (in strings), [n_1, n_2, ..., n_k],
        where there exists an edge from n_i to n_(i+1) in digraph,
        for all 1 <= i < k and the distance of that path.

        If there exists no path that satisfies max_total_dist and
        max_dist_outdoors constraints, then return None.
    """
    # TODO
    total = 0
    total_outdoors = 0
    def DFS(digraph, start, end, path, max_dist_outdoors, best_path):
        nonlocal total
        nonlocal total_outdoors
        nonlocal best_dist
        path[0].append(start)
        if(type(start) != str or type(end) != str):
            raise TypeError("Start and end node must be of type string")
        elif(start == end):
            best_dist = total
            return path
        else:
            edges = digraph.get_edges_for_node(Node(start))
            for edge in edges:
                s = edge.get_source()
                e = edge.get_destination()
                t = int(edge.get_total_distance())
                o = int(edge.get_outdoor_distance())
                s = s.get_name()
                e = e.get_name()
                total = total + t
                total_outdoors = total_outdoors + o
                if(total_outdoors > max_dist_outdoors):
                    total = total - t
                    total_outdoors = total_outdoors - o
                    continue
                if(total > best_dist):
                    total = total - t
                    total_outdoors = total_outdoors - o
                    continue
                else:
                    if e not in path[0]:
                        path[1] = total
                        path[2] = total_outdoors
                        if best_path == None or best_dist > total:
                            newPath = DFS(digraph, e ,end,  path, max_dist_outdoors, best_path)
                            if newPath != None:
                                best_path = copy.deepcopy(newPath)
                            path[0].pop()
                    total = total - t
                    total_outdoors = total_outdoors - o
            return best_path
    
    best = DFS(digraph, start, end,path, max_dist_outdoors, best_path)
    if(best != None):
        return tuple(best[0])
    else:
        return None
    
# digraph = load_map("mit_map.txt")
# start = "10"
# end = "32"
# path = [[],0,0]
# max_dist_outdoors = 1000
# best_dist = 100
# best_path = None

            
            
            


# Problem 3c: Implement directed_dfs
def directed_dfs(digraph, start, end, max_total_dist, max_dist_outdoors):
    """
    Finds the shortest path from start to end using a directed depth-first
    search. The total distance traveled on the path must not
    exceed max_total_dist, and the distance spent outdoors on this path must
    not exceed max_dist_outdoors.

    Parameters:
        digraph: Digraph instance
            The graph on which to carry out the search
        start: string
            Building number at which to start
        end: string
            Building number at which to end
        max_total_dist: int
            Maximum total distance on a path
        max_dist_outdoors: int
            Maximum distance spent outdoors on a path

    Returns:
        The shortest-path from start to end, represented by
        a list of building numbers (in strings), [n_1, n_2, ..., n_k],
        where there exists an edge from n_i to n_(i+1) in digraph,
        for all 1 <= i < k

        If there exists no path that satisfies max_total_dist and
        max_dist_outdoors constraints, then raises a ValueError.
    """
    # TODO
    path = [[], 0, 0]
    best_path = None
    ans = get_best_path(digraph, start, end, path, max_dist_outdoors, max_total_dist, best_path)
    if(ans == None):
        raise ValueError("No path found")
    else:
        return list(ans)
# print(directed_dfs(digraph, start, end, best_dist, max_dist_outdoors))

# ================================================================
# Begin tests -- you do not need to modify anything below this line
# ================================================================

class Ps2Test(unittest.TestCase):
    LARGE_DIST = 99999

    def setUp(self):
        self.graph = load_map("mit_map.txt")

    def test_load_map_basic(self):
        self.assertTrue(isinstance(self.graph, Digraph))
        self.assertEqual(len(self.graph.nodes), 37)
        all_edges = []
        for _, edges in self.graph.edges.items():
            all_edges += edges  # edges must be dict of node -> list of edges
        all_edges = set(all_edges)
        self.assertEqual(len(all_edges), 129)

    def _print_path_description(self, start, end, total_dist, outdoor_dist):
        constraint = ""
        if outdoor_dist != Ps2Test.LARGE_DIST:
            constraint = "without walking more than {}m outdoors".format(
                outdoor_dist)
        if total_dist != Ps2Test.LARGE_DIST:
            if constraint:
                constraint += ' or {}m total'.format(total_dist)
            else:
                constraint = "without walking more than {}m total".format(
                    total_dist)

        print("------------------------")
        print("Shortest path from Building {} to {} {}".format(
            start, end, constraint))

    def _test_path(self,
                   expectedPath,
                   total_dist=LARGE_DIST,
                   outdoor_dist=LARGE_DIST):
        start, end = expectedPath[0], expectedPath[-1]
        self._print_path_description(start, end, total_dist, outdoor_dist)
        dfsPath = directed_dfs(self.graph, start, end, total_dist, outdoor_dist)
        print("Expected: ", expectedPath)
        print("DFS: ", dfsPath)
        self.assertEqual(expectedPath, dfsPath)

    def _test_impossible_path(self,
                              start,
                              end,
                              total_dist=LARGE_DIST,
                              outdoor_dist=LARGE_DIST):
        self._print_path_description(start, end, total_dist, outdoor_dist)
        with self.assertRaises(ValueError):
            directed_dfs(self.graph, start, end, total_dist, outdoor_dist)

    def test_path_one_step(self):
        self._test_path(expectedPath=['32', '56'])

    def test_path_no_outdoors(self):
        self._test_path(
            expectedPath=['32', '36', '26', '16', '56'], outdoor_dist=0)

    def test_path_multi_step(self):
        self._test_path(expectedPath=['2', '3', '7', '9'])

    def test_path_multi_step_no_outdoors(self):
        self._test_path(
            expectedPath=['2', '4', '10', '13', '9'], outdoor_dist=0)

    def test_path_multi_step2(self):
        self._test_path(expectedPath=['1', '4', '12', '32'])

    def test_path_multi_step_no_outdoors2(self):
        self._test_path(
            expectedPath=['1', '3', '10', '4', '12', '24', '34', '36', '32'],
            outdoor_dist=0)

    def test_impossible_path1(self):
        self._test_impossible_path('8', '50', outdoor_dist=0)

    def test_impossible_path2(self):
        self._test_impossible_path('10', '32', total_dist=100)


if __name__ == "__main__":
    unittest.main()
