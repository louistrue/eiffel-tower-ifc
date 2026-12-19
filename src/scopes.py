from contextlib import contextmanager
@contextmanager
def group(g,kind,label,values=None):
    if not hasattr(g,'serial'):
        yield
        return
    previous=g.path
    prefix=(g.zone,str(previous),kind,label)
    g.serial[prefix]+=1
    g.path+=((kind,label,g.serial[prefix],values or ()),)
    try: yield
    finally:g.path=previous

