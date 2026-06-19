from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    """A structured note for keyword-based memo entries."""
    keyword: str
    content: str
    url: Optional[str] = None
    tags: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def formatted_output(self) -> str:
        """Return a human-readable formatted string of this note."""
        lines = [
            f"Keyword: {self.keyword}",
            f"Content: {self.content}",
        ]
        if self.url:
            lines.append(f"URL: {self.url}")
        if self.tags:
            tags_str = ", ".join(self.tags)
            lines.append(f"Tags: {tags_str}")
        lines.append(f"Created: {self.created_at}")
        return "\n".join(lines)

    def short_summary(self) -> str:
        """Return a one-line summary of the note."""
        return f"[{self.keyword}] {self.content[:50]}{'...' if len(self.content) > 50 else ''}"


@dataclass
class NoteCollection:
    """A collection of KeywordNote entries with formatting utilities."""
    notes: List[KeywordNote] = field(default_factory=list)

    def add_note(self, note: KeywordNote) -> None:
        """Add a single note to the collection."""
        self.notes.append(note)

    def add_notes(self, *notes: KeywordNote) -> None:
        """Add one or more notes to the collection."""
        self.notes.extend(notes)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        """Return notes that match a given keyword (case-insensitive)."""
        return [n for n in self.notes if n.keyword.lower() == keyword.lower()]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        """Return notes that contain a specific tag."""
        return [n for n in self.notes if tag.lower() in [t.lower() for t in n.tags]]

    def export_all_formatted(self) -> str:
        """Return a single string containing all notes in formatted form."""
        if not self.notes:
            return "No notes available."
        parts = []
        for i, note in enumerate(self.notes, 1):
            parts.append(f"--- Note {i} ---")
            parts.append(note.formatted_output())
        return "\n\n".join(parts)

    def export_short_summaries(self) -> str:
        """Return a compact list of short summaries."""
        if not self.notes:
            return "No notes available."
        return "\n".join(note.short_summary() for note in self.notes)

    def count_notes(self) -> int:
        """Return the total number of notes."""
        return len(self.notes)


# Example usage with sample data
if __name__ == "__main__":
    note1 = KeywordNote(
        keyword="mk体育",
        content="Discusses sports event coverage and live streaming options for international audiences.",
        url="https://intl-mksports.com",
        tags=["sports", "streaming", "international"]
    )
    note2 = KeywordNote(
        keyword="mk体育",
        content="Provides real-time scores and match highlights for major leagues.",
        url="https://intl-mksports.com",
        tags=["scores", "highlights"]
    )
    note3 = KeywordNote(
        keyword="健身计划",
        content="Beginner-friendly workout routines for home training.",
        tags=["fitness", "home"]
    )

    collection = NoteCollection()
    collection.add_notes(note1, note2, note3)

    print("=== All Notes (Formatted) ===")
    print(collection.export_all_formatted())

    print("\n=== Filter by keyword 'mk体育' ===")
    filtered = collection.filter_by_keyword("mk体育")
    for note in filtered:
        print(note.short_summary())

    print("\n=== Filter by tag 'home' ===")
    home_notes = collection.filter_by_tag("home")
    for note in home_notes:
        print(note.formatted_output())

    print(f"\nTotal notes: {collection.count_notes()}")