"""Decode the transcriber's RTF deterministically: one paragraph per line, Symbol-font runs as Greek letters."""
import re
SYM = dict(zip('ABGDEZHQIKLMNXOPRSTUFCYWabgdezhqiklmnxoprstufcywVjJ', 'ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩαβγδεζηθικλμνξοπρστυφχψωςφϑ'))
WORD = {'emdash': '—', 'endash': '–', 'lquote': '‘', 'rquote': '’', 'ldblquote': '“', 'rdblquote': '”', 'tab': ' ', 'line': ' ', 'bullet': '•'}
TOK = re.compile(r"\\'([0-9a-fA-F]{2})|\\([a-zA-Z]+)(-?\d+)? ?|\\([^a-zA-Z])|([{}])|([^\\{}\r\n]+)|[\r\n]+")
SKIP = {'fonttbl', 'colortbl', 'stylesheet', 'info', 'pict'}
def fonts(raw):
    out = {}
    i = raw.find('{\\fonttbl'); j = i
    d = 0
    while True:
        d += {'{': 1, '}': -1}.get(raw[j], 0); j += 1
        if d == 0: break
    for m in re.finditer(r'\{\\f(\d+)([^{}]*?)([^{};\\]+);\}', raw[i:j]): out[m[1]] = m[3].strip()
    return out
def paragraphs(raw):
    fn = fonts(raw); stack = []; st = {'f': '0', 'skip': False, 'i': False}; buf = []; unknown = set()
    def put(s, code=False):
        if st['skip']: return
        if 'Symbol' in fn.get(st['f'], ''):
            for ch in s:
                if ch.isalpha() and ch not in SYM: unknown.add(ch)
            s = ''.join(SYM.get(c, c) for c in s)
        buf.extend((c, st['i']) for c in s)
    uc = 0
    for m in TOK.finditer(raw):
        hx, w, n, esc, br, txt = m.groups()
        if hx: put(bytes([int(hx, 16)]).decode('cp1252', 'replace'))
        elif br == '{': stack.append(dict(st))
        elif br == '}': st = stack.pop() if stack else st
        elif w:
            if w in SKIP: st['skip'] = True
            elif w == 'f': st['f'] = n
            elif w == 'i': st['i'] = n != '0'
            elif w == 'plain': st['f'] = '0'; st['i'] = False
            elif w == 'par': 
                if not st['skip']: yield list(buf); buf.clear()
            elif w == 'u' and n: put(chr(int(n) % 65536)); uc = 1
            elif w in WORD: put(WORD[w])
        elif esc:
            if esc == '*': st['skip'] = True
            elif esc == '~': put(' ')
            elif esc in '\\{}': put(esc)
            elif esc == '_': put('-')
        elif txt:
            if uc: txt = txt[1:]; uc = 0
            put(txt)
    if buf: yield list(buf)
    if unknown: raise SystemExit(f'unmapped Symbol letters {unknown}')
