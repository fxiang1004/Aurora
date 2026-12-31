
def calculate_metrics(evaluation_result):
    """Prepare readable evaluation metrics."""

    total = evaluation_result["total"]
    correct = evaluation_result["correct"]

    return {
        "total_cases": total,
        "correct_predictions": correct,
        "incorrect_predictions": evaluation_result["incorrect"],
        "accuracy_percent": round(
            evaluation_result["accuracy"] * 100, 2
        ),
        "error_rate_percent": round(
            (1 - evaluation_result["accuracy"]) * 100, 2
        ),
        "language_metrics": evaluation_result["per_language"],
    }
