from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    prompts: tuple[str, ...]
    commands: tuple[str, ...]
    messages: tuple[str, ...]
    accepted: tuple[str, ...]
    submitted: bool


def run_service(read, write):
    accepted = []
    opened = False
    while True:
        command = read("Polecenie: ")
        if command is None:
            write("Wejście zakończone")
            return tuple(accepted), False
        if command == "open":
            opened = True
            write("Sesja otwarta")
        elif command.startswith("add ") and command[4:].strip():
            code = command[4:].strip()
            if code in accepted:
                write("Zgłoszenie już istnieje")
            else:
                accepted.append(code)
                write(f"Przyjęto {code}")
        elif command == "send":
            if opened and accepted:
                write("Zatwierdzono sesję")
                return tuple(accepted), True
            write("Najpierw otwórz sesję i dodaj zgłoszenie")
        else:
            write("Nieznane polecenie")


def capture(commands):
    stream = iter(commands)
    prompts, consumed, messages = [], [], []

    def read(prompt):
        prompts.append(prompt)
        command = next(stream, None)
        if command is not None:
            consumed.append(command)
        return command

    accepted, submitted = run_service(read, messages.append)
    return Snapshot(tuple(prompts), tuple(consumed), tuple(messages), accepted, submitted)


if __name__ == "__main__":
    commands = ("send", "add S-01", "add S-01", "open", "send", "unread")
    report = capture(commands)
    assert report.commands == commands[:-1] and report.accepted == ("S-01",)
    assert report.messages == (
        "Najpierw otwórz sesję i dodaj zgłoszenie", "Przyjęto S-01",
        "Zgłoszenie już istnieje", "Sesja otwarta", "Zatwierdzono sesję",
    )
    assert report.prompts == ("Polecenie: ",) * 5 and report.submitted
    replay = capture(commands)
    if replay != report:
        raise AssertionError("Powtórzenie zmieniło migawkę")
    independent = capture(("open", "send"))
    assert not independent.submitted and not independent.accepted
    assert independent.messages[-1] == "Wejście zakończone"
    print(report.messages, report.accepted)
