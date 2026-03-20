def choose_action(question: str) -> tuple[str, str]:
    normalized = question.lower()

    if "top" in normalized and "product" in normalized:
        return (
            "The user wants the highest-performing products, so I should aggregate revenue by product.",
            "top_products",
        )
    if "category" in normalized:
        return (
            "The user is asking for a category-level summary, so I should group revenue by category.",
            "revenue_by_category",
        )
    if "average revenue" in normalized or "mean revenue" in normalized:
        return (
            "The user wants the average order revenue, so I should calculate the revenue mean.",
            "average_revenue_per_order",
        )
    if "region" in normalized:
        return (
            "The user is asking about regions, so I should summarize revenue by region.",
            "revenue_by_region",
        )
    return (
        "I should inspect the dataset first so I can answer safely.",
        "dataset_overview",
    )
