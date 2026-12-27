from pathlib import Path
import re, sys

def shape(path):
    raw = Path(path).read_bytes()
    s = raw.decode('utf-8')
    if '\ufffd' in s or '\0' in s:
        raise ValueError('invalid text: '+path)
    # Preserve entire math/code spans, including their original line endings.
    fixed = re.compile(r'```[\s\S]*?```|`[^`\n]*`|(?<!\\)\$\$[\s\S]*?\$\$|(?<!\\)\$[^$\n]*?\$|<[^>\n]+>|!?\[[^\]\n]*\]\([^\n]*?\)|https?://\S+|\\[a-zA-Z]+|[\\$`*#_~|<>\[\]{}!\ufeff]|\r\n|\r|\n')
    lines = [(re.match(r'^[ \t]*(?:(?:>+[ \t]*)+|#{1,6} +|[-+*] +|\d+\. +|---+)?',l)[0],re.search(r'[ \t]*$',l)[0],not l.strip(),fixed.findall(l)) for l in s.splitlines()]
    return lines,fixed.findall(s)
if __name__=='__main__':
    if len(sys.argv)!=3: sys.exit('python check_article.py original.md edited.md')
    a,b=map(shape,sys.argv[1:])
    if a!=b:
        for i,(x,y) in enumerate(zip(a[0],b[0]),1):
            if x!=y: sys.exit('Structure differs at line '+str(i))
        sys.exit('Check multiline math, code, encoding or line endings')
    print('OK: protected structure matches')
