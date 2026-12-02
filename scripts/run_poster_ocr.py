"""Reproducible diagnostic adaptation of the DH150 OCR lab; no API credentials."""
from pathlib import Path
import csv, hashlib, importlib.metadata, json, re, shutil, subprocess, sys
from datetime import datetime, timezone
import cv2
import jiwer

HERE=Path(__file__).resolve().parent
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--image',type=Path,default=HERE/'95505481_source.jpg' if (HERE/'95505481_source.jpg').exists() else HERE/'output/cancer-poster-review/images/95505481.jpg')
parser.add_argument('--outdir',type=Path,default=HERE/'output'/'first-poster')
args=parser.parse_args()
OUT=args.outdir.resolve()
OUT.mkdir(parents=True,exist_ok=True)
IMAGE=args.image.resolve()
if IMAGE!=(OUT/'95505481_source.jpg').resolve(): shutil.copyfile(IMAGE,OUT/'95505481_source.jpg')

# Established by visually reading the source before the OCR run.
# This is ASSISTANT-PREPARED, not an independent human/student transcription.
REGIONS=[
 {'id':'heading','box':[0,0,954,180], 'reference':"OBEY cancer's danger signals"},
 {'id':'instruction','box':[450,180,950,330], 'reference':'Go to a physician if you have'},
 {'id':'warnings','box':[440,340,950,1010], 'reference':'''1 ANY SORE THAT DOES NOT HEAL PARTICULARLY ABOUT THE TONGUE MOUTH OR LIPS
2 PERSISTENT HOARSENESS THAT LASTS LONGER THAN TWO WEEKS
3 ANY PERSISTENT LUMP OR THICKENING ESPECIALLY IN THE BREAST
4 PERSISTENT INDIGESTION DEVELOPING SUDDENLY IN MIDDLE LIFE
5 ANY IRREGULAR BLEEDING OR DISCHARGE FROM ANY BODY OPENING
6 SUDDEN CHANGES IN THE FORM OR RATE OF GROWTH OF A MOLE OR WART'''},
 {'id':'sponsor','box':[475,1030,950,1105], 'reference':'U.S. PUBLIC HEALTH SERVICE IN COOPERATION WITH THE AMERICAN SOCIETY FOR THE CONTROL OF CANCER'},
 {'id':'closing','box':[240,1120,954,1205], 'reference':'Do not wait for pain'},
]
CRITICAL={
 'referral_instruction':'go to a physician if you have',
 'nonhealing_warning':'does not heal',
 'duration_threshold':'longer than two weeks',
 'breast_qualifier':'especially in the breast',
 'sudden_onset_qualifier':'developing suddenly in middle life',
 'no_pain_required':'do not wait for pain',
}
def normalize(s):
 s=s.replace('’',"'")
 s=re.sub(r'(?<=[A-Za-z])-\s*\n\s*(?=[A-Za-z])','',s)
 s=re.sub(r'[^a-z0-9\s]','',s.lower())
 return re.sub(r'\s+',' ',s).strip()

protocol={
 'reference_status':'Assistant-prepared visual transcription, pending independent student/human verification. Provisional scores, not demonstrated human-versus-AI accuracy.',
 'reference_frozen_before_ocr':True,
 'scope':'All main public-message text, including six warning numbers and sponsor. Excludes artist signature, production credit and tiny WPA seal. Entire image is OCRed; fixed boxes only define scoring regions.',
 'regions':REGIONS,
 'normalization':'Join alphabetic word breaks at hyphen-newline; lowercase; remove punctuation; collapse whitespace. Preserve numerals and negation words. Word and character tokenizations are distinct.',
 'conditions':['source color image, unchanged','grayscale only','class lab: grayscale + GaussianBlur(5,5) + Otsu binary'],
 'tesseract_config':'Initial three conditions: -l eng --oem 3 --psm 1. Follow-up: unchanged original with --psm 11, sparse text.',
 'followup_rationale':'After inspecting the first three outputs, major omissions and page-segmentation warnings justified one sparse-text follow-up. This is an exploratory adaptation, not a held-out validation.',
 'hypothesis_selection':'No post-hoc correction, no dictionary repair, no choosing best region from different conditions. Report all conditions.',
 'region_aggregation':'Assign each recognized word to a predefined region by the center of its TSV box. Preserve engine order within regions; concatenate regions in predetermined reading order. This controls region order only, not recognition errors.',
 'critical_check':'Six predeclared literal phrase checks, case/punctuation normalized; these are illustrative meaning-bearing units, not a validated clinical scoring scale.',
 'limitations':['One poster, one run per condition; no claim about model performance in general.','No independent human reference yet.','No Gemini run: this lab obtains its key from Colab userdata; no key was available in this runtime.','Manual region boundaries assist evaluation; raw outputs and word boxes are retained.'],
}
(OUT/'protocol.json').write_text(json.dumps(protocol,ensure_ascii=False,indent=2))
(OUT/'reference_pending_human_review.txt').write_text('\n\n'.join(r['reference'] for r in REGIONS))

