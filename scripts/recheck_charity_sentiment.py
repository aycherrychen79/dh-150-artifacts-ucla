"""Reproduce the saved VADER scores and check thresholds and local wording.
Run with Python and nltk==3.10.4. Downloads the official NLTK VADER lexicon.
Original passages and labels are never overwritten.
"""
import json
import hashlib
from pathlib import Path
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer, SentiText

ROOT=Path(__file__).resolve().parent.parent
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon',quiet=True,raise_on_error=True)
class TracedAnalyzer(SentimentIntensityAnalyzer):
    def score_valence(self,sentiments,text):
        self.last_sentiments=list(sentiments)
        return super().score_valence(sentiments,text)
a=TracedAnalyzer()
rows=json.loads((ROOT/'assets/data/charity-sentiment-comparison.json').read_text())['rows']
def label(v,t):
    return 'positive' if v>t else 'negative' if v< -t else 'neutral'
reproduction=[]
for r in rows:
    score=a.polarity_scores(r['text'])
    assert score['compound']==r['vader_compound'],(r['id'],score)
    reproduction.append({'id':r['id'],'compound':score['compound'],'manual':r['manual'],'class_cutoffs_0_33':label(score['compound'],.33),'documented_cutoffs_0_05':label(score['compound'],.05)})
def record(name,text):
    scores=a.polarity_scores(text)
    words=SentiText(text,a.constants.PUNC_LIST,a.constants.REGEX_REMOVE_PUNCTUATION).words_and_emoticons
    trace=[{'token':w,'effective_valence':s} for w,s in zip(words,a.last_sentiments) if s!=0]
    return {'variant':name,'text':text,'scores':scores,'label_class_cutoffs':label(scores['compound'],.33),'effective_token_values':trace}
p1=rows[0]['text'];p6=rows[5]['text']
variants=[record('Original P1',p1),record('P1 with only personal name Charity replaced by Alex',p1.replace('Charity','Alex',1)),record('Original P6',p6),record('P6 with only filler kind of like removed',p6.replace('kind of like ','')),record('P6 with only best replaced by right',p6.replace('best for me','right for me')),record('P6 with filler kind of like removed and best replaced by right',p6.replace('kind of like ','').replace('best for me','right for me'))]
result={'purpose':'Follow-up checks by the AI assistant, separate from the student Colab run. Modified texts are diagnostic copies, not corrections to the source.','checked_on':'2026-12-01','nltk_version':nltk.__version__,'lexicon_sha256':hashlib.sha256(a.lexicon_file.encode('utf-8')).hexdigest(),'threshold_provenance':'Both supplied AccessingAIandSentiment notebooks use compound >0.33 and <-0.33. Official VADER README documents typical cutoffs >=0.05 and <=-0.05. No saved score is at a boundary.','reproduction':reproduction,'threshold_check':{'same_labels':sum(x['class_cutoffs_0_33']==x['documented_cutoffs_0_05'] for x in reproduction),'total':len(rows),'manual_agreement_both_settings':sum(x['manual']==x['class_cutoffs_0_33'] for x in reproduction)},'local_wording_checks':variants,'limits':'These are local sensitivity checks. Replacing words can alter meaning. No Gemini rerun, independent annotator, cross-story generalization, or new analysis form is claimed. Effective token values include NLTK rules; the lexicon listing alone is not a record of actual contributions.'}
(ROOT/'assets/data/charity-sentiment-sensitivity.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'threshold_check':result['threshold_check'],'variants':[{'name':x['variant'],'score':x['scores']['compound'],'label':x['label_class_cutoffs'],'trace':x['effective_token_values']} for x in variants]},ensure_ascii=False,indent=2))
