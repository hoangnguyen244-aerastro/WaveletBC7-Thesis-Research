"""Seed recognized foundational works via exact Crossref DOI metadata, not guesses.

Only adds papers for which the DOI response has a suitable title/venue.
Not a full-text reading tool. Runs once safely and idempotently.
"""
from pathlib import Path
from urllib import request, parse, error
import csv, json, time, re
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"01_Literature/references.csv"
# Exact identifiers to check, rather than inventing author/year/venue.
SEEDS=[
("10.1109/TSMC.1973.4309314","05_Texture_Features","3;5"),
("10.1214/aos/1176344552","07_Statistics_Experiments","4;5"),
("10.1109/TPAMI.1986.4767851","05_Texture_Features","3;5"),
("10.1109/97.995823","04_Image_Quality","2;5"),
("10.1109/ACSSC.2003.1292216","04_Image_Quality","2;5"),
("10.1109/TIP.2011.2109730","04_Image_Quality","2;5"),
("10.1109/TIP.2013.2293423","04_Image_Quality","2;5"),
("10.1109/MSP.2008.930649","04_Image_Quality","2;5"),
("10.1109/TPAMI.2002.1017623","05_Texture_Features","3;5"),
("10.1109/TIP.2003.818640","03_Adaptive_Threshold","2;3"),
("10.1109/83.503908","02_Wavelet_Math","2"),
("10.1109/83.258085","02_Wavelet_Math","2"),
("10.1137/S0036144595286532","02_Wavelet_Math","2"),
("10.1002/cpa.3160450502","02_Wavelet_Math","2"),
("10.1002/cpa.3160410705","02_Wavelet_Math","2"),
("10.1109/TCOM.1983.1095851","02_Wavelet_Math","2"),
("10.1109/TCOM.1979.1094459","01_Texture_BC7","1"),
("10.1145/882404.882417","01_Texture_BC7","1"),
("10.1145/1071866.1071870","01_Texture_BC7","1"),
("10.1145/237170.237255","01_Texture_BC7","1"),
("10.1109/CVPR.2018.00068","04_Image_Quality","2;5")
]
EXCLUDE_IDS={"EN-058":"seismology not image/texture compression","EN-061":"biomedical evoked potentials not texture","EN-062":"irregular abstract wavelet not applied RGB compression","EN-081":"watermarking distinct primary task","EN-042":"texture segmentation in video unrelated BC7"}
def crossref(doi):
 url="https://api.crossref.org/works/"+parse.quote(doi,safe="")
 req=request.Request(url,headers={"User-Agent":"WaveletBC7-Research-Crossref-DOI-check/1.0"})
 for n in range(3):
  try:
   with request.urlopen(req,timeout=25) as x:return json.load(x)["message"]
  except error.HTTPError as e:
   if e.code in (429,503) and n<2:time.sleep(8*(n+1));continue
   print("DOI ERROR",doi,e.code);return None
  except Exception as e:print("DOI ERROR",doi,str(e));return None
def main():
 with P.open(newline="",encoding="utf-8-sig") as f:rd=csv.DictReader(f);cols=list(rd.fieldnames);rows=list(rd)
 known={r["DOI"].lower():r for r in rows if r.get("DOI")}
 old={r["Reference_ID"]:r for r in rows}
 for ident,why in EXCLUDE_IDS.items():
  if ident in old:
   old[ident]["Verification_Status"]="excluded"
   old[ident]["Notes"] += " | Excluded from active thesis bibliography: "+why
 seq=max(int(r["Reference_ID"].split("-")[1]) for r in rows if re.fullmatch(r"EN-\d+",r["Reference_ID"]))+1
 added=[]
 for doi,category,chapters in SEEDS:
  v=crossref(doi)
  if not v:continue
  title=(v.get("title") or [""])[0].strip()
  if not title or not v.get("author") or not v.get("container-title"):continue
  if doi.lower() in known:
   r=known[doi.lower()]
   print("EXISTING",r["Reference_ID"],title)
   continue
  y=v.get("published",{}).get("date-parts",[[0]])[0][0]
  if not 1970<=int(y)<=2026:continue
  shorttitle=title.lower()
  if not any(w in shorttitle for w in ["image","texture","compression","wavelet","denois","quality","sampling","bootstrap","multiscale","detection","coding","shrink","orthonormal","biorthogonal","lifting","similarity","filter","error"]):
   print("SKIP UNRELATED",doi,title);continue
  r={k:"" for k in cols}
  r.update({"Reference_ID":f"EN-{seq:03d}","Authors":"; ".join((a.get("given","")+" "+a.get("family","")).strip() for a in v["author"][:5]),
  "Title":title,"Year":str(y),"Language":"EN","Publication":v["container-title"][0],
  "DOI":doi.lower(),"URL":"https://doi.org/"+doi,"Topic":category.lower(),"Thesis_Chapters":chapters,
  "Verification_Status":"crossref_metadata_screened","Reading_Status":"Not read",
  "Notes":"Exact Crossref DOI metadata; full text NOT yet reviewed.","Folder_Path":"01_Literature/English/"+category,
  "Access_Type":"publisher DOI; redistribution rights unverified","License_Notes":"No PDF copy without verified redistribution rights","Source_Checked_On":"2026-12-05"})
  rows.append(r);known[doi.lower()]=r;added.append(r);seq+=1
  time.sleep(0.35)
 with P.open("w",newline="",encoding="utf-8") as f:
  wr=csv.DictWriter(f,fieldnames=cols);wr.writeheader();wr.writerows(rows)
 for r in added:
  folder=ROOT/r["Folder_Path"];folder.mkdir(parents=True,exist_ok=True)
  (folder/(r["Reference_ID"]+".md")).write_text(
   f'# {r["Title"]}\n\nAuthors: {r["Authors"]} ({r["Year"]}). {r["Publication"]}.\n\n'
   f'[DOI / publisher]({r["URL"]})\n\n'
   f'**Status:** Crossref exact DOI metadata; article has not yet been read in full. '
   f'**Relevance:** Chapter {r["Thesis_Chapters"]}.\n\n'
   'Do not claim findings from this entry until its methods, figures and original pages have been checked.\n',
   encoding="utf-8")
 audit={"seed_dois":len(SEEDS),"added":len(added),"excluded_ids":EXCLUDE_IDS,
 "total_records":len(rows),"active_scholarly":sum(r["Verification_Status"]!="excluded" and not r["Reference_ID"].startswith("TECH-") for r in rows),
 "notes":"Publisher DOI metadata; not all papers fully read."}
 (ROOT/"01_Literature"/"CURATED_DOI_AUDIT.json").write_text(json.dumps(audit,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print("FINAL",audit,flush=True)
if __name__=="__main__":main()
