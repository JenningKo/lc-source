import json, urllib.request, zipfile, plistlib, io, os
def get(url):
    req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"lc-source",**({"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"]} if os.environ.get("GITHUB_TOKEN") else {})})
    return urllib.request.urlopen(req).read()
src=json.load(open("source.json"))
old={a["bundleIdentifier"]:a for a in src["apps"]}
apps=[]
for cfg in json.load(open("apps.json")):
    rel=json.loads(get(f"https://api.github.com/repos/{cfg['repo']}/releases/latest"))
    ipa=[a for a in rel["assets"] if a["name"].endswith(".ipa")][0]
    z=zipfile.ZipFile(io.BytesIO(get(ipa["browser_download_url"])))
    plist=[n for n in z.namelist() if n.endswith(".app/Info.plist")][0]
    info=plistlib.loads(z.read(plist))
    ver={"version":info["CFBundleShortVersionString"],"buildVersion":str(info.get("CFBundleVersion","")),"date":rel["published_at"][:10],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":info.get("MinimumOSVersion","17.0")}
    prev=old.get(info["CFBundleIdentifier"],{}).get("versions",[])
    versions=[ver]+[v for v in prev if v["version"]!=ver["version"]]
    apps.append({"name":info.get("CFBundleDisplayName") or info.get("CFBundleName"),"bundleIdentifier":info["CFBundleIdentifier"],"developerName":cfg["repo"].split("/")[0],"localizedDescription":cfg.get("description",""),"versions":versions})
src["apps"]=apps
json.dump(src,open("source.json","w"),ensure_ascii=False,indent=2)
print("done",[a["name"] for a in apps])
