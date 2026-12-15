import json, urllib.request, zipfile, plistlib, io, sys
repo="desire668/Lereader"
req=urllib.request.Request(f"https://api.github.com/repos/{repo}/releases/latest",headers={"Accept":"application/vnd.github+json","User-Agent":"lc-source"})
rel=json.load(urllib.request.urlopen(req))
ipa=[a for a in rel["assets"] if a["name"].endswith(".ipa")][0]
data=urllib.request.urlopen(ipa["browser_download_url"]).read()
z=zipfile.ZipFile(io.BytesIO(data))
plist=[n for n in z.namelist() if n.endswith(".app/Info.plist")][0]
info=plistlib.loads(z.read(plist))
src=json.load(open("source.json"))
app=src["apps"][0]
app["bundleIdentifier"]=info["CFBundleIdentifier"]
app["name"]=info.get("CFBundleDisplayName") or info.get("CFBundleName") or app["name"]
ver={"version":info["CFBundleShortVersionString"],"buildVersion":str(info.get("CFBundleVersion","")),"date":rel["published_at"][:10],"downloadURL":ipa["browser_download_url"],"size":ipa["size"],"minOSVersion":info.get("MinimumOSVersion","17.0")}
if app["versions"] and app["versions"][0]["version"]==ver["version"]:
    print("no change"); sys.exit(0)
app["versions"]=[ver]+[v for v in app["versions"] if v["version"]!=ver["version"]]
json.dump(src,open("source.json","w"),ensure_ascii=False,indent=2)
print("updated",ver["version"])
