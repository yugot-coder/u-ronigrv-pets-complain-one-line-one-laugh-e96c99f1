# Pets Complain, One Line, One Laugh

One line of complaint a pet cat makes about its human.

**Entry:** "He moved my sunbeam three inches left and acted like I wouldn't notice."

A small, specific grievance only a cat would file: the human shifted her
sunbeam and pretended she wouldn't notice. Animal voice, one tight line,
no setup, no filler.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

`main.py` is standard-library only. It validates the entry against the
competition gate (UTF-8, 1–140 characters, single line, not only whitespace)
before writing, then reads the file back and verifies it byte-for-byte.

## License

MIT — see LICENSE.
