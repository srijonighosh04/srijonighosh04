import json, math, os, datetime, urllib.request
USER="srijonighosh04"
def fetch():
    q='''query($u:String!){user(login:$u){followers{totalCount}
      repositories(ownerAffiliations:OWNER,privacy:PUBLIC,first:100){totalCount nodes{stargazerCount}}
      pullRequests{totalCount} issues{totalCount}
      repositoriesContributedTo(contributionTypes:[COMMIT,PULL_REQUEST,ISSUE]){totalCount}
      contributionsCollection{totalCommitContributions contributionCalendar{totalContributions}}}}'''
    req=urllib.request.Request("https://api.github.com/graphql",json.dumps({"query":q,"variables":{"u":USER}}).encode(),{"Authorization":"bearer "+os.environ["GITHUB_TOKEN"]})
    u=json.load(urllib.request.urlopen(req))["data"]["user"]
    c=u["contributionsCollection"]; r=u["repositories"]
    return dict(total=c["contributionCalendar"]["totalContributions"],commits=c["totalCommitContributions"],
        stars=sum(n["stargazerCount"] for n in r["nodes"]),repos=r["totalCount"],followers=u["followers"]["totalCount"],
        prs=u["pullRequests"]["totalCount"],issues=u["issues"]["totalCount"],contrib=u["repositoriesContributedTo"]["totalCount"])
d=fetch() if os.environ.get("GITHUB_TOKEN") else {}
v=lambda k:d.get(k,"--")
A,TX,DIM,BG,PANEL="#ff4d80","#ffeaf0","#c495a5","#0f0508","#22101a"
def t(x,y,s,z=15,f=TX,a="start",w=700): return f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" text-anchor="{a}" font-weight="{w}">{s}</text>'
def panel(x,y,title,body):
    s=f'<rect x="{x}" y="{y}" width="250" height="135" fill="{PANEL}"/>'+t(x+16,y+27,title,15,A)+f'<path d="M{x+16} {y+39}H{x+234}" stroke="{A}" opacity=".35"/>'
    for cx,cy,dx,dy in [(x-8,y-8,1,1),(x+258,y-8,-1,1),(x-8,y+143,1,-1),(x+258,y+143,-1,-1)]:
        s+=f'<path d="M{cx} {cy+22*dy}V{cy}H{cx+22*dx}" fill="none" stroke="{A}" stroke-width="2"/>'
    return s+body
def rows(x,y,items): return "".join(t(x+16,y+65+i*26,k,14,DIM)+t(x+234,y+65+i*26,val,16,TX,"end") for i,(k,val) in enumerate(items))
s=f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="600" viewBox="0 0 900 600" font-family="Segoe UI,Verdana,sans-serif"><rect width="900" height="600" rx="14" fill="{BG}"/>'
for i in range(45):
    s+=f'<circle cx="{(i*197)%880+10}" cy="{(i*131)%580+10}" r="1.3" fill="{TX}" opacity=".3"><animate attributeName="opacity" values=".1;.8;.1" dur="{2+i%5}s" repeatCount="indefinite"/></circle>'
s+=panel(30,30,"SRIJONI'S SIGNAL",t(46,92,"contributions, past year",13,DIM)+t(46,135,v("total"),40))
s+=panel(620,30,"NETWORK",rows(620,30,[("Public repos",v("repos")),("Followers",v("followers")),("Stars earned",v("stars"))]))
s+=panel(30,435,"REPOSITORY ACTIVITY",rows(30,435,[("Pull requests",v("prs")),("Issues",v("issues")),("Contributed to",v("contrib"))]))
feed=["&gt; scanning pharmacopoeia","&gt; tracing wallets","&gt; hunting medleaks","&gt; weaving traces"]
s+=panel(620,435,"DATA STREAM","".join(f'<g opacity="0">{t(636,500+i*20,l,13,DIM)}<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{.1+i*.15:.2f};.9;1" dur="8s" repeatCount="indefinite"/></g>' for i,l in enumerate(feed)))
cx,cy=450,300
s+=f'<defs><linearGradient id="w"><stop stop-color="{A}" stop-opacity="0"/><stop offset="1" stop-color="{A}" stop-opacity=".6"/></linearGradient></defs>'
for r in (65,110,160): s+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{A}" stroke-width="1.5" opacity=".55"/>'
s+=f'<circle cx="{cx}" cy="{cy}" r="188" fill="none" stroke="{A}" opacity=".35" stroke-dasharray="3 9"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="-360 {cx} {cy}" dur="60s" repeatCount="indefinite"/></circle>'
s+=f'<path d="M{cx} {cy}L{cx} {cy-110}A110 110 0 0 1 {cx+95} {cy-55}Z" fill="url(#w)"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="5s" repeatCount="indefinite"/></path>'
for name,key,ang,r in [("Commits","commits",78,200),("Stars","stars",0,160),("PRs","prs",142,110),("Issues","issues",222,110),("Contributed","contrib",292,160)]:
    x=cx+r*math.cos(math.radians(ang)); y=cy+r*math.sin(math.radians(ang))
    s+=f'<path d="M{cx} {cy}L{x:.0f} {y:.0f}" stroke="{A}" opacity=".3"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{A}"><animate attributeName="r" values="5;9;5" dur="2.4s" repeatCount="indefinite"/></circle>'
    lx=x+(56 if ang in (0,292) else -38 if ang in (142,222) else 45)
    s+=t(f"{lx:.0f}",f"{y-4:.0f}",name,14,A,"middle")+t(f"{lx:.0f}",f"{y+16:.0f}",v(key),18,TX,"middle")
s+=f'<circle cx="{cx}" cy="{cy}" r="6" fill="{TX}"/></svg>'
open("assets/hud.svg","w").write(s)
