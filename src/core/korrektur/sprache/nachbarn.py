"""Nachbarwörter eines Wortes: alle Schreibungen, die genau einen Handgriff (weg, ersetzt, vertauscht, eingefügt) entfernt sind."""

ABC = 'abcdefghijklmnopqrstuvwxyzäöüß'


def nachbar_woerter(w):
    """Alle Wörter, die genau einen Handgriff entfernt sind."""
    aus = set()
    for i in range(len(w) + 1):
        if i < len(w):
            aus.add(w[:i] + w[i + 1:])                          # Buchstabe weg
            for c in ABC:
                aus.add(w[:i] + c + w[i + 1:])                  # ersetzt
            if i < len(w) - 1:
                aus.add(w[:i] + w[i + 1] + w[i] + w[i + 2:])    # vertauscht
        for c in ABC:
            aus.add(w[:i] + c + w[i:])                          # eingefügt
    return aus
