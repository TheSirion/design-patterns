class Memento:
    def __init__(self, state: str) -> None:
        self._state = state

    def get_state(self) -> None:
        return self._state
        
class Editor:
    def __init__(self) -> None:
        self._text = ""

    def print(self) -> None:
        print(self._text)

    def type_text(self, text: str):
        self._text = text
        print(text)

    def save(self) -> Memento:
        return Memento(self._text)

    def restore(self, memento: Memento) -> None:
        self._text = memento.get_state()

class History: 
    def __init__(self) -> None:
        self._history: list[Memento] = []

    def push(self, memento: Memento) -> None:
        self._history.append(memento)
        print("history length: ", len(self._history))

    def pop(self) -> list[Memento]:
        return self._history.pop() if len(self._history) > 0 else None

if __name__ == "__main__":
    editor = Editor()
    history = History()

    editor.type_text("Oie!")
    history.push(editor.save())

    editor.type_text("Oizinho!")
    history.push(editor.save())

    editor.print()
    
    previous = history.pop()
    if previous:
        editor.restore(previous)

    editor.print()
    