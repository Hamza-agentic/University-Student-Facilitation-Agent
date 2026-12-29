
import networkx as nx

G = nx.DiGraph()

G.add_edges_from([
    ("identify_student", "retrieve_transcript"),

    ("retrieve_transcript", "check_prerequisites"),
    ("retrieve_course", "check_prerequisites"),

    ("retrieve_transcript", "check_restrictions"),
    ("retrieve_policy", "check_restrictions"),

    ("retrieve_course", "check_availability"),
    ("retrieve_policy", "check_availability"),

    ("check_prerequisites", "determine_eligibility"),
    ("check_restrictions", "determine_eligibility"),
    ("check_availability", "determine_eligibility"),

    ("determine_eligibility", "generate_response")
])


def show_execution_order():

    print("\nVALID DAG CHECK")

    if nx.is_directed_acyclic_graph(G):

        print("Valid DAG")

        order = list(nx.topological_sort(G))

        print("Execution order:", order)

    else:
        print("Invalid dependency graph")


def show_independent_tasks():

    print("\nINDEPENDENT TASKS")

    independent = [
        "retrieve_course",
        "retrieve_policy"
    ]

    print(independent)


def test_cycle():

    print("\nCYCLE DETECTION")

    # Add an incorrect dependency
    G.add_edge(
        "generate_response",
        "identify_student"
    )

    if not nx.is_directed_acyclic_graph(G):

        print("Invalid DAG: Cycle detected")

        try:
            cycle = nx.find_cycle(G)
            print("Detected cycle:", cycle)

        except nx.NetworkXNoCycle:
            pass

    # Remove incorrect dependency
    G.remove_edge(
        "generate_response",
        "identify_student"
    )

    print("\nRemoving incorrect dependency...")

    if nx.is_directed_acyclic_graph(G):

        print("Valid DAG restored")

        print(
            "Correct execution order:",
            list(nx.topological_sort(G))
        )


if __name__ == "__main__":

    show_execution_order()

    show_independent_tasks()

    test_cycle()
