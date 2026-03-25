from typing import List

def slide_in(start, end, frame, total_frames):

    progress = frame / total_frames

    x = start + (end - start) * progress

    return int(x)

def zoom():
    pass

def fade():
    pass

def bounce():
    pass

def rotate(x, y):
    pass
