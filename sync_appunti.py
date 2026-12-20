"""Copy the Zettlr notes (../uni) into Quartz's content/ folder.

- indice.md becomes index.md (the site's home page)
- the first "# Title" line becomes a front-matter title, so Quartz does not show it twice
- the "**Stato:** ... · [Originale su Notion](...)" line stays as it is
The Zettlr folder is only read, never modified.
"""
import os, re, shutil, sys, urllib.parse

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/Documents/uni')
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content')

if os.path.isdir(DST):
    shutil.rmtree(DST)
os.makedirs(DST)

def yaml_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

count = 0
for root, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if not d.startswith('.')]
    rel = os.path.relpath(root, SRC)
    out_dir = DST if rel == '.' else os.path.join(DST, rel)
    os.makedirs(out_dir, exist_ok=True)
    for f in files:
        if f.startswith('.'):
            continue
        src = os.path.join(root, f)
        name = 'index.md' if (rel == '.' and f == 'indice.md') else f
        dst = os.path.join(out_dir, name)
        if not f.endswith('.md'):
            shutil.copy2(src, dst)
            continue
        text = open(src, encoding='utf-8').read()
        title = os.path.splitext(f)[0]
        m = re.match(r'\s*# (.+)\n+', text)
        if m:
            title = m.group(1).strip()
            text = text[m.end():]
        if name == 'index.md':
            title = 'Università'
        # Quartz resolves "immagini/x.png" from the site root: use Obsidian embeds with the full path.
        prefix = '' if rel == '.' else rel.replace(os.sep, '/') + '/'
        def embed(m):
            bang, label, target = m.group(1), m.group(2), urllib.parse.unquote(m.group(3))
            path = prefix + target
            if bang:
                return f'![[{path}|{label}]]' if label and not label.isdigit() else f'![[{path}]]'
            return f'[[{path}|{label or os.path.basename(target)}]]'
        text = re.sub(r'(!?)\[([^\]]*)\]\((immagini/[^)\s]+)\)', embed, text)
        open(dst, 'w', encoding='utf-8').write(f'---\ntitle: {yaml_str(title)}\n---\n\n{text}')
        count += 1
print(f'{count} note copiate da {SRC} in {DST}')
