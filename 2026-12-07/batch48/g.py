import re,sys
t=open(sys.argv[1]).read()
for pat in sys.argv[2:]:
    for m in list(re.finditer(pat,t))[:6]:
        print('>>',t[max(0,m.start()-300):m.end()+500]);print()
