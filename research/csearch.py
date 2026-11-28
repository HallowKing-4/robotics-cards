import json,re,sys,urllib.parse,urllib.request,time
UA={"User-Agent":"robotics-cards/1.0 (personal PWA project)"}
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
        except Exception as e: time.sleep(2+2*i)
    return {}
for q in sys.argv[1:]:
    d=get("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":q+" filetype:bitmap","gsrnamespace":6,"gsrlimit":8,"prop":"imageinfo","iiprop":"size|extmetadata","formatversion":2}))
    print("###",q)
    for p in sorted(d.get("query",{}).get("pages",[]),key=lambda x:x.get("index",0)):
        ii=p.get("imageinfo",[{}])[0]; em=ii.get("extmetadata",{})
        print(f'  {p["title"][5:][:80]:80s} {em.get("LicenseShortName",{}).get("value")} {ii.get("width")}x{ii.get("height")}')
