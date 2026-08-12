def generate_report(complaints):

    total = len(complaints)

    category_count = {}

    priority_count = {}

    for complaint in complaints:

        category = complaint["category"]

        priority = complaint["priority"]

        category_count[category] = category_count.get(category, 0) + 1

        priority_count[priority] = priority_count.get(priority, 0) + 1

    report = {
        "total_complaints": total,
        "category_summary": category_count,
        "priority_summary": priority_count
    }

    return report