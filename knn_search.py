"""
K-Nearest Neighbors (KNN) Search Algorithm Implementation
Time Complexity: O(n) linear search, O(log n) with KD-Tree
Space Complexity: O(n) for data storage
"""

import time
import random
import math
from typing import List, Tuple, Dict, Optional
from collections import Counter

class Point:
    def __init__(self, coordinates: List[float], label: str = None):
        self.coordinates = coordinates
        self.label = label
        self.dimension = len(coordinates)
    
    def distance_to(self, other: 'Point', distance_metric: str = 'euclidean') -> float:
        """Calculate distance to another point"""
        if self.dimension != other.dimension:
            raise ValueError("Points must have same dimension")
        
        if distance_metric == 'euclidean':
            return math.sqrt(sum((a - b) ** 2 for a, b in zip(self.coordinates, other.coordinates)))
        elif distance_metric == 'manhattan':
            return sum(abs(a - b) for a, b in zip(self.coordinates, other.coordinates))
        elif distance_metric == 'chebyshev':
            return max(abs(a - b) for a, b in zip(self.coordinates, other.coordinates))
        else:
            raise ValueError("Unknown distance metric")
    
    def __str__(self):
        coords_str = ', '.join(f'{x:.2f}' for x in self.coordinates)
        label_str = f" ({self.label})" if self.label else ""
        return f"[{coords_str}]{label_str}"
    
    def __repr__(self):
        return str(self)

