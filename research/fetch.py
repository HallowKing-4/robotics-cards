import json, re, sys, urllib.parse, urllib.request, time
UA={"User-Agent":"robotics-cards/1.0 (personal PWA project; contact rosalio demo)"}
def get(u):
    for i in range(4):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except Exception as e:
            time.sleep(2+i*2); err=e
    print("ERR",u,err); return {}
pages=sys.argv[1:]
out={}
for p in pages:
    q="https://en.wikipedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","redirects":1,"titles":p,"prop":"extracts|pageimages|revisions","exintro":1,"explaintext":1,"piprop":"original|name","rvprop":"content","rvslots":"main","formatversion":2})
    d=get(q)
    pg=d.get("query",{}).get("pages",[{}])[0]
    wt=pg.get("revisions",[{}])[0].get("slots",{}).get("main",{}).get("content","")
    m=re.search(r"\{\{\s*Infobox.*?\n\}\}\n",wt,re.S)
    info=m.group(0)[:2500] if m else ""
    img=pg.get("pageimage")
    lic={}
    if img:
        d2=get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","titles":"File:"+img,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":1000,"formatversion":2}))
        ii=d2.get("query",{}).get("pages",[{}])[0].get("imageinfo",[{}])[0] if d2 else {}
        em=ii.get("extmetadata",{})
        lic={"file":img,"url":ii.get("url"),"thumb":ii.get("thumburl"),"w":ii.get("width"),"h":ii.get("height"),
             "license":em.get("LicenseShortName",{}).get("value"),"artist":re.sub("<[^>]+>","",em.get("Artist",{}).get("value","")),"credit":re.sub("<[^>]+>","",em.get("Credit",{}).get("value","")),"page":ii.get("descriptionurl")}
    out[p]={"title":pg.get("title"),"extract":pg.get("extract","")[:1800],"infobox":info,"image":lic}
json.dump(out,open("wiki_"+re.sub(r"\W","_",pages[0])+".json","w"),indent=1)
for p,v in out.items():
    print("=====",p,v["title"]); print(v["extract"][:900]); print("--INFOBOX--"); print(v["infobox"]); print("--IMG--",v["image"])
