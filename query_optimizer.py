class QueryOptimizer:
    def __init__(self):
        self.network_cost_per_mb = 0.1
        self.processing_cost_per_row = 0.01

    def semi_join_reduction(self, relation_a, relation_b, join_key):
        """Apply semi-join reduction"""
        # Assume 70% reduction in data size after applying the join key
        reduced_size = len(relation_b) * 0.3  
        return reduced_size

    def push_selections(self, query):
        """Push selection operations down to fragments"""
        # Placeholder for rewriting the query to be more efficient
        optimized_query = query + " -> [Optimized]"
        return optimized_query

    def calculate_cost(self, data_size_mb, transfer_distance=1):
        """Calculate total query cost"""
        transfer_cost = data_size_mb * self.network_cost_per_mb * transfer_distance
        processing_cost = data_size_mb * 1000 * self.processing_cost_per_row  # Assuming 1000 rows per MB
        
        return {
            'transfer_cost': transfer_cost,
            'processing_cost': processing_cost,
            'total_cost': transfer_cost + processing_cost
        }

    def compare_plans(self, original_plan, optimized_plan):
        """Compare execution plans"""
        original_cost = self.calculate_cost(original_plan['data_size'])
        optimized_cost = self.calculate_cost(optimized_plan['data_size'])
        
        improvement = ((original_cost['total_cost'] - optimized_cost['total_cost']) 
                      / original_cost['total_cost']) * 100
        
        return {
            'original': original_cost,
            'optimized': optimized_cost,
            'improvement_percent': improvement
        }


if __name__ == "__main__":
    optimizer = QueryOptimizer()
    original_size = 100  # representing 100 MB of data
    
    # We pass a dummy list of 100 items to represent our second table (relation_b)
    dummy_relation_b = list(range(100))
    optimized_size = optimizer.semi_join_reduction([], dummy_relation_b, 'student_id')
    
    comparison = optimizer.compare_plans(
        {'data_size': original_size},
        {'data_size': optimized_size}
    )
    
    print("--- Query Optimization Results ---")
    print(f"Original Data Size: {original_size} MB")
    print(f"Optimized Data Size: {optimized_size} MB")
    print(f"Original Total Cost: {comparison['original']['total_cost']}")
    print(f"Optimized Total Cost: {comparison['optimized']['total_cost']}")
    print(f"Improvement: {comparison['improvement_percent']:.2f}%")