img=cv2.imread(str(IMAGE))
assert img is not None
assert (img.shape[1],img.shape[0])==(954,1225)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
blur=cv2.GaussianBlur(gray,(5,5),0)
otsu_value,binary=cv2.threshold(blur,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
cv2.imwrite(str(OUT/'grayscale.png'),gray)
cv2.imwrite(str(OUT/'lab_threshold.png'),binary)
conditions=[('original',IMAGE,1),('grayscale',OUT/'grayscale.png',1),('lab_threshold',OUT/'lab_threshold.png',1),('original_sparse_followup',IMAGE,11)]
results=[]
for name,path,psm in conditions:
 base=OUT/name
 proc=subprocess.run(['tesseract',str(path),str(base),'-l','eng','--oem','3','--psm',str(psm),'txt','tsv'],text=True,capture_output=True,check=True)
 (OUT/f'{name}_engine_log.txt').write_text(proc.stderr)
 with (OUT/f'{name}.tsv').open() as f: words=list(csv.DictReader(f,delimiter='\t'))
 region_scores=[]; recognized=[]; references=[]
 for region in REGIONS:
  x0,y0,x1,y1=region['box']; chosen=[]
  for word in words:
   if word['level']!='5' or not word.get('text','').strip(): continue
   cx=int(word['left'])+int(word['width'])/2; cy=int(word['top'])+int(word['height'])/2
   if x0<=cx<x1 and y0<=cy<y1: chosen.append(word)
  # Retain line breaks so the predeclared hyphen-newline rule remains usable.
  lines=[]; previous=None
  for word in chosen:
   key=tuple(word[k] for k in ['page_num','block_num','par_num','line_num'])
   if key!=previous: lines.append([]); previous=key
   lines[-1].append(word['text'])
  text='\n'.join(' '.join(line) for line in lines)
  ref=normalize(region['reference']); hyp=normalize(text)
  w=jiwer.process_words(ref,hyp); c=jiwer.process_characters(ref,hyp)
  region_scores.append({'region':region['id'],'reference':region['reference'],'recognized':text,'normalized_reference':ref,'normalized_recognized':hyp,'reference_words':len(ref.split()),'wer':w.wer,'cer':c.cer,'substitutions':w.substitutions,'deletions':w.deletions,'insertions':w.insertions,'hits':w.hits})
  recognized.append(hyp); references.append(ref)
 ref=' '.join(references); hyp=' '.join(recognized)
 w=jiwer.process_words(ref,hyp); c=jiwer.process_characters(ref,hyp)
 (OUT/f'{name}_alignment.txt').write_text(jiwer.visualize_alignment(w))
 result={'condition':name,'psm':psm,'reference_words':len(ref.split()),'reference_characters':len(ref),'wer':w.wer,'cer':c.cer,'substitutions':w.substitutions,'deletions':w.deletions,'insertions':w.insertions,'hits':w.hits,'regions':region_scores,'critical_literal_checks':{k:normalize(v) in hyp for k,v in CRITICAL.items()}}
 results.append(result)

record={
 'run_utc':datetime.now(timezone.utc).isoformat(),
 'source_sha256':hashlib.sha256(IMAGE.read_bytes()).hexdigest(),
 'tesseract_version':subprocess.check_output(['tesseract','--version'],text=True).splitlines()[0],
 'python_version':sys.version.split()[0],
 'packages':{p:importlib.metadata.version(p) for p in ['opencv-python-headless','jiwer','numpy']},
 'otsu_threshold':otsu_value,
 'reference_status':protocol['reference_status'],
 'results':results,
}
(OUT/'ocr_results.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
if Path(__file__).resolve()!=(OUT/'run_poster_ocr.py').resolve(): shutil.copyfile(Path(__file__),OUT/'run_poster_ocr.py')
(OUT/'requirements.txt').write_text('\n'.join(f'{p}=={importlib.metadata.version(p)}' for p in ['opencv-python-headless','jiwer','numpy'])+'\n')
print(json.dumps({k:record[k] for k in ['tesseract_version','source_sha256','otsu_threshold']},ensure_ascii=False))
for r in results:
 print(json.dumps({k:r[k] for k in ['condition','reference_words','wer','cer','substitutions','deletions','insertions','critical_literal_checks']},ensure_ascii=False))
 print('RECOGNIZED',r['condition'])
 for region in r['regions']: print(region['region']+': '+region['recognized'])
