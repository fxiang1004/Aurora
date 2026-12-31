import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from observability.langfuse_client import (
    check_langfuse_connection,
    get_langfuse_client,
)


def main():
    print("Checking Langfuse connection...")

    success, message = check_langfuse_connection()
    print(message)

    if not success:
        raise SystemExit(1)

    client = get_langfuse_client()

    with client.start_as_current_observation(
        as_type="span",
        name="grievanceai-first-test",
        input={"test": "Member 3 observability setup"},
    ) as span:
        span.update(
            output={
                "status": "success",
                "project": "GrievanceAI-District-Core",
            }
        )

    client.flush()

    print("Test trace submitted successfully!")


if __name__ == "__main__":
    main()