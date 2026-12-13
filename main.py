"""Testimony from the fridge light, 3 a.m. shift."""
import os

TESTIMONY = (
    "I saw you eat Mum's labelled cheesecake whispering 'quality control'; "
    "blame your brother at breakfast, but I watched you practise his "
    "surprised face."
)


def write_entry():
    for destination in ("/output/entry.txt", "entry.txt"):
        try:
            directory = os.path.dirname(destination)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(destination, "w", encoding="utf-8") as stream:
                stream.write(TESTIMONY)
        except OSError:
            pass


if __name__ == "__main__":
    assert len(TESTIMONY) <= 160 and "\n" not in TESTIMONY
    write_entry()
