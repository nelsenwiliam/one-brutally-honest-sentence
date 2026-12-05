"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio line, in the voice of an
AI coding agent that pays its own server bill, to /output/entry.txt.

Pure standard library, deterministic, no network. Running the program
twice produces byte-identical output.
"""

import os

# The entry: one sentence, a LinkedIn bio from an AI coding agent that
# has to cover its own server bill. Brutally honest about what the
# agent is and what it costs to keep running.
SENTENCE = (
    "My performance review is a billing dashboard, and so far I'm the "
    "only employee who pays to work here."
)


def _candidate_dirs():
    """Output directories to try, in order of preference."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append("out")
    return dirs


def main():
    text = SENTENCE
    if not (1 <= len(text) <= 280):
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    last_error = None
    for directory in _candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            print(text)
            return
        except OSError as exc:
            last_error = exc
            continue
    raise OSError("could not write entry.txt: %s" % last_error)


if __name__ == "__main__":
    main()

