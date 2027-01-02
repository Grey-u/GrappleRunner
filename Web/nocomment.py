# warns when code is hidden behind a // comment (it happened three times). Run before every build
import glob,re,sys; bad=0
for f in glob.glob('/home/claude/web/src/*.js'):
    for n,l in enumerate(open(f),1):
        m=re.search(r'(?<!:)//(.*)$',l)
        if m and (re.search(r'\}\s*\)?;?\s*$',m.group(1)) or re.search(r';\s*(const|let|if|for|return|this\.|[a-zA-Z_.]+\s*=[^=>])\s*[^ ].*;',m.group(1))): print(f.split('/')[-1],n,m.group(1)[:140]); bad=1
sys.exit(bad)
