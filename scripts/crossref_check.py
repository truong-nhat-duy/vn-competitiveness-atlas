import json,urllib.request,sys
dois={"perkins2014":None,"huynhtran2026":"10.1142/S011611052650006X","relatedvariety2016":"10.1080/09654313.2016.1246517","chinaplusone2025":"10.26593/jihi.v21i2.9437.168-188","cbam_erl_2026":"10.1088/1748-9326/ae2eea","chu2024steel":"10.1016/j.enpol.2024.114293","manguera2025":"10.1355/ae42-3d","tung2026us":"10.11130/jei.2026007","peng2026quantifying":"10.1016/j.chieco.2026.102743"}
for k,d in dois.items():
    if not d: continue
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/"+d,headers={"User-Agent":"refcheck/1.0"}),timeout=30))["message"]
        au="; ".join((a.get("family","")+", "+a.get("given","")) for a in r.get("author",[]))
        print(k,"|",r.get("title",[""])[0][:90],"|",r.get("container-title",[""])[0],"|",r.get("volume"),r.get("issue"),r.get("page"),"|",r.get("issued",{}).get("date-parts"),"|",au[:150])
    except Exception as e:
        print(k,"ERR",e)
