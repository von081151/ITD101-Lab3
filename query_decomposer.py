class QueryDecomposer:
    def __init__(self):
        # We define where our data fragments are located
        self.fragments = {
            'students': ['students_manila', 'students_cebu', 'students_davao'],
            'courses': ['courses_manila', 'courses_cebu', 'courses_davao'],
            'enrollments': ['enrollments_manila', 'enrollments_cebu', 'enrollments_davao']
        }

    def decompose_query(self, global_query):
        """Decompose global query into fragment queries"""
        decomposed = {}

        # For students fragments
        for fragment in self.fragments['students']:
            decomposed[fragment] = f"""
            SELECT student_id, name, gpa, department
            FROM {fragment}
            WHERE department = 'Computer Science' AND gpa > 3.0
            """

        # For courses fragments
        for fragment in self.fragments['courses']:
            decomposed[fragment] = f"""
            SELECT course_id, title
            FROM {fragment}
            WHERE title LIKE '%Database%'
            """

        return decomposed

    def localize_queries(self, decomposed_queries):
        """Localize queries to appropriate nodes"""
        localization_map = {
            'students_manila': 'node1',
            'students_cebu': 'node2',
            'students_davao': 'node3',
            'courses_manila': 'node1',
            'courses_cebu': 'node2',
            'courses_davao': 'node3'
        }

        localized = {}
        for fragment, query in decomposed_queries.items():
            node = localization_map.get(fragment)
            if node:
                localized[node] = localized.get(node, []) + [query]

        return localized


if __name__ == "__main__":
    decomposer = QueryDecomposer()
    
    #mock global query
    global_query = "SELECT s.name, s.gpa, c.title, e.grade FROM students s JOIN enrollments e ON s.student_id = e.student_id JOIN courses c ON e.course_id = c.course_id WHERE s.department = 'Computer Science' AND s.gpa > 3.0 AND c.title LIKE '%Database%'"
    
    print("--- 1. Decomposing Global Query ---")
    decomposed = decomposer.decompose_query(global_query)
    for fragment, query in decomposed.items():
        print(f"Fragment [{fragment}]: {query.strip()}")
        
    print("\n--- 2. Localizing Queries to Nodes ---")
    localized = decomposer.localize_queries(decomposed)
    for node, queries in localized.items():
        print(f"Node [{node}] receives {len(queries)} queries.")