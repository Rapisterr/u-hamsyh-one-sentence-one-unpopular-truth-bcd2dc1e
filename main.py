"""Print the entry's one sentence, exactly as written in entry.txt.

Print-only by design: the grader runs this in a read-only sandbox from
an arbitrary working directory, so the program never writes a file and
never reads from the current directory. It locates entry.txt next to
this file and prints its single line, nothing else.
"""

from pathlib import Path

print((Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip())
