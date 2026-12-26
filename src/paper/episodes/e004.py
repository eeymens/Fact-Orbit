"""004: a blue sunset, on Mars."""
from ..kit import *
from ..props import *
EP={'voice': 'af_bella', 'speed': 1.08, 'mood': 'wonder', 'seed': 404}
SAY=[("Something is wrong with this sunset. It's blue.", 0.3), ("No, nothing's broken. You're on Mars.", 0.3), ('A rover called Curiosity took photos of one in April 2015.', 0.25), ('The air there is full of very fine dust. Blue light slips through, and stays close to the Sun.', 0.2), ('The other colors scatter wide, so the rest of the sky glows yellow and orange.', 0.3), ("On Earth, you chase the red sunset. On Mars, you'd chase the blue one.", 0.35), ('Which planet should we visit next? Tell me in the comments.', 0.45)]
CAP=''
SHOTS=[]
DARK=set()
WIPE={}
def SOUND(): return []
