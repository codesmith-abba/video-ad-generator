import imageio
import numpy as np
from config import FPS
from .utils import to_array

class VideoBuilder:

    def __init__(self, fps=FPS) -> None:
        self.frames = []
        self.fps = fps
    
    def add_frame(self, image):
        self.frames.append(to_array(image))
    
    def export(self, filename):
        imageio.mimsave(filename, self.frames, fps=self.fps)
