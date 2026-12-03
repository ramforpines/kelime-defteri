import re
def exs(t):
    out=[]
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items():
                if k in('quiz','dq'):continue
                walk(v)
        elif isinstance(x,list):
            if len(x)>=2 and all(isinstance(y,str) for y in x[:2]) and re.search(r'[A-Za-z]',x[0]) and not re.search('[çğıöşüÇĞİÖŞÜ]',x[0]):out.append(x[0])
            for y in x:walk(y)
    walk(t);return out
