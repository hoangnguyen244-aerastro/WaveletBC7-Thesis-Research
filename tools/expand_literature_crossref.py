"""Deterministic bibliographic discovery from publisher-deposited Crossref metadata.

This is NOT automated full-text reading. New records get explicit status
crossref_metadata_screened, DOI/source and a per-paper Markdown card; validator accepts this as NOT fully read.
No PDFs are copied unless their redistribution license is separately checked.
Run python tools/expand_literature_crossref.py .
"""
from __future__ import annotations
import csv, json, os, re, time, urllib.parse, urllib.request, urllib.error, unicodedata
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REG=ROOT/"01_Literature/references.csv"
LIB=ROOT/"01_Literature"
MAX_DATE="2026-12-05"
TARGET_SCHOLARLY=85
# Curated topic searches; query in Crossref title metadata, then independently screen actual title.
TOPICS=[
 ("01_Texture_BC7","1","texture compression",["texture","compress"],7),
 ("01_Texture_BC7","1","block texture compression",["texture","compress"],6),
 ("01_Texture_BC7","1","adaptive scalable texture compression",["texture","compress"],5),
 ("01_Texture_BC7","1","neural texture compression",["texture","compress"],6),
 ("01_Texture_BC7","1","GPU texture compression",["texture","compress"],6),
 ("01_Texture_BC7","1","random access texture compression",["texture","compress"],5),
 ("02_Wavelet_Math","2","wavelet image compression",["wavelet","imag"],8),
 ("02_Wavelet_Math","2","wavelet multiresolution analysis",["wavelet"],5),
 ("02_Wavelet_Math","2","wavelet transform coding image",["wavelet","imag"],6),
 ("02_Wavelet_Math","2","discrete wavelet image compression",["wavelet","imag"],7),
 ("03_Adaptive_Threshold","3","adaptive wavelet thresholding image",["wavelet","threshold"],8),
 ("03_Adaptive_Threshold","3","wavelet shrinkage image denoising",["wavelet","denois"],7),
 ("03_Adaptive_Threshold","3","wavelet edge preserving image denoising",["wavelet"],6),
 ("03_Adaptive_Threshold","3","wavelet soft threshold image",["threshold","wavelet"],6),
 ("04_Image_Quality","2;5","image quality structural similarity",["image","quality"],7),
 ("04_Image_Quality","2;5","perceptual image quality assessment",["image","quality"],7),
 ("04_Image_Quality","2;5","gradient magnitude image quality",["gradient","quality"],5),
 ("04_Image_Quality","2;5","compressed image quality assessment",["compress","quality"],6),
 ("05_Texture_Features","3;5","wavelet texture classification",["texture","wavelet"],7),
 ("05_Texture_Features","3;5","texture features image classification",["texture","feature"],6),
 ("05_Texture_Features","3;5","edge detection image Sobel",["edge","detect"],5),
 ("07_Statistics_Experiments","4;5","bootstrap confidence interval paired experiments",["bootstrap"],5),
 ("07_Statistics_Experiments","4;5","model selection bias validation test",["model","selection"],5),
 ("07_Statistics_Experiments","4;5","reproducible computational experiments software",["reproduc"],5)
]
# Crossref may match other domains; stricter lexical title gate.
EXCLUDE=re.compile(r"medical|brain|epilep|soil|satellite|hyperspectral|iris|facial|disease|dental|quantum|financial|stock market|cryptocurr|wireless sensor|lung|electrocardiogram",re.I)
TYPE={"journal-article","proceedings-article"}
TITLE_LENGTH=12
def fetch(query):
 url="https://api.crossref.org/works?"+urllib.parse.urlencode({
    "query.title":query,"rows":25,
    "filter":"until-pub-date:"+MAX_DATE
 })
 req=urllib.request.Request(url,headers={"User-Agent":"WaveletBC7-Thesis-Library/1.0 (academic metadata research; https://github.com/hoangnguyen244-aerastro/WaveletBC7-Thesis-Research)","Accept":"application/json"})
 for attempt in range(4):
  try:
   with urllib.request.urlopen(req,timeout=45) as r:
    return json.load(r)["message"]["items"]
  except urllib.error.HTTPError as ex:
   detail=ex.read(420).decode("utf-8","replace")
   if ex.code not in (429,503) or attempt==3: raise RuntimeError(f"Crossref status={ex.code} query={query}: {detail}")
   wait=15*(attempt+1)
   print(f"Crossref rate limit for {query}; retry after {wait}s",flush=True)
   time.sleep(wait)
def year_of(v):
 for k in ("published","published-print","published-online"):
  try:return int(v[k]["date-parts"][0][0])
  except (KeyError,IndexError,ValueError,TypeError):pass
 return 0
