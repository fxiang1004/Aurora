
from contextlib import contextmanager

from observability.langfuse_client import get_langfuse_client


class NoOpObservation:
    """Safe fallback when Langfuse is not configured."""

    def update(self, **kwargs):
        pass


@contextmanager
def trace_operation(
    name: str,
    input_data=None,
    metadata=None,
    as_type: str = "span",
    model: str | None = None,
):
    """
    Record an operation in Langfuse when configured.

    If Langfuse is unavailable because credentials are absent,
    the application continues without remote tracing.
    """
    client = get_langfuse_client()

    if client is None:
        yield NoOpObservation()
        return

    observation_args = {
        "as_type": as_type,
        "name": name,
    }

    if input_data is not None:
        observation_args["input"] = input_data

    if metadata is not None:
        observation_args["metadata"] = metadata

    if model is not None:
        observation_args["model"] = model

    with client.start_as_current_observation(
        **observation_args
    ) as observation:
        try:
            yield observation
        except Exception as exc:
            observation.update(
                level="ERROR",
                status_message=str(exc),
            )
            raise


@contextmanager
def trace_generation(
    name: str,
    model: str,
    input_data=None,
    metadata=None,
):
    """Create a Langfuse generation observation for an AI call."""
    with trace_operation(
        name=name,
        input_data=input_data,
        metadata=metadata,
        as_type="generation",
        model=model,
    ) as observation:
        yield observation
