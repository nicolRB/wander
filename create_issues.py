import re, subprocess, pathlib

repo = 'nicolRB/wander'
path = pathlib.Path('specs/001-box-puzzle-game/tasks.md')
text = path.read_text(encoding='utf-8')

for line in text.splitlines():
    if not line.startswith('- [ ] '):
        continue
    m = re.match(r'- \[ \] (T\d+)\s*(\[[^\]]+\])?\s*(.+)', line)
    if not m:
        continue
    task_id = m.group(1)
    desc = m.group(3).strip()
    title = f"{task_id} {desc}"
    body = f"Task from spec: {task_id}\n\n{desc}\n\nSource: specs/001-box-puzzle-game/tasks.md"
    
    print(f"Creating: {title}")
    result = subprocess.run(
        ['gh', 'issue', 'create', '--repo', repo, '--title', title, '--body', body],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"ERRO: {result.stderr.strip()}")
    else:
        print(result.stdout.strip())