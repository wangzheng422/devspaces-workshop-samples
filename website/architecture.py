"""Generate bilingual instructor maps with a stable layout and one highlighted path."""
from pathlib import Path
import html,re
root=Path(__file__).resolve().parents[1]
rows=[
('平台管理员|Platform admin','定义默认值|configures','CheCluster','提供配置|supplies','Dev Spaces','解析来源|resolves','Git / Devfile'),
('开发者浏览器|Browser','打开项目|opens','Dashboard','请求创建|requests','DWO¹','节点拉取|node pulls','Registry'),
('开发者浏览器|Browser','连接|connects','Web IDE','运行|runs','工具容器|Tools container','挂载|mounts','PVC → NFS'),
('应用开发者|Developer','发起请求|sends','工作区进程|Workspace process','检查出口|egress','网络策略|Network policy','按策略放行|allows','订单 API|Order API'),
('数据分析员|Analyst','运行|runs','Notebook','执行|executes','Python 内核|Python kernel','输出|reports','复算结果|Totals'),
('开发者|Developer','限定任务|scopes','OpenCode','模型请求|calls','本地适配器|Pod adapter','转发|forwards','Rocky → 模型服务|Rocky → Model API'),
('审核人|Reviewer','确认修改|accepts','候选提交|Reviewed commit','触发|triggers','CI TaskRun','输出|reports','独立结果|CI result')]
focus=[[0,1],[1,2],[0,1],[0,1,2],[2],[2],[4],[3],[5,6],[1,2]]
# A shared route spans two project levels. Each row is a dependency trace.
rows[1]=('开发者浏览器|Browser','提交链接|submits','Dashboard','经平台调度|via platform','DWO → Pod','节点拉取|node pulls','Registry')
rows[0]=('平台管理员|Platform admin','配置|configures','CheCluster','定义默认值|defaults','Dev Spaces','解析来源|resolves','Git / Devfile')
for l in range(2):
 def tr(s):return s.split('|')[l] if '|' in s else s
 for i,lab in enumerate(sorted(root.glob('lab-??-*'))):
    title=tr('本章在系统中的位置|Where this lab runs')
    a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 778" width="1440" height="778" font-family="DejaVu Sans, Noto Sans CJK SC, sans-serif">']
    def box(x,y,w,h,c,r=10,stroke='none'):
        a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="2"/>')
    def label(x,y,s,c='#163850',size=21,weight=500,anchor='middle'):
        a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" font-size="{size}" fill="{c}">{html.escape(tr(s))}</text>')
    box(0,0,1440,778,'white')
    label(30,44,title,size=30,weight=700,anchor='start')
    label(1406,43,'LAB %02d  /  '%i+tr('高亮为本章路径|Highlighted paths'),c='#006980',size=21,weight=700,anchor='end')
    box(16,72,260,616,'#f3f5f7')
    box(316,72,810,616,'#e6f1f5')
    box(1164,72,260,616,'#f3f5f7')
    label(145,108,'用户与职责|People',weight=700)
    label(721,108,'OpenShift · 平台服务、个人项目与构建项目|OpenShift · platform, user and build projects',weight=700)
    label(1294,108,'依赖或输出|Service or output',weight=700)
    for n,r in enumerate(rows):
        y=159+79*n
        active=n in focus[i]
        if active:box(16,y-30,7,60,'#c31d32',2)
        mid='#003d54' if active else '#ffffff'
        ink='#00667c' if active else '#526979'
        for j,x in enumerate([146,519,920,1294]):
            box(x-118,y-29,236,58,mid if j in (1,2) else 'white',8,ink if active else '#c6d3d9')
            label(x,y+7,r[2*j],'white' if active and j in (1,2) else ink,20,700 if active else 500)
            if j==3:continue
            left=x+118
            right=[519,920,1294][j]-118
            a.append(f'<path d="M{left} {y+9} H{right-10}" stroke="{ink}" stroke-width="3"/><path d="M{right-13} {y+2} l13 7 -13 7Z" fill="{ink}"/>')
            label((left+right)/2,y-5,r[2*j+1],ink,17)
    label(29,725,'DWO = DevWorkspace Operator   ·   Pod 运行在个人项目中，独立 CI 在构建项目执行。|DWO = DevWorkspace Operator   ·   The workspace pod runs in a user project. CI runs in a separate build project.',size=19,anchor='start')
    label(29,757,'每行独立阅读。Git 和镜像仓库可以部署在集群内。Rocky 转发器只用于本次教学。|Read each row separately. Git and registry services may run in-cluster. The Rocky relay is specific to this exercise.',size=18,c='#526979',anchor='start')
    a.append('</svg>')
    lang=['zh','en'][l]
    (lab/('overview-'+lang+'.svg')).write_text('\n'.join(a))
    p=lab/('README.zh-CN.md' if l==0 else 'README.md')
    p.write_text(re.sub(r'!\[[^\n]+\]\((?:diagram|overview)-..\.svg\)',f'![{title}](overview-{lang}.svg)',p.read_text()))
