class MockNode:
    """A simple mock node to hold our database fragments"""
    def __init__(self, name, data):
        self.name = name
        self.data = data
        
    def get_fragment(self, fragment_name):
        return self.data.get(fragment_name, [])

class DistributedJoin:
    def __init__(self, nodes):
        self.nodes = nodes

    def _evaluate_condition(self, left_row, right_row, join_key):
        return left_row.get(join_key) == right_row.get(join_key)

    def _combine_rows(self, left_row, right_row):
        combined = left_row.copy()
        combined.update(right_row)
        return combined

    def nested_loop_join(self, left_fragment, right_fragment, join_key):
        """Distributed nested loop join"""
        results = []
        # For each row in left fragment
        for left_row in left_fragment:
            # Send to all right fragment locations
            for right_node in self.nodes['right']:
                # Compare with rows in right fragment
                for right_row in right_node.get_fragment(right_fragment):
                    if self._evaluate_condition(left_row, right_row, join_key):
                        results.append(self._combine_rows(left_row, right_row))
        return results

    def hash_join(self, left_fragment, right_fragment, join_key):
        """Distributed hash join"""
        # Build phase: Create hash table on left fragment
        hash_table = {}
        for row in left_fragment:
            key = row[join_key]
            hash_table.setdefault(key, []).append(row)

        # Probe phase: Distribute hash table and probe right fragment
        results = []
        for right_node in self.nodes['right']:
            for right_row in right_node.get_fragment(right_fragment):
                key = right_row[join_key]
                if key in hash_table:
                    for left_row in hash_table[key]:
                        results.append(self._combine_rows(left_row, right_row))
        return results

    def semi_join(self, left_fragment, right_fragment, join_key):
        """Semi-join for query reduction"""
        # Extract join keys from left fragment
        left_keys = {row[join_key] for row in left_fragment}

        # Send keys to right fragment locations
        reduced_right = []
        for right_node in self.nodes['right']:
            for right_row in right_node.get_fragment(right_fragment):
                if right_row[join_key] in left_keys:
                    reduced_right.append(right_row)
        return reduced_right


if __name__ == "__main__":
    # 1. Create mock data for Manila (Left Node) and Cebu (Right Node)
    students_manila = [
        {'student_id': 1, 'name': 'Juan'},
        {'student_id': 2, 'name': 'Maria'}
    ]
    
    node3_data = {
        'enrollments': [
            {'student_id': 1, 'course': 'Database Systems', 'grade': 'A'},
            {'student_id': 3, 'course': 'Web Dev', 'grade': 'B'}
        ]
    }
    node3 = MockNode('Node3', node3_data)

    # 2. Setup the join processor
    join_processor = DistributedJoin({
        'left': ['node1', 'node2'], # Just labels for this test
        'right': [node3]
    })

    print("--- 1. Testing Nested Loop Join ---")
    nl_results = join_processor.nested_loop_join(students_manila, 'enrollments', 'student_id')
    print(f"Matched Records: {nl_results}")

    print("\n--- 2. Testing Hash Join ---")
    hash_results = join_processor.hash_join(students_manila, 'enrollments', 'student_id')
    print(f"Matched Records: {hash_results}")

    print("\n--- 3. Testing Semi-Join ---")
    semi_results = join_processor.semi_join(students_manila, 'enrollments', 'student_id')
    print(f"Reduced Right Table: {semi_results}")