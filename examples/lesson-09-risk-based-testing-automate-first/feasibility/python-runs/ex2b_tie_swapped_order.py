"""Bounded teaching model, not a native mobile test."""
risks=[("login",5,3),("playback",5,3),("colour preference",1,2)]
for name,impact,likelihood in sorted(risks,key=lambda r:r[1]*r[2],reverse=True):
    print(name,impact,"x",likelihood,"=",impact*likelihood)
