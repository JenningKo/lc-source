import json, urllib.request, zipfile, plistlib, io, os, base64, time
ICON_B64="iVBORw0KGgoAAAANSUhEUgAAAgAAAAIACAIAAAB7GkOtAAASgUlEQVR4nO3da7BdZXnA8XUIkEOsHwhXCc4UpuOFCqQttBYqtFJRrLZM1RKqFrS0eOl0KNMyWjs6ZaIo1FKkIkqFoTRcBKfQwggCyYBUMOEmISGXQkKAXJrDLck5JzHn0g+7k2ImnLP2Ze33Xev5/b7ygWf22uf573etnXMGZh98RAFAPHulHgCANAQAICgBAAhKAACCEgCAoAQAICgBAAhKAACCEgCAoAQAICgBAAhKAACCEgCAoAQAICgBAAhKAACCEgCAoAQAICgBAAhKAACCEgCAoAQAICgBAAhKAACCEgCAoAQAICgBAAhq79QDNNZxFzyTegRojocvPjL1CA00MPvgI1LPUHt2PSShCl0SgE7Y+JAhPWiXAJRl6UONiEEZAjAVSx8aQAxejwDsgb0PjaQEuxGAn2P1Q+PJwC4CUBT2PoSkBNEDYPVDcJEzEDcAVj+wS8wMRAxAf1Z/zPcTVMSPbRViBaCi91C0Nw1kwk90l6IEoOdvlDhvEagFP+MdaH4Aevi2iPCGgAbwU19SwwPQk/dBs98B0GA2wNQaG4DuL3yDrzpEYyHsUTMD0OXFbuSVBmyG3TQtAN1c4OZdXWCPLIqWRgWg44vapCsKlGRjNCcAnV3LxlxIoDORV0cTAhD5+gE9EXON1D4AHVy2ul8zoCLR9sleqQfoSrSrBVSqg/1Q618rWeMTQLuvu9UPlBRkvdQyAEGuDZBW41dN/W4BNf6SAJlod3vU7nZQzQJg+wP91OwG1OkWUFuvrNUP9FAj909tTgCNfPWBumhrq9TlHFCPANj+QHLNa0ANbgGVfx2tfqAPGrOUcj8BNOaFBhqj/LbJ/ByQdQBsfyBPzWhA1gEoyfYH+q8BmyffAJTMZgOuAVBTJfdPtoeATANg+wO1UOsG5BgA2x+okfo2ILsA2P5A7dS0AdkFoAzbH8hNHfdSXgEok8c6vspABGW2U1aHgIwCYPsDdVevBuQSgHxeEYCqZbLxcglAGT7+A/mr0abKIgBu/gBNUpcbQekDYPsDzVOLBqQPAABJJA6Aj/9AU+V/CEgZANsfaLbMG5D1LSDbH6i7nPdYsgAkf/oBkIlU+zDfE0DO2QQoL9ttliYAPv4DvFaSrZjpCSDbYAJ0IM+dliAA04Yuz1cKoBvTbrb+HwIyPQEAULV+B8DHfyCs3A4BTgAAQfU1AD7+A8FldQhwAgAIqn8B8PEfoMjpEOAEABBULgHw8R+II5ON16cA+N0PAOX1Z2fmcgIAoM/6EQCPfwF2k8OjYCcAgKDSB8DHfyCm5Nuv8gB4/AvQmar3Z/oTAABJJA5A8hMQQEJpd6ATAEBQ1QbAAwCAblS6RVOeANz/AUi4Cd0CAghKAACCqjAAHgAAdK+6XZrsBOABAEBLqn3oFhBAUAIAEJQAAARVVQCmfmrhAQDAa029FSt6DuwEABCUAAAEJQAAQQkAQFACABCUAAAEVUkAfAcUoF39/yaoEwBAUAIAEJQAAAQlAABBCQBAUAIAEJQAAAQlAABB7Z16AJjGN79xybwzPpR6ivZcdvmVF86/OPUUMA0nAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAgKAEACEoAAIISAICgBAAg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"
open("icon.png","wb").write(base64.b64decode(ICON_B64))
def get(url):
    last=None
    for i in range(4):
        try:
            req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"lc-source",**({"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"]} if os.environ.get("GITHUB_TOKEN") else {})})
            return urllib.request.urlopen(req,timeout=60).read()
        except Exception as e:
            last=e
            print("retry",i+1,url,e)
            time.sleep(5*(i+1))
    raise last
src=json.load(open("source.json"))
old={a["bundleIdentifier"]:a for a in src["apps"]}
# 按下载链接里的仓库名索引旧条目，失败时保留
old_by_repo={}
for a in src["apps"]:
    u=a["versions"][0]["downloadURL"]
    old_by_repo[u.split("/releases/")[0].split("github.com/")[-1]]=a
apps=[]
for cfg in json.load(open("apps.json")):
    try:
        rel=json.loads(get(f"https://api.github.com/repos/{cfg['repo']}/releases/latest"))
        ipa=[a for a in rel["assets"] if a["name"].endswith(".ipa")][0]
        z=zipfile.ZipFile(io.BytesIO(get(ipa["browser_download_url"])))
        plist=[n for n in z.namelist() if n.endswith(".app/Info.plist")][0]
        info=plistlib.loads(z.read(plist))
        ver={"version":info["CFBundleShortVersionString"],"buildVersion":str(info.get("CFBundleVersion","")),"date":rel["published_at"][:10],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":info.get("MinimumOSVersion","17.0")}
        prev=old.get(info["CFBundleIdentifier"],{}).get("versions",[])
        versions=[ver]+[v for v in prev if v["version"]!=ver["version"]]
        app={"name":info.get("CFBundleDisplayName") or info.get("CFBundleName"),"bundleIdentifier":info["CFBundleIdentifier"],"developerName":cfg["repo"].split("/")[0],"localizedDescription":cfg.get("description",""),"versions":versions}
        icon=cfg.get("icon") or old.get(info["CFBundleIdentifier"],{}).get("iconURL")
        if icon:
            app["iconURL"]=icon
        apps.append(app)
    except Exception as e:
        print("FAIL keep old",cfg["repo"],e)
        if cfg["repo"] in old_by_repo:
            kept=old_by_repo[cfg["repo"]]
            if cfg.get("icon"):
                kept["iconURL"]=cfg["icon"]
            apps.append(kept)
        else:
            raise
src["iconURL"]="https://raw.githubusercontent.com/JenningKo/lc-source/main/icon.png"
src["apps"]=apps
json.dump(src,open("source.json","w"),ensure_ascii=False,indent=2)
print("done",[a["name"] for a in apps])
