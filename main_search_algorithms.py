"""
Search Algorithms Comprehensive Demonstration
Main program with interactive menu for all implemented algorithms
"""

import sys
import time
from typing import List, Dict, Any

# Import all search algorithms
from linear_search import LinearSearch
from binary_search import BinarySearch
from jump_search import JumpSearch
from exponential_search import ExponentialSearch
from interpolation_search import InterpolationSearch
from fibonacci_search import FibonacciSearch
from ternary_search import TernarySearch
from graph_searches import Graph, BFS, DFS
from string_matching import KMPAlgorithm, RabinKarpAlgorithm
from knn_search import KNNSearch, Point

class SearchAlgorithmsDemonstration:
    def __init__(self):
        self.algorithms = {
            '1': ('Linear Search', self.demo_linear_search),
            '2': ('Binary Search', self.demo_binary_search),
            '3': ('Jump Search', self.demo_jump_search),
            '4': ('Exponential Search', self.demo_exponential_search),
            '5': ('Interpolation Search', self.demo_interpolation_search),
            '6': ('Fibonacci Search', self.demo_fibonacci_search),
            '7': ('Ternary Search', self.demo_ternary_search),
            '8': ('BFS (Breadth-First Search)', self.demo_bfs),
            '9': ('DFS (Depth-First Search)', self.demo_dfs),
            '10': ('KMP String Matching', self.demo_kmp),
            '11': ('Rabin-Karp String Matching', self.demo_rabin_karp),
            '12': ('K-Nearest Neighbors', self.demo_knn),
            '13': ('Compare All Array Search Algorithms', self.compare_all_algorithms),
            '14': ('Algorithm Complexity Summary', self.show_complexity_summary)
        }
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "=" * 80)
        print("SEARCH ALGORITHMS COMPREHENSIVE DEMONSTRATION")
        print("=" * 80)
        print("Select an algorithm to demonstrate:")
        print()
        
        for key, (name, _) in self.algorithms.items():
            print(f"{key:2}. {name}")
        
        print(f"{'0':2}. Exit")
        print("\n" + "=" * 80)
    
    def demo_linear_search(self):
        """Demonstrate Linear Search"""
        print("\n🔍 LINEAR SEARCH DEMONSTRATION")
        linear_search = LinearSearch()
        
        # Run all simulations
        linear_search.simulate_sorted_array(15)
        print("\n")
        linear_search.simulate_unsorted_array(15)
        print("\n")
        linear_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_binary_search(self):
        """Demonstrate Binary Search"""
        print("\n🔍 BINARY SEARCH DEMONSTRATION")
        binary_search = BinarySearch()
        
        # Run simulations
        binary_search.simulate_positions(31)
        print("\n")
        
        # Visualize search process
        test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25]
        binary_search.visualize_search_process(test_array, 15)
        print("\n")
        
        binary_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_jump_search(self):
        """Demonstrate Jump Search"""
        print("\n🔍 JUMP SEARCH DEMONSTRATION")
        jump_search = JumpSearch()
        
        # Run simulations
        jump_search.simulate_optimal_step(100)
        print("\n")
        
        # Visualize search process
        test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]
        jump_search.visualize_search_process(test_array, 19)
        print("\n")
        
        jump_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_exponential_search(self):
        """Demonstrate Exponential Search"""
        print("\n🔍 EXPONENTIAL SEARCH DEMONSTRATION")
        exponential_search = ExponentialSearch()
        
        # Visualize search process
        test_array = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32]
        exponential_search.visualize_range_expansion(test_array, 18)
        print("\n")
        
        exponential_search.simulate_large_array(1000)
        print("\n")
        
        exponential_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_interpolation_search(self):
        """Demonstrate Interpolation Search"""
        print("\n🔍 INTERPOLATION SEARCH DEMONSTRATION")
        interpolation_search = InterpolationSearch()
        
        # Visualize search process
        test_array = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
        interpolation_search.visualize_position_prediction(test_array, 70)
        print("\n")
        
        interpolation_search.simulate_uniform_distribution(20)
        print("\n")
        
        interpolation_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_fibonacci_search(self):
        """Demonstrate Fibonacci Search"""
        print("\n🔍 FIBONACCI SEARCH DEMONSTRATION")
        fibonacci_search = FibonacciSearch()
        
        # Visualize search process
        test_array = [2, 5, 8, 12, 16, 23, 38, 45, 67, 78, 89, 99]
        fibonacci_search.visualize_fibonacci_division(test_array, 23)
        print("\n")
        
        fibonacci_search.demonstrate_fibonacci_sequence_usage(100)
        print("\n")
        
        fibonacci_search.complexity_analysis()
        
        self.wait_for_user()
    
    def demo_ternary_search(self):
        """Demonstrate Ternary Search"""
        print("\n🔍 TERNARY SEARCH DEMONSTRATION")
        ternary_search = TernarySearch()
        
        # Visualize search process
        test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]
        ternary_search.visualize_search_process(test_array, 23)
        print("\n")
        
        ternary_search.compare_division_strategies(27)
        print("\n")
        
        ternary_search.educational_comparison_with_binary()
        
        self.wait_for_user()
    
    def demo_bfs(self):
        """Demonstrate BFS"""
        print("\n🔍 BREADTH-FIRST SEARCH DEMONSTRATION")
        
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
        
        bfs = BFS()
        
        # Visualize BFS traversal
        bfs.visualize_traversal(graph, 1)
        print("\n")
        
        # Find shortest path
        path, distance = bfs.find_shortest_path(graph, 1, 8)
        print(f"Shortest path from 1 to 8: {path} (distance: {distance})")
        
        self.wait_for_user()
    
    def demo_dfs(self):
        """Demonstrate DFS"""
        print("\n🔍 DEPTH-FIRST SEARCH DEMONSTRATION")
        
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
        
        dfs = DFS()
        
        # Visualize DFS traversal
        dfs.visualize_traversal(graph, 1)
        print("\n")
        
        # Find a path
        path = dfs.find_path(graph, 1, 8)
        print(f"DFS path from 1 to 8: {path}")
        
        self.wait_for_user()
    
    def demo_kmp(self):
        """Demonstrate KMP String Matching"""
        print("\n🔍 KMP STRING MATCHING DEMONSTRATION")
        kmp = KMPAlgorithm()
        
        # Demonstrate KMP
        text = "ABABDABACDABABCABCABCABCABC"
        pattern = "ABABCAB"
        
        kmp.visualize_search_process(text, pattern)
        print("\n")
        
        # Performance comparison
        long_text = "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG " * 100
        test_pattern = "FOX"
        
        matches, comparisons, shifts = kmp.search(long_text, test_pattern)
        print(f"Found {len(matches)} matches with {comparisons} comparisons and {shifts} shifts")
        
        self.wait_for_user()
    
    def demo_rabin_karp(self):
        """Demonstrate Rabin-Karp String Matching"""
        print("\n🔍 RABIN-KARP STRING MATCHING DEMONSTRATION")
        rabin_karp = RabinKarpAlgorithm()
        
        # Demonstrate Rabin-Karp
        text = "The quick brown fox jumps over the lazy dog"
        pattern = "fox"
        
        rabin_karp.visualize_search_process(text, pattern)
        print("\n")
        
        # Performance test
        long_text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 100
        test_pattern = "XYZ"
        
        matches, comparisons, hashes = rabin_karp.search(long_text, test_pattern)
        print(f"Found {len(matches)} matches with {comparisons} comparisons and {hashes} hash calculations")
        
        self.wait_for_user()
    
    def demo_knn(self):
        """Demonstrate K-Nearest Neighbors"""
        print("\n🔍 K-NEAREST NEIGHBORS DEMONSTRATION")
        knn = KNNSearch()
        
        # Create sample dataset
        import random
        random.seed(42)
        
        # Generate labeled 2D points
        for _ in range(40):
            x = random.uniform(0, 100)
            y = random.uniform(0, 100)
            
            if x < 50 and y < 50:
                label = "Class_A"
            elif x > 50 and y > 50:
                label = "Class_B"
            else:
                label = "Class_C"
            
            point = Point([x, y], label)
            knn.add_point(point)
        
        # Test query
        query_point = Point([25.0, 75.0])
        
        # Visualize 2D search
        knn.visualize_2d_search(query_point, 5)
        print("\n")
        
        # Demonstrate classification
        predicted_label, confidence = knn.classify(query_point, 5)
        print(f"Query point classification:")
        print(f"Predicted: {predicted_label}")
        print(f"Confidence: {confidence}")
        
        self.wait_for_user()
    
    def compare_all_algorithms(self):
        """Compare all array search algorithms"""
        print("\n🔍 COMPREHENSIVE ALGORITHM COMPARISON")
        
        # Create test array
        size = 1000
        arr = list(range(0, size * 2, 2))  # Even numbers
        target = arr[size // 3]  # Target at 1/3 position
        
        print(f"Array size: {size}")
        print(f"Target: {target} at position {size // 3}")
        print()
        
        algorithms = [
            ("Linear Search", LinearSearch()),
            ("Binary Search", BinarySearch()),
            ("Jump Search", JumpSearch()),
            ("Exponential Search", ExponentialSearch()),
            ("Interpolation Search", InterpolationSearch()),
            ("Fibonacci Search", FibonacciSearch()),
            ("Ternary Search", TernarySearch())
        ]
        
        print("Algorithm           | Comparisons | Time (ms) | Result")
        print("-" * 60)
        
        for name, algorithm in algorithms:
            start_time = time.perf_counter()
            
            if hasattr(algorithm, 'search_iterative'):
                index, comparisons = algorithm.search_iterative(arr, target)
            elif hasattr(algorithm, 'search') and name != "Linear Search":
                if name == "Jump Search":
                    index, comparisons, _ = algorithm.search(arr, target)
                elif name == "Exponential Search":
                    index, comparisons, _ = algorithm.search(arr, target)
                elif name in ["Interpolation Search", "Fibonacci Search"]:
                    index, comparisons, _ = algorithm.search(arr, target)
                else:
                    index, comparisons = algorithm.search(arr, target)
            else:
                index, comparisons = algorithm.search(arr, target)
            
            end_time = time.perf_counter()
            execution_time = (end_time - start_time) * 1000
            
            result = "Found" if index is not None else "Not Found"
            print(f"{name:18} | {comparisons:11} | {execution_time:8.4f} | {result}")
        
        self.wait_for_user()
    
    def show_complexity_summary(self):
        """Show complexity summary for all algorithms"""
        print("\n📊 ALGORITHM COMPLEXITY SUMMARY")
        print("=" * 80)
        
        complexities = [
            ("Linear Search", "O(n)", "O(1)", "Works on unsorted arrays"),
            ("Binary Search", "O(log n)", "O(1)", "Requires sorted array"),
            ("Jump Search", "O(√n)", "O(1)", "Optimal step size √n"),
            ("Exponential Search", "O(log n)", "O(1)", "Good for unbounded searches"),
            ("Interpolation Search", "O(log log n)*", "O(1)", "*Uniform distribution"),
            ("Fibonacci Search", "O(log n)", "O(1)", "No division operations"),
            ("Ternary Search", "O(log₃ n)", "O(1)", "3-way division"),
            ("BFS", "O(V + E)", "O(V)", "Shortest path in unweighted graphs"),
            ("DFS", "O(V + E)", "O(V)", "Memory efficient traversal"),
            ("KMP", "O(n + m)", "O(m)", "String pattern matching"),
            ("Rabin-Karp", "O(n + m)*", "O(1)", "*Average case"),
            ("KNN", "O(n·d)", "O(n·d)", "Lazy learning algorithm")
        ]
        
        print("Algorithm           | Time Complexity | Space | Notes")
        print("-" * 80)
        
        for name, time_comp, space_comp, notes in complexities:
            print(f"{name:18} | {time_comp:14} | {space_comp:5} | {notes}")
        
        print("\nLegend:")
        print("n = array/text size, m = pattern size")
        print("V = vertices, E = edges, d = dimensions")
        print("√n = square root of n")
        
        self.wait_for_user()
    
    def wait_for_user(self):
        """Wait for user input before continuing"""
        input("\nPress Enter to return to main menu...")
    
    def run(self):
        """Main program loop"""
        print("Welcome to the Search Algorithms Demonstration!")
        print("This program demonstrates various search algorithms with visualizations.")
        
        while True:
            try:
                self.display_menu()
                choice = input("Enter your choice (0-14): ").strip()
                
                if choice == '0':
                    print("\nThank you for using the Search Algorithms Demonstration!")
                    print("Happy searching! 🔍")
                    break
                
                if choice in self.algorithms:
                    name, demo_func = self.algorithms[choice]
                    print(f"\n{'=' * 60}")
                    print(f"RUNNING: {name}")
                    print(f"{'=' * 60}")
                    demo_func()
                else:
                    print("\n❌ Invalid choice. Please enter a number between 0 and 14.")
            
            except KeyboardInterrupt:
                print("\n\nProgram interrupted by user.")
                break
            except Exception as e:
                print(f"\n❌ An error occurred: {e}")
                print("Please try again.")

def main():
    """Entry point of the program"""
    demo = SearchAlgorithmsDemonstration()
    demo.run()

if __name__ == "__main__":
    main()
