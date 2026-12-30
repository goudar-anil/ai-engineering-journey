import numpy as np
def calculate_cost(documents: list[dict], cost_per_page: int = 5) -> dict:
    if len(documents) == 0:
        raise ValueError("Documents list cannot be empty")
    # 1. extract all pages in np list
    pages = np.array(list(map(lambda doc: doc["pages"], documents)))
    # 2 . cost array
    costs = pages * cost_per_page
    total_cost = np.sum(costs)
    average_cost = np.mean(costs)
    return {
        "individual_costs": costs,
        "total_cost": total_cost,
        "average_cost": average_cost
    }
