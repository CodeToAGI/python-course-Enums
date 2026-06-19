from enum import Enum, Flag, auto


class DoorState(Enum):
    LOCKED = auto()
    CLOSED = auto()
    OPEN = auto()


# Which states each state is allowed to move to
TRANSITIONS = {
    DoorState.LOCKED: [DoorState.CLOSED],
    DoorState.CLOSED: [DoorState.LOCKED, DoorState.OPEN],
    DoorState.OPEN:   [DoorState.CLOSED],
}


def transition(current: DoorState, target: DoorState) -> DoorState:
    if target not in TRANSITIONS[current]:
        raise ValueError(f"Cannot go from {current.name} to {target.name}")
    return target


# Bonus — combinable extra states via Flag
class DoorFlag(Flag):
    NONE    = 0
    ALARMED = auto()
    BOLTED  = auto()


if __name__ == "__main__":
    state = DoorState.LOCKED
    state = transition(state, DoorState.CLOSED)
    state = transition(state, DoorState.OPEN)
    print(state.name)  # OPEN

    flags = DoorFlag.ALARMED | DoorFlag.BOLTED
    print(DoorFlag.ALARMED in flags)  # True
    print(DoorFlag.BOLTED in flags)   # True

    try:
        transition(DoorState.LOCKED, DoorState.OPEN)
    except ValueError as e:
        print(e)  # Cannot go from LOCKED to OPEN
        
