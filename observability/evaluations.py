
def evaluate_predictions(samples, predictions):
    """
    Compare predicted categories with expected categories.

    samples: list of dataset records
    predictions: list of predicted category strings
    """
    if len(samples) != len(predictions):
        raise ValueError(
            "Number of predictions must match number of samples."
        )

    total = len(samples)

    if total == 0:
        raise ValueError("Evaluation dataset is empty.")

    correct = 0
    language_results = {}
    errors = []

    for sample, prediction in zip(samples, predictions):
        expected = sample["expected_category"]
        language = sample["language"]

        language_results.setdefault(
            language,
            {"total": 0, "correct": 0}
        )

        language_results[language]["total"] += 1

        if prediction == expected:
            correct += 1
            language_results[language]["correct"] += 1
        else:
            errors.append({
                "id": sample["id"],
                "language": language,
                "expected": expected,
                "predicted": prediction,
            })

    per_language = {}

    for language, result in language_results.items():
        per_language[language] = {
            "total": result["total"],
            "correct": result["correct"],
            "accuracy": round(
                result["correct"] / result["total"], 4
            ),
        }

    return {
        "total": total,
        "correct": correct,
        "incorrect": total - correct,
        "accuracy": round(correct / total, 4),
        "per_language": per_language,
        "errors": errors,
    }
