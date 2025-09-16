"""
Graph Search Algorithms Implementation
BFS: O(V + E) - Breadth-First Search
DFS: O(V + E) - Depth-First Search
"""

import time
from collections import deque, defaultdict
from typing import List, Dict, Set, Tuple, Optional

class Graph:
    def __init__(self):
        self.adjacency_list = defaultdict(list)
        self.vertices = set()
    
    def add_edge(self, u: int, v: int, bidirectional: bool = True):
        """Add an edge between vertices u and v"""
        self.adjacency_list[u].append(v)
        self.vertices.add(u)
        self.vertices.add(v)
        
        if bidirectional:
            self.adjacency_list[v].append(u)
    
    def get_vertices(self) -> Set[int]:
        """Get all vertices in the graph"""
        return self.vertices
    
    def get_neighbors(self, vertex: int) -> List[int]:
        """Get neighbors of a vertex"""
        return self.adjacency_list[vertex]
    
    def display(self):
        """Display the graph"""
        print("Graph adjacency list:")
        for vertex in sorted(self.vertices):
            neighbors = sorted(self.adjacency_list[vertex])
            print(f"  {vertex}: {neighbors}")

class BFS:
    def __init__(self):
        self.visited_order = []
        self.distances = {}
        self.parents = {}
    
    def search(self, graph: Graph, start: int, target: int = None) -> Tuple[List[int], Dict[int, int], Dict[int, int]]:
        """
        Perform BFS traversal
        Returns: (visited_order, distances, parents)
        """
        self.visited_order = []
        self.distances = {}
        self.parents = {}
        
        visited = set()
        queue = deque([start])
        visited.add(start)
        self.distances[start] = 0
        self.parents[start] = None
        
        while queue:
            current = queue.popleft()
            self.visited_order.append(current)
            
            if target and current == target:
                break
            
            for neighbor in sorted(graph.get_neighbors(current)):  # Sort for consistent output
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    self.distances[neighbor] = self.distances[current] + 1
                    self.parents[neighbor] = current
        
        return self.visited_order, self.distances, self.parents
    
    def find_shortest_path(self, graph: Graph, start: int, target: int) -> Tuple[Optional[List[int]], int]:
        """
        Find shortest path using BFS
        Returns: (path, distance)
        """
        _, distances, parents = self.search(graph, start, target)
        
        if target not in parents:
            return None, -1
        
        # Reconstruct path
        path = []
        current = target
        while current is not None:
            path.append(current)
            current = parents[current]
        
        path.reverse()
        return path, distances[target]
    
    def visualize_traversal(self, graph: Graph, start: int):
        """Visualize BFS traversal step by step"""
        print("=" * 60)
        print(f"BFS TRAVERSAL VISUALIZATION - Starting from {start}")
        print("=" * 60)
        
        graph.display()
        print()
        
        visited = set()
        queue = deque([start])
        visited.add(start)
        step = 1
        distances = {start: 0}
        
        print(f"Initial: Queue = [{start}], Visited = {{{start}}}")
        print()
        
        while queue:
            print(f"Step {step}:")
            current = queue.popleft()
            print(f"  Dequeue: {current}")
            print(f"  Current queue: {list(queue)}")
            
            neighbors = sorted(graph.get_neighbors(current))
            new_neighbors = [n for n in neighbors if n not in visited]
            
            print(f"  Neighbors of {current}: {neighbors}")
            print(f"  New neighbors: {new_neighbors}")
            
            for neighbor in new_neighbors:
                visited.add(neighbor)
                queue.append(neighbor)
                distances[neighbor] = distances[current] + 1
                print(f"    Add {neighbor} to queue (distance: {distances[neighbor]})")
            
            print(f"  Updated queue: {list(queue)}")
            print(f"  Visited so far: {sorted(visited)}")
            print()
            step += 1
        
        print("BFS Complete!")
        print(f"Final visit order: {sorted(visited)}")
        print(f"Distances from {start}: {dict(sorted(distances.items()))}")

