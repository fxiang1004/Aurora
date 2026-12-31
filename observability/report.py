
from pathlib import Path
from datetime import datetime


def generate_evaluation_report(
    evaluation_result,
    output_path=None,
):
    """Generate a Markdown evaluation report."""

    if output_path is None:
        output_path = (
            Path(__file__).resolve().parent.parent
            / "docs"
            / "EVALUATION_REPORT.md"
        )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    accuracy = evaluation_result["accuracy"] * 100

    lines = [
        "# GrievanceAI – AI Evaluation Report",
        "",
        f"Generated: {datetime.now().isoformat(timespec='seconds')}",
        "",
        "## Overall results",
        "",
        f"- Total cases: {evaluation_result['total']}",
        f"- Correct predictions: {evaluation_result['correct']}",
        f"- Incorrect predictions: {evaluation_result['incorrect']}",
        f"- Classification accuracy: {accuracy:.2f}%",
        "",
        "## Results by language",
        "",
        "| Language | Total | Correct | Accuracy |",
        "|---|---:|---:|---:|",
    ]

    for language, result in evaluation_result["per_language"].items():
        language_accuracy = result["accuracy"] * 100

        lines.append(
            f"| {language} | {result['total']} | "
            f"{result['correct']} | {language_accuracy:.2f}% |"
        )

    lines.extend([
        "",
        "## Incorrect predictions",
        "",
    ])

    if evaluation_result["errors"]:
        for error in evaluation_result["errors"]:
            lines.append(
                f"- {error['id']} ({error['language']}): "
                f"Expected {error['expected']}, "
                f"predicted {error['predicted']}."
            )
    else:
        lines.append("No incorrect predictions in this evaluation.")

    lines.extend([
        "",
        "## Important limitation",
        "",
        "These results describe only the supplied evaluation dataset. "
        "They do not establish real-world district-wide AI accuracy.",
        "",
    ])

    output_path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )

    return output_path
