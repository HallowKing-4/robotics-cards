import json,re,sys
d=json.load(open("wiki_Unimate.json"))
for k,v in d.items():
    ib=re.sub(r"<ref.*?</ref>|<ref[^>]*/>","",v["infobox"],flags=re.S)
    ib=re.sub(r"\n\s*\n","\n",ib)
    im=v["image"]
    print("=====",k,"|",v["title"]); print(v["extract"][:700].replace("\n"," ")); print(ib[:1100]); print("IMG:",im.get("file"),im.get("license"),im.get("w"),im.get("h"),"|",im.get("artist","")[:60])