def row_for(v,folder,chapters):
 authors=v.get("author",[])[:5]
 names=[(x.get("family","")+" "+x.get("given","")).strip() for x in authors]
 return {"Authors":"; ".join(names),"Title":v["title"][0].strip(),"Year":year_of(v),
   "Language":"EN","Publication":"; ".join(v.get("container-title",[])[:1]),
   "DOI":v["DOI"].lower(),"URL":"https://doi.org/"+v["DOI"],
   "Topic":folder.replace("_"," ").lower(),"Thesis_Chapters":chapters,
   "Verification_Status":"crossref_metadata_screened","EDN":"","Reading_Status":"Not read",
   "Notes":"Crossref publisher-deposited metadata + title screened only; full paper NOT read.",
   "PDF_URL":"","Folder_Path":"01_Literature/English/"+folder,"Local_PDF_Path":"",
   "Access_Type":"publisher DOI / read at source","License_Notes":"PDF redistribution not checked",
   "Source_Checked_On":"2026-12-05"}
def load():
 with REG.open(encoding="utf-8-sig",newline="") as f:
  rd=csv.DictReader(f);return list(rd.fieldnames),list(rd)
def write(fields,rows):
 with REG.open("w",encoding="utf-8",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");w.writeheader();w.writerows(rows)
def quality(v,required):
 t=(v.get("title") or [""])[0].strip()
 if not t or len(t)<TITLE_LENGTH or EXCLUDE.search(t) or v.get("type") not in TYPE:return False
 low=t.lower()
 if any(x not in low for x in required):return False
 if not v.get("DOI") or not v.get("author") or not v.get("container-title"):return False
 y=year_of(v)
 return 1970<=y<=2026 and not ("correction" in low or "erratum" in low)
def main():
 fields,existing=load()
 known={r["DOI"].lower() for r in existing if r.get("DOI")}
 seen_titles={re.sub(r"\\W+"," ",r["Title"].casefold()).strip() for r in existing}
 for c in ["Folder_Path","PDF_URL","Local_PDF_Path","Access_Type","License_Notes","Source_Checked_On"]:
  if c not in fields:fields.append(c)
 additions=[];queries=[];seq=24
 def count_scholarly():
  return sum(not r["Reference_ID"].startswith("TECH-") for r in existing+additions)
 for folder,chapters,query,required,quota in TOPICS:
  if count_scholarly()>=TARGET_SCHOLARLY:break
  try:results=fetch(query)
  except Exception as e:
   print("QUERY ERROR",query,str(e),flush=True);queries.append({"query":query,"error":str(e)});continue
  accepted=0
  for v in results:
   if accepted>=quota or count_scholarly()>=TARGET_SCHOLARLY:break
   if not quality(v,required):continue
   doi=v["DOI"].lower()
   title=re.sub(r"\\W+"," ",v["title"][0].casefold()).strip()
   if doi in known or title in seen_titles:continue
   r=row_for(v,folder,chapters);r["Reference_ID"]=f"EN-{seq:03d}";seq+=1
   known.add(doi);seen_titles.add(title);additions.append(r);accepted+=1
  queries.append({"query":query,"accepted":accepted})
  print("SEARCH",query,"accepted",accepted,"scholarly",count_scholarly(),flush=True)
  time.sleep(2.0)
 if count_scholarly()<TARGET_SCHOLARLY:
  print("BELOW TARGET: records missing; do not pad with unverified references",flush=True)
  # Do not destroy old references if remote API quota was exhausted.
 write(fields,existing+additions)
 for r in additions:
  folder=ROOT/r["Folder_Path"];folder.mkdir(parents=True,exist_ok=True)
  (folder/(r["Reference_ID"]+".md")).write_text(
   f'# {r["Title"]}\n\n**{r["Authors"]}**, {r["Year"]}. *{r["Publication"]}*.\n\n'
   f'- [DOI — nguồn xuất bản]({r["URL"]})\n'
   f'- **Verification:** publisher-deposited Crossref metadata / title-screened. **Full text not read.**\n'
   f'- **Chapters:** {r["Thesis_Chapters"]}\n'
   f'- **Folder:** \\u0060{r["Folder_Path"]}\\u0060\n'
   f'- **PDF:** Not archived; redistribution permission unknown.\n\n'
   '## Reading checklist\n'
   '- [ ] Verify bibliographic year, author, venue, pages and corrected DOI.\n'
   '- [ ] Read methods, equations, limitations and experimental setup.\n'
   '- [ ] Record original page numbers and relevance to BC7 and Haar preprocessing.\n'
   '- [ ] Mark verified_full only after human source check; record reading notes.\n',encoding="utf-8")
 audit={"source":"https://api.crossref.org/works","metadata_api":"publisher deposited; not full paper verification",
  "date":"2026-12-05","initial_count":len(existing),"new_scholarly":len(additions),
  "scientific_count":count_scholarly(),"total_register":len(existing)+len(additions),
  "queries":queries,"caution":"Do not cite new entries as fully read or confirmed novel. Academic relevance title-screened only."}
 (LIB/"CROSSREF_DISCOVERY_AUDIT.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print("RESULT",json.dumps({k:audit[k] for k in ("initial_count","new_scholarly","scientific_count","total_register")}),flush=True)
if __name__=="__main__":main()