class DFS:
    def __init__(self):
        self.visited_order = []
        self.discovery_time = {}
        self.finish_time = {}
        self.parents = {}
        self.time = 0
    
    def search_recursive(self, graph: Graph, start: int, visited: Set[int] = None) -> List[int]:
        """
        Recursive DFS implementation
        Returns: visited_order
        """
        if visited is None:
            visited = set()
            self.visited_order = []
            self.discovery_time = {}
            self.finish_time = {}
            self.parents = {}
            self.time = 0
        
        visited.add(start)
        self.visited_order.append(start)
        self.time += 1
        self.discovery_time[start] = self.time
        
        for neighbor in sorted(graph.get_neighbors(start)):
            if neighbor not in visited:
                self.parents[neighbor] = start
                self.search_recursive(graph, neighbor, visited)
        
        self.time += 1
        self.finish_time[start] = self.time
        
        return self.visited_order
    
    def search_iterative(self, graph: Graph, start: int) -> List[int]:
        """
        Iterative DFS implementation using stack
        Returns: visited_order
        """
        visited = set()
        stack = [start]
        visited_order = []
        
        while stack:
            current = stack.pop()
            
            if current not in visited:
                visited.add(current)
                visited_order.append(current)
                
                # Add neighbors in reverse order to maintain left-to-right traversal
                for neighbor in sorted(graph.get_neighbors(current), reverse=True):
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return visited_order
    
    def find_path(self, graph: Graph, start: int, target: int) -> Optional[List[int]]:
        """
        Find a path using DFS
        Returns: path or None if not found
        """
        visited = set()
        path = []
        
        def dfs_path(current):
            visited.add(current)
            path.append(current)
            
            if current == target:
                return True
            
            for neighbor in sorted(graph.get_neighbors(current)):
                if neighbor not in visited:
                    if dfs_path(neighbor):
                        return True
            
            path.pop()
            return False
        
        if dfs_path(start):
            return path
        return None
    
    def visualize_traversal(self, graph: Graph, start: int):
        """Visualize DFS traversal step by step"""
        print("=" * 60)
        print(f"DFS TRAVERSAL VISUALIZATION - Starting from {start}")
        print("=" * 60)
        
        graph.display()
        print()
        
        visited = set()
        stack = [start]
        step = 1
        
        print(f"Initial: Stack = [{start}], Visited = {{}}")
        print()
        
        while stack:
            print(f"Step {step}:")
            current = stack.pop()
            print(f"  Pop from stack: {current}")
            
            if current not in visited:
                visited.add(current)
                print(f"  Visit: {current}")
                
                neighbors = sorted(graph.get_neighbors(current), reverse=True)
                new_neighbors = [n for n in neighbors if n not in visited and n not in stack]
                
                print(f"  Neighbors of {current}: {sorted(graph.get_neighbors(current))}")
                print(f"  Push to stack: {list(reversed(new_neighbors))}")
                
                for neighbor in new_neighbors:
                    stack.append(neighbor)
                
                print(f"  Current stack: {stack}")
                print(f"  Visited so far: {sorted(visited)}")
            else:
                print(f"  {current} already visited, skip")
            
            print()
            step += 1
        
        print("DFS Complete!")
        print(f"Final visit order: {sorted(visited)}")

