from __future__ import annotations

from .graph import advance_pipeline, approve_topic
from .manager import initialize_episode


def run_demo() -> None:
    state = initialize_episode(topic="The Great Siege of Malta")
    print("Initial stage:", state.current_stage.value)

    # Move to approval gate
    state = advance_pipeline(state)
    print("At stage:", state.current_stage.value)

    # Attempt to advance without approval (should block)
    state = advance_pipeline(state)
    print("After blocked advance:", state.current_stage.value)

    # Approve and continue
    state = approve_topic(state)
    while state.current_stage.value != "complete":
        state = advance_pipeline(state)

    print("Final stage:", state.current_stage.value)
    print("Notes:")
    for note in state.notes:
        print("-", note)


if __name__ == "__main__":
    run_demo()
