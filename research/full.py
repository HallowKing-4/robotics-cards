import json,re,sys,urllib.parse,urllib.request,time
UA={"User-Agent":"robotics-cards/1.0 (personal PWA project)"}
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))
        except Exception as e: time.sleep(2+2*i)
    return {}
for p in sys.argv[1:]:
    d=get("https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","redirects":1,"titles":p,"prop":"extracts|revisions","explaintext":1,"rvprop":"content","rvslots":"main","formatversion":2}))
    pg=d["query"]["pages"][0]
    wt=pg.get("revisions",[{}])[0].get("slots",{}).get("main",{}).get("content","")
    m=re.search(r"\{\{\s*Infobox.*?\n\}\}\n",wt,re.S)
    ib=re.sub(r"<ref.*?</ref>|<ref[^>]*/>","",m.group(0),flags=re.S) if m else ""
    fn=re.sub(r"\W+","_",p)
    open(f"texts/{fn}.txt","w").write("TITLE: "+pg.get("title","")+"\nURL: https://en.wikipedia.org/wiki/"+urllib.parse.quote(pg.get("title","").replace(" ","_"))+"\n\nINFOBOX:\n"+ib+"\n\nTEXT:\n"+pg.get("extract",""))
    print(p,"->",pg.get("title"),len(pg.get("extract","")))
