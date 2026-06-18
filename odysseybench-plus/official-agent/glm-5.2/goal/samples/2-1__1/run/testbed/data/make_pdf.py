# Pure Python PDF generator (no external libraries)
import zlib

def escape_text(s):
    return s.replace(\, \\).replace((, \().replace(), \))

lines = [
    (Helvetica-Bold, 16, Meeting
