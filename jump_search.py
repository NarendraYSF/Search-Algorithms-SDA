"""
Jump Search Algorithm Implementation
Time Complexity: O(√n)
Space Complexity: O(1)
"""

import time
import random
import math
from typing import List, Tuple, Optional

class JumpSearch:
    def __init__(self):
        self.comparisons = 0
        self.jumps = 0
    
    def search(self, arr: List[int], target: int, step: int = None) -> Tuple[Optional[int], int, int]:
        """
        Perform jump search on sorted array
        Returns: (index, number_of_comparisons, number_of_jumps)
        """
        self.comparisons = 0
        self.jumps = 0
        n = len(arr)
        
        # Calculate optimal step size if not provided
        if step is None:
            step = int(math.sqrt(n))
        
        # Find the block where element is present
        prev = 0
        while arr[min(step, n) - 1] < target:
            self.comparisons += 1
            self.jumps += 1
            prev = step
            step += int(math.sqrt(n))
            if prev >= n:
                return None, self.comparisons, self.jumps
        
        # Linear search in the identified block
        while arr[prev] < target:
            self.comparisons += 1
            prev += 1
            if prev == min(step, n):
                return None, self.comparisons, self.jumps
        
        self.comparisons += 1
        if arr[prev] == target:
            return prev, self.comparisons, self.jumps
        
        return None, self.comparisons, self.jumps
    
    def search_with_custom_step(self, arr: List[int], target: int, step: int) -> Tuple[Optional[int], int, int]:
        """Jump search with custom step size"""
        self.comparisons = 0
        self.jumps = 0
        n = len(arr)
        
        # Find the block where element is present
        prev = 0
        while prev < n and arr[min(prev + step - 1, n - 1)] < target:
            self.comparisons += 1
            self.jumps += 1
            prev += step
            if prev >= n:
                return None, self.comparisons, self.jumps
        
        # Linear search in the identified block
        end = min(prev + step, n)
        for i in range(prev, end):
            self.comparisons += 1
            if arr[i] == target:
                return i, self.comparisons, self.jumps
            if arr[i] > target:
                break
        
        return None, self.comparisons, self.jumps
    
    def simulate_optimal_step(self, size: int = 100):
        """Demonstrate optimal step size calculation"""
        print("=" * 60)
        print("JUMP SEARCH - OPTIMAL STEP SIZE SIMULATION")
        print("=" * 60)
        
        arr = list(range(1, size + 1))
        target = arr[size * 3 // 4]  # Target at 75% position
        optimal_step = int(math.sqrt(size))
        
        print(f"Array size: {size}")
        print(f"Target: {target} at index {target - 1}")
        print(f"Optimal step size: √{size} = {optimal_step}")
        print()
        
        # Test different step sizes
        step_sizes = [
            optimal_step // 2,
            optimal_step,
            optimal_step * 2,
            size // 10,
            size // 5
        ]
        
        print("Step Size | Comparisons | Jumps | Total Operations | Time (ms)")
        print("-" * 65)
        
        for step in step_sizes:
            if step == 0:
                continue
                
            start_time = time.perf_counter()
            index, comparisons, jumps = self.search_with_custom_step(arr, target, step)
            end_time = time.perf_counter()
            
            total_ops = comparisons + jumps
            execution_time = (end_time - start_time) * 1000
            
            optimal_marker = " (OPTIMAL)" if step == optimal_step else ""
            print(f"{step:9} | {comparisons:11} | {jumps:5} | {total_ops:15} | {execution_time:8.4f}{optimal_marker}")
        
        print(f"\nWhy √n is optimal:")
        print(f"- Jump phase: √n jumps of size √n = √n comparisons")
        print(f"- Linear phase: At most √n comparisons in the block")
        print(f"- Total: √n + √n = 2√n = O(√n)")
    
    def visualize_search_process(self, arr: List[int], target: int):
        """Visualize the jump search process"""
        print("=" * 60)
        print(f"JUMP SEARCH VISUALIZATION - Searching for {target}")
        print("=" * 60)
        
        n = len(arr)
        step = int(math.sqrt(n))
        
        print(f"Array: {arr}")
        print(f"Step size: {step}")
        print()
        
        # Jump phase
        print("JUMP PHASE:")
        prev = 0
        jump_count = 1
        
        while prev < n and arr[min(prev + step - 1, n - 1)] < target:
            end_pos = min(prev + step - 1, n - 1)
            
            # Create visual representation
            visual = [' '] * n
            for i in range(prev, min(prev + step, n)):
                visual[i] = '▢'
            visual[end_pos] = '●'
            
            print(f"Jump {jump_count}:")
            print(f"  Check position {end_pos}: arr[{end_pos}] = {arr[end_pos]}")
            print(f"  {arr[end_pos]} < {target}? {'Yes' if arr[end_pos] < target else 'No'}")
            print(f"  Visual: {''.join(visual)}")
            print(f"  Array:  {' '.join(f'{x:2}' for x in arr)}")
            print()
            
            if arr[end_pos] >= target:
                break
                
            prev += step
            jump_count += 1
        
        # Linear search phase
        print("LINEAR SEARCH PHASE:")
        start_linear = prev
        end_linear = min(prev + step, n)
        
        visual = [' '] * n
        for i in range(start_linear, end_linear):
            visual[i] = '▢'
        
        print(f"Search in block [{start_linear}, {end_linear-1}]:")
        print(f"Visual: {''.join(visual)}")
        print(f"Array:  {' '.join(f'{x:2}' for x in arr)}")
        print()
        
        for i in range(start_linear, end_linear):
            print(f"Check position {i}: arr[{i}] = {arr[i]}")
            if arr[i] == target:
                print(f"✓ Found {target} at index {i}!")
                return
            elif arr[i] > target:
                print(f"✗ {target} not found (would be between indices {i-1} and {i})")
                return
        
        print(f"✗ {target} not found in the array")
    
    def compare_step_sizes_detailed(self, size: int = 64):
        """Detailed comparison of different step sizes"""
        print("=" * 60)
        print("JUMP SEARCH - STEP SIZE COMPARISON")
        print("=" * 60)
        
        arr = list(range(size))
        
        # Test targets at different positions
        test_positions = [0, size//4, size//2, 3*size//4, size-1]
        optimal_step = int(math.sqrt(size))
        
        step_sizes = [2, 4, optimal_step, optimal_step*2, size//4]
        
        print(f"Array size: {size}, Optimal step: {optimal_step}")
        print()
        
        for pos in test_positions:
            target = arr[pos]
            print(f"Target: {target} at position {pos} ({pos/size*100:.0f}% through array)")
            print("Step | Jumps | Linear | Total | Efficiency")
            print("-" * 45)
            
            for step in step_sizes:
                if step == 0:
                    continue
                    
                index, comparisons, jumps = self.search_with_custom_step(arr, target, step)
                linear_comparisons = comparisons - jumps
                total_ops = jumps + linear_comparisons
                efficiency = 100 * optimal_step**2 / (total_ops * optimal_step) if total_ops > 0 else 0
                
                optimal_marker = "*" if step == optimal_step else " "
                print(f"{step:4}{optimal_marker}| {jumps:5} | {linear_comparisons:6} | {total_ops:5} | {efficiency:8.1f}%")
            print()
    
    def complexity_analysis(self):
        """Analyze time complexity with different array sizes"""
        print("=" * 60)
        print("JUMP SEARCH - COMPLEXITY ANALYSIS")
        print("=" * 60)
        
        sizes = [100, 400, 900, 1600, 2500, 10000]
        
        print("Array Size | √n  | Avg Comparisons | Max Comparisons | Time (ms)")
        print("-" * 70)
        
        for size in sizes:
            arr = list(range(size))
            sqrt_n = int(math.sqrt(size))
            total_comparisons = 0
            max_comparisons = 0
            total_time = 0
            
            # Test multiple searches
            for _ in range(50):
                target = random.randint(0, size-1)
                start_time = time.perf_counter()
                _, comparisons, jumps = self.search(arr, target)
                end_time = time.perf_counter()
                
                total_comparisons += comparisons
                max_comparisons = max(max_comparisons, comparisons)
                total_time += (end_time - start_time)
            
            avg_comparisons = total_comparisons / 50
            avg_time = (total_time / 50) * 1000
            
            print(f"{size:10} | {sqrt_n:3} | {avg_comparisons:13.1f} | {max_comparisons:13} | {avg_time:8.4f}")
        
        print("\nComplexity Analysis:")
        print("- Best Case: O(1) - Element found at first jump")
        print("- Average Case: O(√n) - Element found after √n jumps + √n linear search")
        print("- Worst Case: O(√n) - Element at end of block or not found")
        print("- Space Complexity: O(1) - Constant space usage")
        print("- Prerequisite: Array must be sorted")
        print("- Optimal step size: √n minimizes total comparisons")

def main():
    jump_search = JumpSearch()
    
    # Run simulations
    jump_search.simulate_optimal_step()
    print("\n")
    
    # Visualize search process
    test_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]
    jump_search.visualize_search_process(test_array, 19)
    print("\n")
    jump_search.visualize_search_process(test_array, 8)
    print("\n")
    
    jump_search.compare_step_sizes_detailed()
    print("\n")
    jump_search.complexity_analysis()

if __name__ == "__main__":
    main()
