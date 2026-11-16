from pathlib import Path
import subprocess,json,shutil
U=Path(__file__).resolve().parent;R=U.parents[2];out=R/'work/src-20261110-ds-ch6-1/traversal-harness.exe'
cc=shutil.which('gcc');assert cc,'GCC unavailable'
version=subprocess.run([cc,'--version'],capture_output=True,text=True,check=True).stdout.splitlines()[0]
command=[cc,'-std=c11','-Wall','-Wextra','-Werror','-pedantic',(U/'traversal_harness.c').relative_to(R).as_posix(),'-o',out.relative_to(R).as_posix()]
build=subprocess.run(command,cwd=R,capture_output=True,text=True,check=True)
run=subprocess.run([out.relative_to(R).as_posix()],cwd=R,capture_output=True,text=True,check=True)
expected=['0 1 3 7 4 5 2 6','0 1 2 3 4 5 6 7','0','0','0 1 2','3 4','C harness assertions passed']
actual=[' '.join(line.split()) for line in run.stdout.strip().splitlines()]
assert actual==expected,(actual,expected)
result=dict(date='2026-11-10',compiler=version,flags=command[1:6],scope='Original DFS/BFS core bodies in a teaching harness with supplied node types, graph construction and linked queue; not the unavailable Chapter4 implementation',passed=True,build_stderr=build.stderr,stdout=run.stdout)
(U/'c-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(result,ensure_ascii=False,indent=2))
