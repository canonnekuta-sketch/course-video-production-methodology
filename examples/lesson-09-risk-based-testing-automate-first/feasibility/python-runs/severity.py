"""Bounded teaching model, not a native mobile test."""
risks=[("playback",5,4),("login",5,3),("colour preference",1,2),("button flicker",2,4),("saved data lost",5,1)]
for name,impact,likelihood in sorted(risks,key=lambda r:r[1]*r[2],reverse=True):
    print(name,impact,"x",likelihood,"=",impact*likelihood)
