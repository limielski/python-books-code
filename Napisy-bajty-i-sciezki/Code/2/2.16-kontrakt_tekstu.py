from dataclasses import dataclass


@dataclass(frozen=True)
class DecodingProblem:
    start: int
    end: int
    data: bytes
    reason: str


def pack_label(label: str) -> bytes:
    return label.encode("utf-8", errors="strict")


def read_label(payload: bytes) -> str:
    return payload.decode("utf-8", errors="strict")


def inspect_label(payload: bytes) -> str | DecodingProblem:
    try:
        return read_label(payload)
    except UnicodeDecodeError as error:
        return DecodingProblem(
            error.start, error.end, payload[error.start:error.end], error.reason
        )


def preview_label(payload: bytes) -> str:
    return payload.decode("utf-8", errors="replace")
