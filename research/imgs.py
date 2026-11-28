import json,re,sys,urllib.parse,urllib.request,time,io
from PIL import Image
UA={"User-Agent":"robotics-cards/1.0 (personal PWA project; Wikimedia Commons attribution preserved)"}
def req(u):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except Exception as e: err=e; time.sleep(3+3*i)
    raise err
M={
"unimate":"Unimate pouring coffee for a woman at Biltmore Hotel, 1967.jpg",
"shakey":"SRI Shakey robot, 1969, Computer History Museum.jpg",
"canadarm":"Canadarm 1 - STS-72.jpg",
"sojourner":"Sojourner on Mars PIA01122.jpg",
"opportunity":"NASA Mars Rover.jpg",
"curiosity":"Curiosity Self-Portrait at 'Big Sky' Drilling Site.jpg",
"perseverance":"Perseverance Stuns in New Selfie.png",
"ingenuity":"PIA23882-MarsHelicopterIngenuity-20200429 (trsp).png",
"robonaut2":"Robonaut 2 working.jpg",
"valkyrie":"Valkyrie-robot-3.jpg",
"asimo":"Honda ASIMO (ver. 2011) 2011 Tokyo Motor Show.jpg",
"aibo":"Red Dot Award Product Design 2000-2018 Aibos.jpg",
"roomba":"Roomba original.jpg",
"davinci":"New Da Vinci Xi.jpg",
"atlas":"Atlas frontview 2013.jpg",
"bigdog":"Big dog military robots.jpg",
"spot":"Spot Robot Dog Web Summit 2025 (54919262503).jpg",
"optimus":"Optimus bot at Tesla showroom - 20251118 - 01.jpg",
"go2":"Unitree Go2 of Salvamont front view.jpg",
"sophia":"Sophia at the AI for Good Global Summit 2018 (27254369347) (cropped).jpg",
"ameca":"Ameca Generation 1.jpg",
"pepper":"SoftBank pepper.JPG",
"nao":"NAO Robot .jpg",
"anymal":"ANYbotics robot dog ANYmal.jpg",
"cassie":"Cassie the robot 02.jpg",
"scaneagle":"ScanEagle UAV catapult launcher 2005-04-16.jpg",
}
out={}
for k,f in M.items():
    q="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","titles":"File:"+f,"prop":"imageinfo","iiprop":"url|extmetadata|size","iiurlwidth":1100,"formatversion":2})
    d=json.loads(req(q)); pg=d["query"]["pages"][0]
    if "imageinfo" not in pg: print("MISSING",k,f); continue
    ii=pg["imageinfo"][0]; em=ii["extmetadata"]
    clean=lambda s: re.sub(r"\s+"," ",re.sub("<[^>]+>","",s)).strip()
    meta={"title":f,"author":clean(em.get("Artist",{}).get("value","")) or clean(em.get("Credit",{}).get("value","")),
      "license":em.get("LicenseShortName",{}).get("value"),"licenseUrl":em.get("LicenseUrl",{}).get("value"),
      "source":ii["descriptionurl"],"w":ii["width"],"h":ii["height"]}
    data=req(ii["thumburl"])
    im=Image.open(io.BytesIO(data))
    open(f"img/{k}.orig","wb").write(data)
    has_alpha = im.mode in("RGBA","LA") or "transparency" in im.info
    im=im.convert("RGBA" if has_alpha else "RGB")
    im.thumbnail((1000,1000))
    im.save(f"../public/art/{k}.webp","WEBP",quality=80,method=6)
    meta["alpha"]=has_alpha; meta["outw"],meta["outh"]=im.size
    out[k]=meta; print(k,meta["license"],meta["outw"],meta["outh"],has_alpha,"|",meta["author"][:50])
json.dump(out,open("imgmeta.json","w"),indent=1)
