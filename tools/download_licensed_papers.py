"""Download only explicitly CC-BY-licensed research PDFs; never pirate paywalled sources."""
import csv, hashlib, io, json, time, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
# License checked at journal/publisher article page on 2026-12-03.
APPROVED={
 "EN-016":("https://joss.theoj.org/papers/10.21105/joss.01237.pdf","CC BY 4.0","JOSS"),
 "EN-017":("https://peerj.com/articles/453.pdf","CC BY 4.0","PeerJ"),
 "EN-019":("https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1003285&type=printable","CC BY","PLOS"),
 "EN-020":("https://journals.plos.org/plosbiology/article/file?id=10.1371/journal.pbio.1001745&type=printable","CC BY","PLOS"),
 "EN-022":("https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1004947&type=printable","CC BY","PLOS"),
 "EN-023":("https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1005412&type=printable","CC BY","PLOS"),
}
def main():
 p=ROOT/"01_Literature"/"references.csv"
 with p.open(newline="",encoding="utf-8-sig") as f:read=csv.DictReader(f); cols=list(read.fieldnames); rows=list(read)
 manifest=[]
 for row in rows:
  ident=row["Reference_ID"]
  if ident not in APPROVED:continue
  url,license,pub=APPROVED[ident]
  folder=ROOT/row["Folder_Path"]
  folder.mkdir(parents=True,exist_ok=True)
  dst=folder/(ident+".pdf")
  err=""
  for attempt in range(3):
   try:
    request=urllib.request.Request(url,headers={"User-Agent":"WaveletBC7-Open-Access-Research-Archive/1.0"})
    with urllib.request.urlopen(request,timeout=40) as response:
     raw=response.read(12*1024*1024+1)
    if not raw.startswith(b"%PDF-"):raise ValueError("Not a PDF (HTML/error page?)")
    if len(raw)<800 or len(raw)>12*1024*1024:raise ValueError("Unexpected PDF size")
    dst.write_bytes(raw)
    row["Local_PDF_Path"]=str(dst.relative_to(ROOT)).replace("\\","/")
    row["Access_Type"]="Public repo PDF: journal-licensed CC BY"
    row["License_Notes"]=f"{pub} {license} — author/source attribution required"
    manifest.append({"id":ident,"title":row["Title"],"source":url,"doi":row["DOI"],"license":license,"publisher":pub,"local":row["Local_PDF_Path"],"sha256":hashlib.sha256(raw).hexdigest(),"size":len(raw)})
    print(f"DOWNLOADED {ident} {len(raw)} bytes",flush=True)
    break
   except Exception as ex:
    err=str(ex)
    print(f"Retry {ident} attempt={attempt+1}: {err}",flush=True)
    time.sleep(2)
  else:print(f"NOT ARCHIVED {ident}: {err}",flush=True)
 with p.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
 out=ROOT/"01_Literature"/"PDF_ARCHIVE_MANIFEST.json"
 out.write_text(json.dumps({"licensed_pdfs":manifest,"rights":"CC BY: retain attribution, DOI and original source; files here are unmodified."},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(f"ARCHIVED {len(manifest)}/{len(APPROVED)} allowed papers")
if __name__=="__main__":main()
