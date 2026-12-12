import json, copy, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / 'tools'))
from kids_gate import check
spec = json.load(open(root / 'examples/worked-scene/scene.spec.json', encoding='utf-8'))
rules = json.load(open(root / 'rules/kids_rules.json', encoding='utf-8'))

def errs(mut):
    s = copy.deepcopy(spec); mut(s); return check(s, rules)[0]

def test_example_passes():
    assert errs(lambda s: None) == []

def test_long_shot_refused():
    def m(s):
        s['shots'][1]['frames'][1] += 120
        for x in s['shots'][2:]:
            x['frames'] = [x['frames'][0] + 120, x['frames'][1] + 120]
    assert any('أطول' in e for e in errs(m))

def test_no_sound_refused():
    assert any('cue صوتي' in e for e in errs(lambda s: s['shots'][3].update(sound=[])))

def test_no_participation_refused():
    assert any('participation' in e for e in errs(lambda s: s['shots'][4].pop('participation')))

def test_low_contrast_refused():
    assert any('تباين' in e for e in errs(lambda s: s['palette'].update(figure_line='#CCE0F0')))

def test_flash_refused():
    assert any('وميض' in e for e in errs(lambda s: s['shots'][5].update(flashes_per_second=5)))

def test_no_refrain_refused():
    def m(s):
        for x in s['shots']: x.pop('refrain', None)
    assert any('refrain' in e for e in errs(m))

def test_loud_ending_refused():
    assert any('أعلى' in e for e in errs(lambda s: s['shots'][-1]['sound'][0].update(gain=0.9)))

def test_too_many_colours_refused():
    assert any('ألوان' in e for e in errs(lambda s: s['palette'].update(accents=['#111111']*6)))

def test_long_caption_refused():
    assert any('كلمات' in e for e in errs(lambda s: s['shots'][0]['captions'][0].update(text='يلا يا اصحابي نعد كلنا مع بعض')))

if __name__ == '__main__':
    n = 0
    for k, v in list(globals().items()):
        if k.startswith('test_'):
            v(); n += 1; print('ok', k)
    print(n, 'tests passed')
