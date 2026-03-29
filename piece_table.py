#!/usr/bin/env python3
"""Piece Table - Memory-efficient text editing with original + add buffers."""
import sys

class Piece:
    def __init__(self, source, start, length):
        self.source = source; self.start = start; self.length = length

class PieceTable:
    def __init__(self, text=""):
        self.original = text; self.add_buf = ""
        self.pieces = [Piece("original", 0, len(text))] if text else []
    def _buffer(self, source):
        return self.original if source == "original" else self.add_buf
    def text(self):
        parts = []
        for p in self.pieces:
            buf = self._buffer(p.source)
            parts.append(buf[p.start:p.start+p.length])
        return "".join(parts)
    def length(self):
        return sum(p.length for p in self.pieces)
    def insert(self, pos, text):
        add_start = len(self.add_buf); self.add_buf += text
        new_piece = Piece("add", add_start, len(text))
        offset = 0
        for i, p in enumerate(self.pieces):
            if offset + p.length >= pos:
                local = pos - offset
                if local == 0:
                    self.pieces.insert(i, new_piece)
                elif local == p.length:
                    self.pieces.insert(i + 1, new_piece)
                else:
                    left = Piece(p.source, p.start, local)
                    right = Piece(p.source, p.start + local, p.length - local)
                    self.pieces[i:i+1] = [left, new_piece, right]
                return
            offset += p.length
        self.pieces.append(new_piece)
    def delete(self, pos, count):
        start = pos; end = pos + count; offset = 0; new_pieces = []
        for p in self.pieces:
            p_start = offset; p_end = offset + p.length
            if p_end <= start or p_start >= end:
                new_pieces.append(p)
            elif p_start >= start and p_end <= end:
                pass
            elif start > p_start and end < p_end:
                new_pieces.append(Piece(p.source, p.start, start - p_start))
                new_pieces.append(Piece(p.source, p.start + (end - p_start), p_end - end))
            elif start > p_start:
                new_pieces.append(Piece(p.source, p.start, start - p_start))
            elif end < p_end:
                new_pieces.append(Piece(p.source, p.start + (end - p_start), p_end - end))
            offset += p.length
        self.pieces = new_pieces

def main():
    pt = PieceTable("Hello World")
    print(f"=== Piece Table ===\n")
    print(f"Init:   '{pt.text()}' ({len(pt.pieces)} pieces)")
    pt.insert(5, " Beautiful"); print(f"Insert: '{pt.text()}' ({len(pt.pieces)} pieces)")
    pt.delete(5, 10); print(f"Delete: '{pt.text()}' ({len(pt.pieces)} pieces)")
    pt.insert(5, ","); print(f"Comma:  '{pt.text()}' ({len(pt.pieces)} pieces)")
    print(f"\nOriginal buffer: '{pt.original}'")
    print(f"Add buffer:      '{pt.add_buf}'")
    print(f"Pieces: {len(pt.pieces)}, Total length: {pt.length()}")

if __name__ == "__main__":
    main()
