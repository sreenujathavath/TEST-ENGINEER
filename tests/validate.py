"""Dependency-free static checks; not vendor schema or behavioral validation."""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parents[1]
errors = []
def check(ok, message):
    if not ok:
        errors.append(message)
manifests = [root/'plugin.json', root/'.codex-plugin/plugin.json', root/'.claude-plugin/plugin.json']
for p in manifests:
    try:
        m = json.loads(p.read_text(encoding='utf-8'))
        check(m.get('name') == 'test-engineer', f'{p}: name')
        check(m.get('version') == '1.1.0', f'{p}: version')
        check(not m.get('author', {}).get('email'), f'{p}: personal email')
        i = m.get('interface', m.get('extensions', {}).get('com.openai', {}).get('interface', {}))
        d = i.get('defaultPrompt', [])
        d = [d] if isinstance(d, str) else d
        check(isinstance(d, list) and all(isinstance(x, str) and 0 < len(x) <= 128 for x in d), f'{p}: starter prompts')
    except (OSError, ValueError, TypeError) as e:
        errors.append(f'{p}: {e}')
skills = list((root/'skills').glob('*/SKILL.md'))
check(len(skills) == 3, 'Unexpected skill count')
for p in skills:
    s = p.read_text(encoding='utf-8')
    f = re.match(r'^---\n(.*?)\n---', s, re.S)
    check(bool(f), f'{p}: missing frontmatter')
    if f:
        name = re.search(r'^name: (.+)$', f[1], re.M)
        desc = re.search(r'^description: (.+)$', f[1], re.M)
        check(bool(name and name[1] == p.parent.name and len(name[1]) <= 64 and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name[1])), f'{p}: skill name')
        check(bool(desc and 0 < len(desc[1]) <= 1024), f'{p}: description')
for p in root.rglob('*.md'):
    if '.git' in p.parts or p == root/'PORTABLE.md': continue
    for link in re.findall(r'\[[^\]]+\]\(([^)\s]+)\)', p.read_text(encoding='utf-8')):
        if re.match(r'^(https?:|mailto:|#)', link): continue
        target = (p.parent / link.split('#')[0]).resolve()
        check(target.is_relative_to(root) and target.exists(), f'{p}: unresolved {link}')
for p in root.rglob('*'):
    if not p.is_file() or '.git' in p.parts or p.suffix not in {'.md','.json','.yaml','.yml','.svg'}: continue
    s = p.read_text(encoding='utf-8')
    check(not re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|\bgh[pousr]_[A-Za-z0-9]{20,}\b|\bsk-[A-Za-z0-9_-]{20,}\b', s), f'{p}: possible credential')
portable = (root/'PORTABLE.md').read_text(encoding='utf-8')
for p in sorted((root/'skills').rglob('*.md')):
    relative = p.relative_to(root).as_posix()
    check('## Embedded source: ' + relative + '\n\n' + p.read_text(encoding='utf-8') in portable, f'{relative}: portable bundle drift')
print('\n'.join(errors) if errors else 'PASS: static package checks')
sys.exit(bool(errors))
