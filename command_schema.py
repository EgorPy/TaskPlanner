from dataclasses import dataclass


@dataclass
class CommandSpec:
    min_args: int
    max_args: int
    validator: callable
