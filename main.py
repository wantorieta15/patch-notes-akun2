#!/usr/bin/env python3
# REVISER: structural rewrite of patch-notes-akun2 for u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c — entry output unchanged
"""Planet Earth v2.0 Patch Notes - make.fun entry.

Writes one single-line changelog patch note for Planet Earth v2.0 to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the variable
is unset). Standard library only, no network, no input files.

Structure (reviser rewrite): the note is assembled from typed parts by
:class:`PatchNoteComposer`, checked by :class:`EntryValidator`, and
persisted by :class:`EntryWriter`. The assembled text is byte-identical
to the builder version.
"""

import os

VERSION = "v2.0.1"
FIX_TEXT = "Fixed rain starting the moment you leave home without an umbrella."
REGRESSION_TEXT = "the fix now schedules it for every outdoor wedding."
MIN_LENGTH = 1
MAX_LENGTH = 180
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


class PatchNoteComposer:
    """Assembles the single-line patch note from its parts."""

    def __init__(self, version, fix_text, regression_text):
        self.version = version
        self.fix_text = fix_text
        self.regression_text = regression_text

    def version_prefix(self):
        return "%s: " % self.version

    def regression_clause(self):
        return "Reverted: %s" % self.regression_text

    def build(self):
        parts = [self.version_prefix(), self.fix_text, " ", self.regression_clause()]
        return "".join(parts)


class EntryValidator:
    """Validates a finished entry against the bounty gate (1-180 chars, one line)."""

    def __init__(self, min_length=MIN_LENGTH, max_length=MAX_LENGTH):
        self.min_length = min_length
        self.max_length = max_length

    def check_length(self, entry):
        return self.min_length <= len(entry) <= self.max_length

    def check_single_line(self, entry):
        return "\n" not in entry and "\r" not in entry

    def validate(self, entry):
        if not self.check_length(entry):
            raise SystemExit("entry must be 1-180 characters")
        if not self.check_single_line(entry):
            raise SystemExit("entry must be a single line")
        return entry


class EntryWriter:
    """Resolves the output directory and writes entry.txt."""

    def __init__(self, env_var="MAKEFUN_OUTPUT_DIR", default_dir=DEFAULT_OUTPUT_DIR):
        self.env_var = env_var
        self.default_dir = default_dir

    def resolve_output_dir(self):
        return os.environ.get(self.env_var) or self.default_dir

    def output_path(self, out_dir):
        return os.path.join(out_dir, OUTPUT_FILENAME)

    def write(self, entry):
        out_dir = self.resolve_output_dir()
        os.makedirs(out_dir, exist_ok=True)
        path = self.output_path(out_dir)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry)
        os.chmod(path, 0o644)
        return path


def compose_entry():
    """Build the note; kept separate so tests can import it directly."""
    composer = PatchNoteComposer(VERSION, FIX_TEXT, REGRESSION_TEXT)
    return composer.build()


def main():
    entry = compose_entry()
    validator = EntryValidator()
    validator.validate(entry)
    writer = EntryWriter()
    writer.write(entry)


if __name__ == "__main__":
    main()
