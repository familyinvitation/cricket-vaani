"""Cricket Vaani milestone 1: fictional replay, two independent demo videos."""
import argparse
import json
import shutil
import subprocess
import wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent

def run(args):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)

def replay(events):
    runs = wickets = balls = 0
    seen = set()
    states = []
    for e in events:
        if e['id'] in seen:
            continue
        seen.add(e['id'])
        if e['kind'] not in {'delivery', 'wide', 'no_ball'}:
            raise ValueError('Unsupported demo event')
        if not isinstance(e['runs'], int) or e['runs'] < 0:
            raise ValueError('Invalid runs')
        if e['kind'] != 'delivery' and e.get('wicket', False):
            raise ValueError('Illegal-delivery wickets are outside this demo')
        runs += e['runs']
        wickets += int(e.get('wicket', False))
        balls += e['kind'] == 'delivery'
        if wickets > 10:
            raise ValueError('Too many wickets')
        states.append(dict(e, total=runs, wickets=wickets, balls=balls,
                           overs=f'{balls // 6}.{balls % 6}'))
    return states

def commentary(s, lang):
    if lang == 'en':
        action = ('Wide ball.' if s['kind'] == 'wide' else 'No ball.' if s['kind'] == 'no_ball'
                  else 'A wicket falls!' if s.get('wicket') else 'Four runs!' if s['runs'] == 4
                  else 'Six runs!' if s['runs'] == 6 else 'No run.' if s['runs'] == 0
                  else f"{s['runs']} runs.")
        return f"{action} India, {s['total']} for {s['wickets']}, after {s['balls']} legal deliveries."
    action = ('वाइड गेंद।' if s['kind'] == 'wide' else 'नो बॉल।' if s['kind'] == 'no_ball'
              else 'विकेट गिर गया!' if s.get('wicket') else 'चौका!' if s['runs'] == 4
              else 'छक्का!' if s['runs'] == 6 else 'कोई रन नहीं।' if s['runs'] == 0
              else f"{s['runs']} रन।")
    return f"{action} भारत का स्कोर {s['total']} रन पर {s['wickets']} विकेट। {s['balls']} वैध गेंदें पूरी।"

def font(size):
    candidates = ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
                  '/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf']
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)

def scoreboard(s, lang, path):
    im = Image.new('RGB', (1280, 720), '#091728')
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((60, 185, 1220, 560), radius=24, fill='#142b40')
    for xy, txt, size, color in [((60,45),'CRICKET VAANI',46,'#ffffff'),
        ((60,110),f"FICTIONAL DEMO | {'ENGLISH' if lang == 'en' else 'HINDI'}",24,'#59dbc1'),
        ((100,215),'INDIA vs WEST INDIES',36,'white'),
        ((100,290),f"{s['total']} / {s['wickets']}",96,'#59dbc1'),
        ((100,415),f"OVERS {s['overs']}   |   INDIA BATTING",32,'white'),
        ((100,485),f"EVENT {s['id']}  |  {s['kind'].upper()}  |  RUNS {s['runs']}",26,'#b8cddd'),
        ((60,600),'SYNTHETIC VOICE | TEMPLATE COMMENTARY | NOT A LIVE MATCH',23,'#b8cddd'),
        ((60,645),'Every ball. Every wicket. Your language.',24,'white')]:
        d.text(xy,txt,font=font(size),fill=color)
    im.save(path)

def make_video(states, lang, out, silent=False):
    work = out / lang
    work.mkdir(parents=True, exist_ok=True)
    records = []
    segments = []
    for index, s in enumerate(states):
        text = commentary(s, lang)
        wav = work / f'{index:03}.wav'
        png = work / f'{index:03}.png'
        clip = work / f'{index:03}.mp4'
        if silent:
            with wave.open(str(wav),'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(22050)
                w.writeframes(b'\0\0' * 22050)
        else:
            subprocess.run(['espeak-ng','-v',lang,'-s','155','-w',str(wav),'--stdin'],
                           input=text.encode('utf-8'), check=True)
        with wave.open(str(wav)) as w:
            duration = w.getnframes() / w.getframerate() + 0.8
        scoreboard(s, lang, png)
        run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate','25',
             '-i',str(png),'-i',str(wav),'-t',str(duration),'-vf','format=yuv420p',
             '-c:v','libx264','-preset','ultrafast','-c:a','aac','-ar','48000','-ac','2',
             '-af','apad',str(clip)])
        segments.append(f"file '{clip.name}'")
        records.append({'event_id':s['id'],'text':text,'score':f"{s['total']}/{s['wickets']}",'overs':s['overs']})
    (work/'concat.txt').write_text('\n'.join(segments),encoding='utf-8')
    run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0',
         '-i',str(work/'concat.txt'),'-c','copy','-movflags','+faststart',
         str(out/f'cricket-vaani-{lang}.mp4')])
    (out/f'commentary-{lang}.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
    shutil.rmtree(work)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--events',type=Path,default=ROOT/'data/sample_match.json')
    p.add_argument('--output',type=Path,default=ROOT/'output')
    p.add_argument('--silent-test',action='store_true',help='Internal rendering test; NO speech')
    a = p.parse_args()
    for tool in ['ffmpeg'] + ([] if a.silent_test else ['espeak-ng']):
        if not shutil.which(tool):
            p.error(f'Missing {tool}; use the GitHub workflow to install dependencies automatically.')
    states = replay(json.loads(a.events.read_text(encoding='utf-8')))
    if not states:
        p.error('No events to replay')
    a.output.mkdir(parents=True,exist_ok=True)
    for lang in ('en','hi'):
        make_video(states,lang,a.output,a.silent_test)
    (a.output/'manifest.json').write_text(json.dumps({'fictional':True,'speech':not a.silent_test,
        'languages':['en','hi'],'events':len(states),'final_score':f"{states[-1]['total']}/{states[-1]['wickets']}"},indent=2))
    print('Created two separate demo videos in',a.output)

if __name__ == '__main__':
    main()
