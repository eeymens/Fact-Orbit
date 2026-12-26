"""002: lightning has no temperature; the air it runs through does."""
from ..kit import *
from ..props import *
EP={'voice': 'af_heart', 'speed': 1.1, 'mood': 'tense', 'seed': 402}
SAY=[("Lightning isn't hot.", 0.35), ("It has no temperature at all. It's just charge on the move.", 0.25), ('But air fights to keep it out. So the air heats up.', 0.2), ('To almost 28,000 degrees Celsius. Five times hotter than the surface of the Sun.', 0.3), ("That air bursts outward, then snaps back. And that's thunder.", 0.35), ('Count from flash to boom. Every three seconds is about one kilometer.', 0.25), ('And if you can hear it, get indoors.', 0.35), ('What should I explain next? Tell me in the comments.', 0.45)]
CAP=''
SHOTS=[]
DARK=set()
WIPE={}
def SOUND(): return []