class GraphSearchComparison:
    def __init__(self):
        self.bfs = BFS()
        self.dfs = DFS()
    
    def create_sample_graphs(self):
        """Create sample graphs for demonstration"""
        # Tree graph
        tree = Graph()
        tree.add_edge(1, 2)
        tree.add_edge(1, 3)
        tree.add_edge(2, 4)
        tree.add_edge(2, 5)
        tree.add_edge(3, 6)
        tree.add_edge(3, 7)
        
        # Cyclic graph
        cyclic = Graph()
        cyclic.add_edge(1, 2)
        cyclic.add_edge(1, 3)
        cyclic.add_edge(2, 4)
        cyclic.add_edge(3, 4)
        cyclic.add_edge(4, 5)
        cyclic.add_edge(2, 5)
        
        # Maze-like graph
        maze = Graph()
        for i in range(1, 7):
            for j in range(1, 5):
                current = i * 10 + j
                if j < 4:  # Right connection
                    maze.add_edge(current, current + 1)
                if i < 6:  # Down connection
                    maze.add_edge(current, current + 10)
        
        return {"tree": tree, "cyclic": cyclic, "maze": maze}
    
    def compare_search_algorithms(self):
        """Compare BFS and DFS on different graph types"""
        print("=" * 60)
        print("BFS vs DFS COMPARISON")
        print("=" * 60)
        
        graphs = self.create_sample_graphs()
        
        for graph_name, graph in graphs.items():
            print(f"\n{graph_name.upper()} GRAPH:")
            graph.display()
            
            start_vertex = min(graph.get_vertices())
            
            # BFS traversal
            bfs_order, distances, _ = self.bfs.search(graph, start_vertex)
            
            # DFS traversal
            dfs_order = self.dfs.search_recursive(graph, start_vertex)
            
            print(f"\nTraversal from vertex {start_vertex}:")
            print(f"BFS order: {bfs_order}")
            print(f"DFS order: {dfs_order}")
            
            if graph_name == "maze":
                # Find shortest path in maze
                target = max(graph.get_vertices())
                path, distance = self.bfs.find_shortest_path(graph, start_vertex, target)
                print(f"Shortest path from {start_vertex} to {target}: {path} (distance: {distance})")
    
    def pathfinding_comparison(self):
        """Compare pathfinding capabilities"""
        print("=" * 60)
        print("PATHFINDING COMPARISON")
        print("=" * 60)
        
        # Create a graph with multiple paths
        graph = Graph()
        graph.add_edge(1, 2)
        graph.add_edge(1, 3)
        graph.add_edge(2, 4)
        graph.add_edge(3, 5)
        graph.add_edge(4, 6)
        graph.add_edge(5, 6)
        graph.add_edge(2, 7)
        graph.add_edge(7, 6)
        
        print("Graph with multiple paths:")
        graph.display()
        
        start, target = 1, 6
        
        # BFS finds shortest path
        bfs_path, bfs_distance = self.bfs.find_shortest_path(graph, start, target)
        
        # DFS finds a path (not necessarily shortest)
        dfs_path = self.dfs.find_path(graph, start, target)
        
        print(f"\nPathfinding from {start} to {target}:")
        print(f"BFS path (shortest): {bfs_path} (length: {bfs_distance})")
        print(f"DFS path: {dfs_path} (length: {len(dfs_path) - 1 if dfs_path else 'N/A'})")
        print(f"\nBFS guarantees shortest path, DFS finds any path")
    
    def performance_analysis(self):
        """Analyze performance characteristics"""
        print("=" * 60)
        print("PERFORMANCE ANALYSIS")
        print("=" * 60)
        
        # Create graphs of different sizes
        sizes = [10, 50, 100, 500]
        
        print("Graph Size | BFS Time (ms) | DFS Time (ms) | Memory Usage")
        print("-" * 60)
        
        for size in sizes:
            # Create a connected graph
            graph = Graph()
            for i in range(size):
                for j in range(min(3, size - i - 1)):  # Connect to next 3 vertices
                    graph.add_edge(i, i + j + 1)
            
            start_vertex = 0
            
            # Measure BFS time
            start_time = time.perf_counter()
            bfs_order, _, _ = self.bfs.search(graph, start_vertex)
            bfs_time = (time.perf_counter() - start_time) * 1000
            
            # Measure DFS time
            start_time = time.perf_counter()
            dfs_order = self.dfs.search_recursive(graph, start_vertex)
            dfs_time = (time.perf_counter() - start_time) * 1000
            
            # Memory usage is proportional to graph size for both
            memory_usage = f"O({len(graph.get_vertices())} + {sum(len(neighbors) for neighbors in graph.adjacency_list.values())})"
            
            print(f"{size:10} | {bfs_time:11.4f} | {dfs_time:11.4f} | {memory_usage}")
        
        print("\nComplexity Analysis:")
        print("BFS:")
        print("- Time Complexity: O(V + E)")
        print("- Space Complexity: O(V) for queue")
        print("- Finds shortest path in unweighted graphs")
        print("- Level-by-level exploration")
        
        print("\nDFS:")
        print("- Time Complexity: O(V + E)")
        print("- Space Complexity: O(V) for recursion stack")
        print("- May not find shortest path")
        print("- Depth-first exploration")
    
    def use_cases_and_applications(self):
        """Discuss practical applications"""
        print("=" * 60)
        print("USE CASES AND APPLICATIONS")
        print("=" * 60)
        
        print("BFS Applications:")
        print("1. Shortest Path in Unweighted Graphs")
        print("   - GPS navigation systems")
        print("   - Social network analysis (degrees of separation)")
        print("   - Web crawling")
        print()
        
        print("2. Level-order Traversal")
        print("   - Tree/graph level analysis")
        print("   - Broadcasting in networks")
        print("   - Finding connected components")
        print()
        
        print("3. Minimum Spanning Tree")
        print("   - Network design")
        print("   - Cluster analysis")
        print()
        
        print("DFS Applications:")
        print("1. Topological Sorting")
        print("   - Task scheduling")
        print("   - Course prerequisite ordering")
        print("   - Build systems")
        print()
        
        print("2. Cycle Detection")
        print("   - Deadlock detection")
        print("   - Dependency analysis")
        print("   - Circuit design")
        print()
        
        print("3. Path Finding")
        print("   - Maze solving")
        print("   - Game AI (exploring possibilities)")
        print("   - Backtracking algorithms")
        print()
        
        print("4. Connected Components")
        print("   - Network analysis")
        print("   - Image processing")
        print("   - Social network clustering")

def main():
    bfs = BFS()
    dfs = DFS()
    comparison = GraphSearchComparison()
    
    # Create sample graph
    graph = Graph()
    graph.add_edge(1, 2)
    graph.add_edge(1, 3)
    graph.add_edge(2, 4)
    graph.add_edge(2, 5)
    graph.add_edge(3, 6)
    graph.add_edge(4, 7)
    graph.add_edge(5, 7)
    graph.add_edge(6, 8)
    graph.add_edge(7, 8)
    
    # BFS visualization
    bfs.visualize_traversal(graph, 1)
    print("\n")
    
    # DFS visualization
    dfs.visualize_traversal(graph, 1)
    print("\n")
    
    # Comparisons
    comparison.compare_search_algorithms()
    print("\n")
    comparison.pathfinding_comparison()
    print("\n")
    comparison.performance_analysis()
    print("\n")
    comparison.use_cases_and_applications()

if __name__ == "__main__":
    main()
