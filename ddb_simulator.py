# MOCK SIMULATOR
import random

class DistributedQuerySimulator:
    def __init__(self, nodes, network_latency, bandwidth, fragment_distribution):
        self.nodes = nodes
        self.network_latency = network_latency
        self.bandwidth = bandwidth
        self.fragment_distribution = fragment_distribution

    def simulate_query(self, query, schema):
        """Simulates network traffic and execution time based on schema size"""
        base_time_ms = 45.0
        total_data_mb = 0.0
        
        # Calculate fake data size based on the schema rows
        for table, info in schema.items():
            # Assume each row is roughly 100 bytes
            table_size_mb = (info['size'] * 100) / 1048576 
            total_data_mb += table_size_mb * info['fragments']
            
        # Simulate network delay and processing
        network_delay = (total_data_mb / (self.bandwidth / 8)) * 1000 # converting Mbps to MB/s, then to ms
        latency_penalty = self.network_latency * self.nodes
        
        exec_time = base_time_ms + network_delay + latency_penalty
        
        # Calculate arbitrary cost
        cost = (total_data_mb * 0.05) + (exec_time * 0.001)

        return {
            'execution_time': round(exec_time, 2),
            'network_traffic': round(total_data_mb, 2),
            'total_cost': round(cost, 4)
        }