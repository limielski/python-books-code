from collections.abc import Buffer
from struct import Struct


RECORD = Struct(">BHB")


def octets(sample: bytes) -> tuple[int, ...]:
    if type(sample) is not bytes:
        raise TypeError("oczekiwano bytes")
    return tuple(sample)


def replace_octet(sample: bytes, index: int, value: int) -> bytes:
    if type(sample) is not bytes:
        raise TypeError("oczekiwano bytes")
    if type(index) is not int or type(value) is not int:
        raise TypeError("indeks i wartość muszą być liczbami całkowitymi")
    if not 0 <= index < len(sample):
        raise IndexError(index)
    if not 0 <= value <= 255:
        raise ValueError(value)
    changed = bytearray(sample)
    changed[index] = value
    return bytes(changed)


def unpack_sample(sample: Buffer) -> tuple[int, int, int]:
    return RECORD.unpack(sample)
