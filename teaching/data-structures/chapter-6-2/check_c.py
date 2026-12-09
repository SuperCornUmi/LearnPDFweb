from pathlib import Path
import subprocess,json
U=Path(__file__).resolve().parent;R=U.parents[2];out=R/'work/src-20261125-ds-ch6-2/algorithms-harness.exe'
cmd=['gcc','-std=c11','-Wall','-Wextra','-Werror','-pedantic',(U/'algorithms_harness.c').relative_to(R).as_posix(),'-o',out.relative_to(R).as_posix()]
subprocess.run(cmd,cwd=R,check=True,capture_output=True,text=True)
r=subprocess.run([out.relative_to(R).as_posix()],cwd=R,check=True,capture_output=True,text=True)
version=subprocess.run(['gcc','--version'],check=True,capture_output=True,text=True).stdout.splitlines()[0]
(U/'c-results.json').write_text(json.dumps(dict(date='2026-11-25',compiler=version,flags=cmd[1:6],result=r.stdout.strip(),scope='補齊型別及安全檢查的教學整合版；非未修改原片段的獨立編譯'),ensure_ascii=False,indent=2),encoding='utf-8');print(r.stdout)
