import json,re,sys,urllib.parse,urllib.request,time,io
from PIL import Image
UA={"User-Agent":"robotics-cards/1.0 (personal PWA project; Wikimedia Commons attribution preserved)"}
def req(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: err=e; time.sleep(3+3*i)
    raise err
M=json.load(open(sys.argv[1]))
out=json.load(open("imgmeta.json"))
for k,f in M.items():
    q="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","titles":"File:"+f,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":1100,"formatversion":2})
    pg=json.loads(req(q))["query"]["pages"][0]
    if "imageinfo" not in pg: print("MISSING",k,f); continue
    ii=pg["imageinfo"][0]; em=ii["extmetadata"]
    clean=lambda s: re.sub(r"\s+"," ",re.sub("<[^>]+>","",s)).strip()
    meta={"title":f,"author":clean(em.get("Artist",{}).get("value","")) or clean(em.get("Credit",{}).get("value","")),
      "license":em.get("LicenseShortName",{}).get("value"),"licenseUrl":em.get("LicenseUrl",{}).get("value"),
      "source":ii["descriptionurl"],"w":ii["width"],"h":ii["height"]}
    im=Image.open(io.BytesIO(req(ii["thumburl"])))
    alpha = im.mode in("RGBA","LA") or "transparency" in im.info
    im=im.convert("RGBA" if alpha else "RGB"); im.thumbnail((1000,1000))
    im.save(f"../public/art/{k}.webp","WEBP",quality=80,method=6)
    meta["alpha"]=alpha; meta["outw"],meta["outh"]=im.size
    out[k]=meta; print(k,meta["license"],meta["outw"],meta["outh"],alpha,"|",meta["author"][:50])
json.dump(out,open("imgmeta.json","w"),indent=1)
