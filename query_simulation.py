from ddb_simulator import DistributedQuerySimulator

# Initialize simulator
simulator = DistributedQuerySimulator(
    nodes=3,
    network_latency=100,  # ms
    bandwidth=1000,       # Mbps
    fragment_distribution='horizontal'
)

# Define sample schema
schema = {
    'students': {
        'columns': ['id', 'name', 'gpa', 'department'],
        'size': 10000,  # rows
        'fragments': 3
    },
    'courses': {
        'columns': ['id', 'title', 'credits'],
        'size': 1000,
        'fragments': 3
    }
}

# Run simulation
results = simulator.simulate_query("""
SELECT s.name, c.title
FROM students s
JOIN courses c ON s.department = 'Computer Science'
WHERE s.gpa > 3.0
""", schema)

print("Simulation Results:")
print(f"Execution Time: {results['execution_time']} ms")
print(f"Network Traffic: {results['network_traffic']} MB")
print(f"Total Cost: {results['total_cost']}")