class KNNSearch:
    def __init__(self):
        self.data_points = []
        self.distance_calculations = 0
    
    def add_point(self, point: Point):
        """Add a data point to the dataset"""
        self.data_points.append(point)
    
    def add_points(self, points: List[Point]):
        """Add multiple data points"""
        self.data_points.extend(points)
    
    def linear_knn_search(self, query_point: Point, k: int, distance_metric: str = 'euclidean') -> Tuple[List[Tuple[Point, float]], int]:
        """
        Linear KNN search implementation
        Returns: (list of (point, distance) tuples, distance_calculations)
        """
        self.distance_calculations = 0
        
        if k > len(self.data_points):
            k = len(self.data_points)
        
        # Calculate distances to all points
        distances = []
        for point in self.data_points:
            self.distance_calculations += 1
            distance = query_point.distance_to(point, distance_metric)
            distances.append((point, distance))
        
        # Sort by distance and return k nearest
        distances.sort(key=lambda x: x[1])
        return distances[:k], self.distance_calculations
    
    def classify(self, query_point: Point, k: int, distance_metric: str = 'euclidean') -> Tuple[str, Dict[str, float]]:
        """
        Classify a query point using KNN
        Returns: (predicted_label, confidence_scores)
        """
        neighbors, _ = self.linear_knn_search(query_point, k, distance_metric)
        
        # Count labels
        labels = [point.label for point, _ in neighbors if point.label]
        if not labels:
            return "Unknown", {}
        
        label_counts = Counter(labels)
        total_votes = len(labels)
        
        # Calculate confidence scores
        confidence_scores = {label: count / total_votes for label, count in label_counts.items()}
        
        # Return most common label
        predicted_label = label_counts.most_common(1)[0][0]
        return predicted_label, confidence_scores
    
    def visualize_2d_search(self, query_point: Point, k: int):
        """Visualize KNN search in 2D space"""
        if query_point.dimension != 2:
            print("Visualization only available for 2D points")
            return
        
        print("=" * 60)
        print(f"2D KNN SEARCH VISUALIZATION - K={k}")
        print("=" * 60)
        
        print(f"Query point: {query_point}")
        print(f"Dataset size: {len(self.data_points)}")
        print()
        
        # Find k nearest neighbors
        neighbors, distance_calcs = self.linear_knn_search(query_point, k)
        
        print("Distance calculations:")
        for i, (point, distance) in enumerate(neighbors):
            print(f"  {i+1}. {point} - Distance: {distance:.3f}")
        
        print(f"\nTotal distance calculations: {distance_calcs}")
        
        # Create a simple ASCII visualization
        print("\nSimple 2D Visualization:")
        print("Q = Query point, * = Data point, # = K-nearest neighbors")
        
        # Find bounds
        all_points = self.data_points + [query_point]
        min_x = min(p.coordinates[0] for p in all_points)
        max_x = max(p.coordinates[0] for p in all_points)
        min_y = min(p.coordinates[1] for p in all_points)
        max_y = max(p.coordinates[1] for p in all_points)
        
        # Create grid
        grid_size = 20
        grid = [[' ' for _ in range(grid_size)] for _ in range(grid_size)]
        
        # Map points to grid
        def map_to_grid(x, y):
            grid_x = int((x - min_x) / (max_x - min_x + 0.001) * (grid_size - 1))
            grid_y = int((y - min_y) / (max_y - min_y + 0.001) * (grid_size - 1))
            return grid_x, grid_y
        
        # Mark data points
        for point in self.data_points:
            gx, gy = map_to_grid(point.coordinates[0], point.coordinates[1])
            grid[grid_size - 1 - gy][gx] = '*'
        
        # Mark k-nearest neighbors
        neighbor_points = [point for point, _ in neighbors]
        for point in neighbor_points:
            gx, gy = map_to_grid(point.coordinates[0], point.coordinates[1])
            grid[grid_size - 1 - gy][gx] = '#'
        
        # Mark query point
        qx, qy = map_to_grid(query_point.coordinates[0], query_point.coordinates[1])
        grid[grid_size - 1 - qy][qx] = 'Q'
        
        # Print grid
        for row in grid:
            print(''.join(row))
    
    def compare_distance_metrics(self, query_point: Point, k: int):
        """Compare different distance metrics"""
        print("=" * 60)
        print("DISTANCE METRICS COMPARISON")
        print("=" * 60)
        
        metrics = ['euclidean', 'manhattan', 'chebyshev']
        
        print(f"Query point: {query_point}")
        print(f"K = {k}")
        print()
        
        for metric in metrics:
            print(f"{metric.upper()} Distance:")
            neighbors, _ = self.linear_knn_search(query_point, k, metric)
            
            for i, (point, distance) in enumerate(neighbors[:5]):  # Show top 5
                print(f"  {i+1}. {point} - Distance: {distance:.3f}")
            print()
    
    def performance_analysis(self):
        """Analyze performance with different dataset sizes"""
        print("=" * 60)
        print("KNN SEARCH - PERFORMANCE ANALYSIS")
        print("=" * 60)
        
        # Save original data
        original_data = self.data_points.copy()
        
        sizes = [100, 500, 1000, 5000, 10000]
        dimensions = [2, 5, 10]
        
        for dim in dimensions:
            print(f"\n{dim}D Space Analysis:")
            print("Dataset Size | K | Distance Calcs | Time (ms) | Avg Distance")
            print("-" * 65)
            
            for size in sizes:
                # Generate random dataset
                self.data_points = []
                for _ in range(size):
                    coords = [random.uniform(0, 100) for _ in range(dim)]
                    point = Point(coords, random.choice(['A', 'B', 'C']))
                    self.data_points.append(point)
                
                # Random query point
                query_coords = [random.uniform(0, 100) for _ in range(dim)]
                query_point = Point(query_coords)
                
                k = min(5, size)
                
                # Measure performance
                start_time = time.perf_counter()
                neighbors, distance_calcs = self.linear_knn_search(query_point, k)
                end_time = time.perf_counter()
                
                avg_distance = sum(dist for _, dist in neighbors) / len(neighbors)
                execution_time = (end_time - start_time) * 1000
                
                print(f"{size:11} | {k:1} | {distance_calcs:12} | {execution_time:8.4f} | {avg_distance:10.3f}")
        
        # Restore original data
        self.data_points = original_data
    
    def demonstrate_classification(self):
        """Demonstrate KNN classification"""
        print("=" * 60)
        print("KNN CLASSIFICATION DEMONSTRATION")
        print("=" * 60)
        
        # Create a simple 2D classification dataset
        self.data_points = []
        
        # Class A points (bottom-left cluster)
        for _ in range(20):
            x = random.uniform(0, 30)
            y = random.uniform(0, 30)
            self.data_points.append(Point([x, y], 'Class_A'))
        
        # Class B points (top-right cluster)
        for _ in range(20):
            x = random.uniform(70, 100)
            y = random.uniform(70, 100)
            self.data_points.append(Point([x, y], 'Class_B'))
        
        # Class C points (middle cluster)
        for _ in range(15):
            x = random.uniform(40, 60)
            y = random.uniform(40, 60)
            self.data_points.append(Point([x, y], 'Class_C'))
        
        print(f"Created dataset with {len(self.data_points)} labeled points")
        print("Class A: bottom-left cluster")
        print("Class B: top-right cluster") 
        print("Class C: middle cluster")
        print()
        
        # Test classification with different query points
        test_points = [
            Point([15, 15], "Expected: Class_A"),
            Point([85, 85], "Expected: Class_B"),
            Point([50, 50], "Expected: Class_C"),
            Point([35, 35], "Expected: Class_A or C"),
            Point([65, 65], "Expected: Class_B or C")
        ]
        
        for k in [1, 3, 5, 7]:
            print(f"Classification with K={k}:")
            print("-" * 40)
            
            for query_point in test_points:
                predicted_label, confidence = self.classify(query_point, k)
                
                print(f"Query: {query_point}")
                print(f"  Predicted: {predicted_label}")
                print(f"  Confidence: {confidence}")
                print()
            
            print()
    
    def analyze_k_selection(self):
        """Analyze the effect of different K values"""
        print("=" * 60)
        print("K VALUE SELECTION ANALYSIS")
        print("=" * 60)
        
        # Create test dataset with known classification
        test_point = Point([25, 25])
        
        print(f"Test point: {test_point}")
        print(f"Dataset size: {len(self.data_points)}")
        print()
        
        k_values = [1, 3, 5, 7, 9, 11, 15, 21]
        
        print("K Value | Predicted Class | Confidence | Neighbors")
        print("-" * 55)
        
        for k in k_values:
            if k <= len(self.data_points):
                predicted, confidence = self.classify(test_point, k)
                neighbors, _ = self.linear_knn_search(test_point, k)
                
                neighbor_labels = [p.label for p, _ in neighbors if p.label]
                label_summary = Counter(neighbor_labels)
                
                print(f"{k:7} | {predicted:13} | {max(confidence.values()):.3f}     | {dict(label_summary)}")
        
        print(f"\nK Selection Guidelines:")
        print(f"- Odd K values avoid ties in binary classification")
        print(f"- Small K: More sensitive to noise, complex decision boundary")
        print(f"- Large K: Smoother decision boundary, may ignore local patterns")
        print(f"- Typical choice: K = √n where n is dataset size")
        print(f"- For this dataset: recommended K ≈ {int(math.sqrt(len(self.data_points)))}")
    
    def complexity_analysis(self):
        """Analyze time and space complexity"""
        print("=" * 60)
        print("KNN COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        print("Linear KNN Search:")
        print("- Time Complexity: O(n·d·k)")
        print("  - n: number of data points")
        print("  - d: dimensionality")
        print("  - k: number of nearest neighbors")
        print("- Space Complexity: O(n·d)")
        print("  - Store all data points")
        print()
        
        print("Optimization Techniques:")
        print("1. KD-Tree: O(log n) average case for low dimensions")
        print("2. Ball Tree: Better for high dimensions")
        print("3. LSH (Locality Sensitive Hashing): Approximate but fast")
        print("4. Parallel processing: Distribute distance calculations")
        print()
        
        print("When to use KNN:")
        print("+ Simple and intuitive algorithm")
        print("+ No assumptions about data distribution")
        print("+ Works well with small datasets")
        print("+ Good for both classification and regression")
        print()
        print("- Computationally expensive for large datasets")
        print("- Sensitive to irrelevant features")
        print("- Requires feature scaling")
        print("- Storage intensive (lazy learning)")

def main():
    knn = KNNSearch()
    
    # Create sample 2D dataset
    random.seed(42)  # For reproducible results
    
    # Generate random 2D points with labels
    for _ in range(30):
        x = random.uniform(0, 100)
        y = random.uniform(0, 100)
        
        # Assign labels based on regions
        if x < 50 and y < 50:
            label = "Red"
        elif x > 50 and y > 50:
            label = "Blue"
        else:
            label = "Green"
        
        point = Point([x, y], label)
        knn.add_point(point)
    
    # Test query point
    query_point = Point([25.0, 75.0])
    
    # Demonstrations
    knn.visualize_2d_search(query_point, 5)
    print("\n")
    
    knn.compare_distance_metrics(query_point, 3)
    print("\n")
    
    knn.demonstrate_classification()
    print("\n")
    
    knn.analyze_k_selection()
    print("\n")
    
    knn.performance_analysis()
    print("\n")
    
    knn.complexity_analysis()

if __name__ == "__main__":
    main()
