#!/usr/bin/env python3
"""source/*.score から midi/*.mid を作る。標準の Python 3 だけで動く。
Builds midi/*.mid from source/*.score. Standard library only.
使い方 / usage: python3 tools/make_midi.py [出力先 / output folder (default: midi)]"""
import json, os, struct, sys, zlib
from fractions import Fraction as F
N = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def key(n):
    p, i = N[n[0]], 1
    while n[i] in '#b': p += 1 if n[i] == '#' else -1; i += 1
    return p + 12 * (int(n[i:]) + 1)
def vlq(v):
    b = [v & 127]; v >>= 7
    while v: b.append(v & 127 | 128); v >>= 7
    return bytes(reversed(b))
GM = {'ASx': 65, 'TSx': 66, 'BSx': 67, 'Eu': 60, 'Ha': 46, 'Org': 19, 'Gl': 9, 'So': 40, 'Pf': 0, 'VcS': 42, 'VnS': 40, 'S': 53, 'A': 53, 'T': 53, 'B': 53, 'CA': 69, 'Picc': 72, 'Fl': 73, 'Ob': 68, 'Cl': 71, 'Fg': 70, 'Cfg': 70, 'Hn': 60, 'Tp': 56, 'Tb': 57, 'Tu': 58, 'Tim': 47, 'Vn1': 48, 'Vn2': 48, 'Vn3': 48, 'Vn4': 48, 'Cel': 8, 'BCl': 71, 'Va': 48, 'Vc': 48, 'Va2': 48, 'Vc2': 48, 'Cb': 43}
PAN = {'ASx': 60, 'TSx': 66, 'BSx': 72, 'Eu': 84, 'Ha': 34, 'Org': 64, 'Gl': 64, 'So': 60, 'Pf': 64, 'VcS': 64, 'VnS': 64, 'S': 48, 'A': 58, 'T': 70, 'B': 80, 'CA': 66, 'Picc': 58, 'Fl': 56, 'Ob': 70, 'Cl': 54, 'Fg': 74, 'Cfg': 74, 'Hn': 40, 'Tp': 78, 'Tb': 88, 'Tu': 92, 'Tim': 60, 'Vn1': 36, 'Vn2': 50, 'Vn3': 74, 'Vn4': 56, 'Cel': 46, 'BCl': 58, 'Va': 78, 'Vc': 88, 'Va2': 74, 'Vc2': 92, 'Cb': 98, 'Dr': 64}

class Score:
    def __init__(s, title, bar, parts, pizz=()):
        s.title, s.bar, s.notes, s.tempos, s.ctl = title, F(bar), [], [], []
        s.ch = {}; free = [c for c in range(16) if c != 9]
        for p in parts: s.ch[p] = 9 if p == 'Dr' else free.pop(0)
        s.prog = {p: 45 if p in pizz else GM.get(p, 0) for p in parts}
    def tempo(s, beat, bpm): s.tempos.append((F(beat), round(60e6 / bpm)))
    def program(s, part, bar, prog): s.ctl.append((s.at(bar), s.ch[part], 0xC0, prog, None))
    def cc(s, part, beat, n, v): s.ctl.append((F(beat), s.ch[part], 0xB0, n, v))
    def at(s, bar): return (F(bar) - 1) * s.bar
    def play(s, parts, bar, text, vel, tr=0, gate=F(9, 10), whole=True):
        """'C5:1 r:1/2 D5+F5:2 | …'。| ごとに小節の長さを検算する"""
        t0 = s.at(bar); t = t0
        for m, chunk in enumerate(text.split('|')):
            for tok in chunk.split():
                nm, d = tok.split(':'); d = F(d)
                if nm != 'r':
                    for p in parts.split():
                        for x in nm.split('+'): s.notes.append((t, d * gate, s.ch[p], key(x) + (tr[p] if isinstance(tr, dict) else tr), vel))
                t += d
            if whole: assert t - t0 == (m + 1) * s.bar, (s.title, bar + m, chunk, t - t0)
        return s
    def seconds(s, beat):
        sec, last, us = F(0), F(0), 500000
        for b, u in sorted(s.tempos):
            if b >= beat: break
            sec += (b - last) * us; last, us = b, u
        return float((sec + (beat - last) * us) / 1000000)
    def data(s, ppq=480, fmt=1, running=False, off0=False, shared=False):
        tk = lambda b: int(b * ppq + F(1, 2)); tr = {-1: [(0, 0, b'\xff\x03' + vlq(len(s.title.encode())) + s.title.encode()), *((tk(b), 0, bytes([0xff, 0x58, 4, n, d, 24, 8])) for b, n, d in getattr(s, 'meters', [(0, int(s.bar), 2)]))]}
        for b, u in s.tempos: tr[-1].append((tk(b), 0, b'\xff\x51\x03' + u.to_bytes(3, 'big')))
        for i, (p, c) in enumerate(s.ch.items()):
            e = tr[i] = [(0, 1, bytes([0xB0 | c, n, v])) for n, v in ((7, getattr(s, 'mix', {}).get(p, (round(getattr(s, 'vol', 100) * getattr(s, 'boost', {}).get(p, 1)),))[0]), (10, getattr(s, 'mix', {}).get(p, (0, PAN[p]))[1]), (91, 52))]
            if p != 'Dr': e.append((0, 1, bytes([0xC0 | c, s.prog[p]])))
            for b, ch, st, x, y in s.ctl:
                if ch == c: e.append((tk(b), 1, bytes([st | c, x] + ([y] if y is not None else []))))
            for t, d, ch, k, v in s.notes:
                if ch == c: e += [(tk(t), 2, bytes([0x90 | c, k, v])), (max(tk(t) + 1, tk(t + d)), 0, bytes([0x90 | c, k, 0]) if off0 else bytes([0x80 | c, k, 64]))]
        if fmt == 0: tr = {0: [e for v in tr.values() for e in v]}
        out = b''
        for i in sorted(tr):
            o, last, st = b'', 0, None
            for t, _, b in sorted(tr[i], key=lambda e: e[:2]):
                o += vlq(t - last); last = t
                o += b[1:] if running and b[0] < 0xF0 and b[0] == st else b
                st = b[0] if b[0] < 0xF0 else None
            o += b'\x00\xff\x2f\x00'; out += b'MTrk' + struct.pack('>I', len(o)) + o
        return b'MThd' + struct.pack('>IHHH', 6, fmt, len(tr), ppq) + out
    def check(s):
        last = {}
        for t, d, c, k, _ in sorted(s.notes):
            assert t >= last.get((c, k), 0), '%s: 同じパートの同じ音が重なっている 拍%s ch%d 鍵%d' % (s.title, t, c, k)
            last[(c, k)] = t + d
        # 旋律の拍の検査: 長い音は拍の頭に来やすい。拍の裏の音のほうが長いパートは、伴奏と半拍ずれている疑いで止める
        s.beat = {}; ms = [m[0] for m in getattr(s, 'meters', [(F(0),)])]; ph = lambda x: (x - max([m for m in ms if m <= x], default=0)) % 1 # 弱起（短い1小節め）の後は、そこから拍を数える
        for p in ('Picc', 'Fl', 'Ob', 'Cl', 'Tp', 'Vn1'):
            on = sorted({n[0] for n in s.notes if n[2] == s.ch.get(p)}); gap = [(x, min(y - x, 2)) for x, y in zip(on, on[1:])]
            head, off = [g for x, g in gap if ph(x) == 0], [g for x, g in gap if ph(x) == F(1, 2)]
            if len(head) > 7 and len(off) > 7: s.beat[p] = float(sum(head) / len(head) - sum(off) / len(off))
        bad = {p: round(v, 2) for p, v in s.beat.items() if v < 0} # ちょうど0は、ずっと同じ長さの音が続くパートで、手がかりが無いだけ
        bad = {p: v for p, v in bad.items() if p not in getattr(s, 'offbeat', ())} if isinstance(bad, dict) else bad # 印刷譜で裏の拍と確かめたパート
        assert not bad, '%s: 旋律が伴奏と半拍ずれている疑い %s' % (s.title, bad)
        return s
    def truth(s): return ''.join('%.6f %d %d %.6f\n' % (s.seconds(t), c, k, s.seconds(t + d) - s.seconds(t)) for t, d, c, k, _ in sorted(s.notes))

def full(name, parts, share=(), progs=(), bar=4):
    """総譜の全パート・全曲。source/*.score は、打ち直された総譜PDFの音符の位置から読み取った演奏データ（作り方は docs/HOW_IT_WAS_MADE.md）"""
    j = json.loads(zlib.decompress(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'source', name + '.score'), 'rb').read())); b = lambda t: F(t, j['ppq'])
    s = Score(j['title'], bar, parts.split()); to = dict(share); s.full = True; ch = lambda p: s.ch[to.get(p, p)]; g = {}
    for t, d, p, k, v in j['notes']: # 同じチャンネルに集めたパートの同じ音は1つにまとめる
        q = g.setdefault((ch(p), k), {}); o = q.get(t); q[t] = (max(d, o[0]), max(v, o[1])) if o else (d, v)
    for (c, k), q in g.items():
        ts = sorted(q)
        for t, nx in zip(ts, ts[1:] + [None]): d, v = q[t]; s.notes.append((b(t), b(min(d, nx - t) if nx else d), c, k, v))
    s.notes.sort(); s.tempos = [(b(t), round(60e6 / q)) for t, q in j['tempo']]
    assert len({t for t, q in j['tempo']}) == len(j['tempo']), ('同じ時刻に速さが2つある', name)
    sp = lambda t: [q for x, q in j['tempo'] if x <= t][-1]; short = [(float(t / j['ppq']), p, k) for t, d, p, k, v in j['notes'] if d / j['ppq'] * 60 / sp(t) < .012]; assert not short, ('長さがほとんどない音', name, short[:5])
    s.meters = [(b(t), n // 2, 2) if n % 2 == 0 and 'compound' not in j else (b(t), n, 3) for t, n in j['meter']] # n は1小節の8分音符の数。アプリの小節番号が楽譜と合うように、変わり目も書く
    for t, p, v in j['ctl']: s.ctl.append((b(t), ch(p), 0xB0, 11, v))
    for t, p, w in j['prog']: s.ctl.append((b(t), ch(p), 0xC0, 45 if w == 'pizz' else GM[p], None))
    for t, p, n in progs: s.ctl.append((F(t), s.ch[p], 0xC0, n, None))
    return s
def tellfull(): return full('william_tell', 'Picc Fl Ob CA Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', dict({'S%d' % i: 'CA' for i in range(1, 6)}, Tri='Dr', Cym='Dr', BD='Dr'), [(0, 'CA', 42), (653, 'CA', 69)]) # 冒頭のチェロ独奏5人は、あとで出るコーラングレとチャンネルを共用
def radetzkyfull(): return full('radetzky', 'Picc Fl Ob Cl Fg Hn Tp Tb Tu Dr Vn1 Vn2 Va Vc Cb')
ALL = 'Picc Fl Ob Cl Fg Hn Tp Tb Tu Tim Dr Vn1 Vn2 Va Vc Cb'; DRUM = dict(Tri='Dr', Cym='Dr', BD='Dr')
def peer1(): return full('peer1', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb', bar=3)
def peer2(): return full('peer2', 'Vn1 Vn2 Va Vc Cb')
def peer3(): return full('peer3', 'Dr Vn1 Vn2 Va Va2 Vc Vc2 Cb', DRUM, bar=3)
def peer4(): s = full('peer4', ALL, DRUM); s.offbeat = ('Picc', 'Fl', 'Ob', 'Cl'); return s # 初版の印刷譜で確認: 木管は2・4拍目に「16分2つ＋8分」の形で鳴り、長いほうの音が裏に来る
STR = 'Vn1 Vn2 Va Vc Cb'
def air(): return full('air', 'Vn1 Vn2 Va Vc Cb')
def canon(): return full('canon', 'Vn1 Vn2 Vn3 Vc Cb')
def nocturne(): return full('nocturne', 'Pf', bar=6)
def maiden(): return full('maiden', 'Pf')
def camp(): return full('camp', 'Pf', bar=3)
def fig(): return full('fig', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb')
def hallelujah(): return full('hallelujah', 'S A T B Tp Tim Vn1 Vn2 Va Vc Cb')
def dies(): s = full('dies', 'S A T B Cl Fg Tp Tb Tim Vn1 Vn2 Va Vc Cb'); s.offbeat = ('Vn1',); return s # 旧全集で確認: 第1バイオリンは2・4・6・23・26・53・55小節などで「8分＋4分＋4分＋4分＋8分」と裏拍から入る
def jtv(): return full('jtv', 'Pf', bar=3)
# ヴィヴァルディ「四季」。So は独奏バイオリン
def sea11(): return full('sea11', 'So Vn1 Vn2 Va Vc Cb')
def sea12(): return full('sea12', 'So Vn1 Vn2 Va', bar=3)
def sea13(): return full('sea13', 'So Vn1 Vn2 Va Vc Cb', bar=3)
def sea21(): return full('sea21', 'So Vn1 Vn2 Va Vc Cb', bar=F(3, 2))
def sea22(): return full('sea22', 'So Vn1 Vn2 Va Vc Cb')
def sea23(): return full('sea23', 'So Vn1 Vn2 Va Vc Cb', bar=3)
def sea31(): return full('sea31', 'So Vn1 Vn2 Va Vc Cb')
def sea32(): return full('sea32', 'So Vn1 Vn2 Va Vc', bar=3)
def sea33(): return full('sea33', 'So Vn1 Vn2 Va Vc Cb', bar=F(3, 2))
def sea41(): return full('sea41', 'So Vn1 Vn2 Va Vc Cb')
def sea42(): return full('sea42', 'So Vn1 Vn2 Va Vc Cb')
def sea43(): s = full('sea43', 'So Vn1 Vn2 Va Vc Cb', bar=F(3, 2)); s.offbeat = ('Vn1',); return s # 3/8拍子は1小節が1拍半なので、半拍ずれの検査は当てはまらない。拍は打ち直し版2つが一致
# ベートーベン 交響曲第5番「運命」
def fate1(): return full('fate1', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb', bar=2)
def fate2(): s = full('fate2', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb', bar=F(3, 2)); s.offbeat = ('Tp',); return s # 3/8拍子は1小節が1拍半なので、半拍ずれの検査は当てはまらない。トランペットの旋律は旧全集の印刷譜と全小節つき合わせ済み
def fate3(): return full('fate3', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb', bar=3)
def fate4(): return full('fate4', 'Picc Fl Ob Cl Fg Cfg Hn Tp Tb Tim Vn1 Vn2 Va Vc Cb')
def walkure(): s = full('walkure', 'Picc Fl Ob CA Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', bar=F(9, 2)); s.offbeat = ('Picc', 'Fl', 'Ob', 'Cl', 'Tp', 'Vn1'); return s # 9/8拍子は1拍が8分音符3つなので、半拍ずれの検査は当てはまらない。拍は印刷譜の玉の並びと全小節つき合わせ済み。バスクラリネットはクラリネットと、テューバはトロンボーンとチャンネルを共用
def elgar(): return full('elgar', 'Fl Ob Cl Fg Hn Tp Tb Tim Dr Ha Org Vn1 Vn2 Va Vc Cb', dict(Picc='Fl', Gl='Org')) # チャンネルは16までなので、ピッコロはフルートと、バスクラリネットはクラリネットと、コルネットはトランペットと、テューバはトロンボーンと、グロッケンはオルガンの休みの間にオルガンと共用
def carmen_toreador(): return full('carmen', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', DRUM, bar=2)
def carmen_intermezzo(): return full('cint', 'Fl Ob CA Cl Fg Hn Tim Ha Vn1 Vn2 Va Vc Cb')
def carmen_alcala(): s = full('cdrag', 'Fl Ob Cl Fg Dr Vn1 Vn2 Va Vc Cb', bar=2); s.offbeat = ('Fl',); return s # 印刷譜で確認: フルートは「休み・タ・タ｜タ・タ・休み」の合いの手ばかりで、裏拍の音の後に休みが来る
def carmen_fate(): return full('cfate', 'Fl Ob Cl Fg Hn Tp Tb Tim Ha Dr Vn1 Vn2 Va Vc Cb', bar=3)
def carmen_aragonaise(): s = full('carag', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Ha Dr Vn1 Vn2 Va Vc Cb', bar=F(3, 2)); s.offbeat = ('Tp',); return s # 印刷譜で確認: 51・53・59・61・99・101小節のコルネットは「休み＋8分2つ」
def carmen_habanera(): return full('chab', 'Fl Ob Cl Fg Hn Tp Tim Dr S A T Vn1 Vn2 Va Vc Cb', dict(B='T'), bar=2) # S=カルメンの歌、A=合唱の女声、T=合唱の男声（テノールとバス）
def carmen_seguidilla(): s = full('cseg', 'Fl Ob Cl Fg Hn Tp Tb Tim Ha S Vn1 Vn2 Va Vc Cb', dict(T='S'), bar=F(3, 2)); s.offbeat = ('Fl',); return s # S=カルメンとドン・ホセの歌。印刷譜で確認: フルートは30〜36・123〜132小節で8分の2つめと3つめに鳴る伴奏
def carmen_boheme(): s = full('cgyp', 'Picc Fl Ob Cl Fg Hn Tp Tim Ha Dr S Vn1 Vn2 Va Vc Cb', dict(Tb='S'), bar=3); s.offbeat = ('Vn1',); return s # 印刷譜で確認: 第1バイオリンは49〜92・108〜127小節などで「休み＋8分」の後打ちの伴奏。S=カルメン、フラスキータ、メルセデスの歌。歌が終わる170小節から、同じチャンネルでトロンボーンが鳴る
def carmen_couplets(): return full('ctor', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr S Vn1 Vn2 Va Vc Cb')
def verdi_dies(): return full('vdies', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr S Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)]) # S=合唱の4声部。オフィクレイドはトロンボーンと同じチャンネル。打楽器は大太鼓だけなので、オーケストラ用の打楽器の組（48番）を使う
def stars(): return full('stars', 'Picc Fl Ob Cl Fg ASx TSx BSx Tp Hn Tb Eu Tu Ha Gl Dr', progs=[(0, 'Dr', 48)]) # 吹奏楽の原曲。クラリネット5段・コルネット4段は1つのチャンネルにまとめる。Eu=ユーフォニアム（音の素材に無いのでホルンの音）
def tchaikovsky(): return full('tch', 'Pf Fl Ob Cl Fg Hn Tp Tb Tim Vn1 Vn2 Va Vc Cb', bar=3) # Pf=ピアノ独奏
def newworld1(): return full('dvo9_1', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Vn1 Vn2 Va Vc Cb', dict(BTb='Tb', Tu='Tb'), bar=2)
def newworld2(): return full('dvo9_2', 'Fl Ob CA Cl Fg Hn Tp Tb Tu Tim Vn1 Vn2 Va Vc Cb', dict(BTb='Tb'))
def newworld3(): return full('dvo9_3', 'Fl Ob Cl Fg Hn Tp Tim Dr Vn1 Vn2 Va Vc Cb', dict(Tri='Dr'), [(0, 'Dr', 48)], bar=3)
def newworld4(): return full('dvo9_4', 'Fl Ob Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', dict(BTb='Tb', Tu='Tb', Cym='Dr', Tri='Dr'), [(0, 'Dr', 48)])
def hungarian5full(): return full('hungarian5', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', dict(DRUM, BTb='Tb'), [(0, 'Dr', 48)], bar=2) # シュメリング編の管弦楽版。hungarian() は冒頭だけの試験用
def entertainer(): return full('entertainer', 'Pf', bar=2)
def promenade(): return full('promenade', 'Picc Fl Ob Cl Fg Hn Tp Tb Tu Vn1 Vn2 Va Vc Cb', bar=5)
def ninth1(): return full('beethoven9_1', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb', bar=2)
def ninth2(): return full('beethoven9_2', 'Fl Ob Cl Fg Hn Tp Tb Tim Vn1 Vn2 Va Vc Cb', dict(BTb='Tb'), bar=3)
def ninth3(): return full('beethoven9_3', 'Fl Ob Cl Fg Hn Tp Tim Vn1 Vn2 Va Vc Cb')
def ninth4(): s = full('beethoven9_4', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr S Vn1 Vn2 Va Vc Cb', DRUM, [(0, 'Dr', 48)]); s.offbeat = ('Picc',); s.mix = {'S': (80, 64)}; return s # 歌はほかの楽器と同じ音量では埋もれるので約6.5dB大きくし、中央に置く。8分の6拍子（332〜594小節）は1小節が1拍半2つなので、半拍ずれの検査は当てはまらない。ピッコロの音は印刷譜と重ねて確認
def orpheus(): s = full('orpheus', 'Fl Ob Cl Fg Hn Tp Tb Tim Dr Ha So Vn1 Vn2 Va Vc Cb', (), [(0, 'Dr', 48), (0, 'So', 42), (340, 'So', 40)]); s.mix = {'So': (66, 60)}; return s # So は独奏のチャンネル。前半はチェロ、中ほどからバイオリン
def elise(): return full('elise', 'Pf', bar=3)
def moon1(): return full('moon1', 'Pf', bar=4)
def moon2(): return full('moon2', 'Pf', bar=3)
def moon3(): return full('moon3', 'Pf', bar=4)
def turca(): return full('turca', 'Pf', bar=2)
def clair(): return full('clair', 'Pf', bar=4.5)
def et3(): return full('et3', 'Pf', bar=2)
def cello1_1(): return full('cello1_1', 'VcS', bar=4)
def cello1_2(): return full('cello1_2', 'VcS', bar=4)
def cello1_3(): return full('cello1_3', 'VcS', bar=3)
def cello1_4(): return full('cello1_4', 'VcS', bar=3)
def cello1_5(): return full('cello1_5', 'VcS', bar=3)
def cello1_6(): return full('cello1_6', 'VcS', bar=3)
def vnp3_1(): return full('vnp3_1', 'VnS', bar=3)
def vnp3_2(): return full('vnp3_2', 'VnS', bar=6)
def vnp3_3(): return full('vnp3_3', 'VnS', bar=4)
def vnp3_4(): return full('vnp3_4', 'VnS', bar=3)
def vnp3_5(): return full('vnp3_5', 'VnS', bar=4)
def vnp3_6(): return full('vnp3_6', 'VnS', bar=3)
def moz40_1(): return full('mozart40_1', 'Fl Ob Cl Fg Hn Vn1 Vn2 Va Vc Cb', bar=2)
def moz40_2(): return full('mozart40_2', 'Fl Ob Cl Fg Hn Vn1 Vn2 Va Vc Cb', bar=3)
def moz40_3(): return full('mozart40_3', 'Fl Ob Cl Fg Hn Vn1 Vn2 Va Vc Cb', bar=3)
def moz40_4(): return full('mozart40_4', 'Fl Ob Cl Fg Hn Vn1 Vn2 Va Vc Cb', bar=2)
NUTB = dict({p: 1.3 for p in ('Vn1', 'Vn2', 'Vn3', 'Vn4', 'Va', 'Va2', 'Vc', 'Cb')}, Ha=.85) # 弦は人数が多いので、管1本ずつより大きくする。そうしないと弦の旋律が埋もれる（測って決めた）
def nut1(): s = full('tchaikovsky_nut_1', 'Picc Fl Ob Cl Fg Hn Dr Vn1 Vn3 Vn2 Vn4 Va Va2', progs=[(0, 'Dr', 48)], bar=2); s.boost = NUTB; return s
def nut2(): s = full('tchaikovsky_nut_2', 'Fl Ob Cl Fg Hn Tp Tb Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=4); s.boost = NUTB; return s
def nut3(): s = full('tchaikovsky_nut_3', 'Fl Ob CA Cl BCl Fg Hn Cel Vn1 Vn2 Va Vc Cb', bar=2); s.boost = NUTB; s.offbeat = ('Fl', 'Vn1'); return s # 初版の印刷譜で確認: 低い弦が拍の頭、上の弦と木管が拍の裏を打つ形が続く
def nut4(): s = full('tchaikovsky_nut_4', 'Fl Ob CA Cl BCl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=2); s.boost = NUTB; return s
def nut5(): s = full('tchaikovsky_nut_5', 'Fl Ob CA Cl BCl Fg Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=F(3, 2)); s.boost = NUTB; s.offbeat = ('Vn1',); return s # 初版の印刷譜で確認: 3/8拍子は1小節が1拍半なので、半拍ずれの検査は当てはまらない
def nut6(): s = full('tchaikovsky_nut_6', 'Picc Fl Cl BCl Fg Hn Gl Vn1 Vn2 Va Vc Cb', bar=4); s.boost = NUTB; return s
def nut7(): s = full('tchaikovsky_nut_7', 'Fl Ob CA Cl BCl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=2); s.boost = NUTB; return s
def nut8(): s = full('tchaikovsky_nut_8', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Ha Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=3); s.boost = NUTB; return s
def donau(): s = full('strauss_donau', 'Fl Picc Ob Cl Fg Hn Tp Tb Tim Dr Ha Vn1 Vn2 Va Vc Cb', dict(Tu='Tb'), progs=[(0, 'Dr', 48)], bar=3); s.boost = NUTB; s.meters[0] = (F(0), 6, 3); return s # 序奏は6/8拍子
def pat1(): return full('pat1', 'Pf', bar=4)
def pat2(): return full('pat2', 'Pf', bar=2)
def pat3(): return full('pat3', 'Pf', bar=4)
def rev(): return full('rev', 'Pf', bar=4)
def koi(): return full('koi', 'Pf', bar=3)
def fan(): return full('fan', 'Pf', bar=4)
def ero(): return full('ero', 'Pf', bar=3)
def rai(): return full('rai', 'Pf', bar=4)
def kir(): return full('kir', 'Pf', bar=2)
def ama(): return full('ama', 'Pf', bar=3)
def ai(): return full('ai', 'Pf', bar=6)
def gym(): return full('gym', 'Pf', bar=3)
def tra(): return full('tra', 'Pf', bar=4)
def swan1(): s = full('tchaikovsky_swan_1', 'Fl Ob Cl Fg Hn Tp Tb Tim Ha Vn1 Vn2 Va Vc Cb', bar=4); s.boost = NUTB; return s
def swan2(): s = full('tchaikovsky_swan_2', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=3); s.boost = NUTB; return s
def swan3(): s = full('tchaikovsky_swan_3', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Vn1 Vn2 Va Vc Cb', bar=4); s.boost = NUTB; s.offbeat = ('Vn1',); return s # 初版の印刷譜で確認: 第1バイオリンは拍の裏から入って木管に答える
def swan4(): s = full('tchaikovsky_swan_4', 'Fl Ob Cl Fg Hn Tim Ha So VcS Vn1 Vn2 Va Vc Cb', bar=3); s.boost = NUTB; s.meters[0] = (F(0), 4, 2); s.offbeat = ('Vn1',); return s # 初版の印刷譜で確認: バイオリンのはじく音は休みの後の拍の裏。出だしの8小節は4/4拍子、8小節めはハープの独奏
def swan5(): s = full('tchaikovsky_swan_5', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=4); s.boost = NUTB; s.offbeat = ('Picc',); return s # 初版の印刷譜で確認: ピッコロは「16分2つ＋8分」の形で、長い音が裏に来る
def swan6(): s = full('tchaikovsky_swan_6', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Ha Vn1 Vn2 Va Vc Cb', progs=[(0, 'Dr', 48)], bar=4); s.boost = NUTB; return s
def moldau(): s = full('smetana_moldau', 'Picc Fl Ob Cl Fg Hn Tp Tb Tim Dr Ha Vn1 Vn2 Va Vc Cb', dict(BTb='Tb'), progs=[(0, 'Dr', 48)], bar=3); s.boost = NUTB; s.meters = [(t, n, d) if n == 6 else (t, n // 2, 2) for t, n, d in s.meters]; return s # 8分の6 → 4分の2（農民の結婚）→ 4分の4（月の光）→ 8分の6
def jupiter(): s = full('holst_jupiter', 'Fl Ob Cl Fg Hn Tp Tb Tu Tim Dr Ha Vn1 Vn2 Va Vc Cb', dict(Picc='Fl', CA='Ob', BCl='Cl', Cfg='Fg', BTb='Tb', TTu='Hn', Gl='Ha'), progs=[(0, 'Dr', 48), (0, 'Ha', 9), (430, 'Ha', 46), (553, 'Ha', 9), (F(1803, 2), 'Ha', 46), (922, 'Ha', 9)], bar=2); s.boost = NUTB; return s # チャンネルは16までなので、ピッコロはフルート、イングリッシュホルンはオーボエ、バスクラリネットはクラリネット、コントラファゴットはファゴット、バストロンボーンはトロンボーン、テナーチューバはホルンと共用。グロッケンは、ハープの休みの間にハープと共用。4分の2と4分の3が入れ替わる
def ekn1(): return full('ekn1', STR)
def ekn2(): return full('ekn2', STR, bar=2)
def ekn3(): return full('ekn3', STR, bar=3)
def ekn4(): return full('ekn4', STR)
def bach(): return full('bach', 'Ob Vn1 Vn2 Va Tp S A T B Vc Cb', bar=3)

PIECES = """Rossini_William_Tell_Overture tellfull
Strauss_I_Radetzky_March radetzkyfull
Bach_Jesu_Joy_of_Mans_Desiring bach
Grieg_Peer_Gynt_Suite1_1_Morning_Mood peer1
Grieg_Peer_Gynt_Suite1_2_Death_of_Ase peer2
Grieg_Peer_Gynt_Suite1_3_Anitras_Dance peer3
Grieg_Peer_Gynt_Suite1_4_Hall_of_the_Mountain_King peer4
Bach_Air_on_the_G_String air
Pachelbel_Canon canon
Mozart_Eine_kleine_Nachtmusik_1 ekn1
Mozart_Eine_kleine_Nachtmusik_2 ekn2
Mozart_Eine_kleine_Nachtmusik_3 ekn3
Mozart_Eine_kleine_Nachtmusik_4 ekn4
Chopin_Nocturne_Op9_No2 nocturne
Badarzewska_Maidens_Prayer maiden
Satie_Je_te_veux jtv
Liszt_La_Campanella camp
Mozart_Marriage_of_Figaro_Overture fig
Handel_Hallelujah_Chorus hallelujah
Mozart_Requiem_Dies_irae dies
Vivaldi_Four_Seasons_1_Spring_1 sea11
Vivaldi_Four_Seasons_1_Spring_2 sea12
Vivaldi_Four_Seasons_1_Spring_3 sea13
Vivaldi_Four_Seasons_2_Summer_1 sea21
Vivaldi_Four_Seasons_2_Summer_2 sea22
Vivaldi_Four_Seasons_2_Summer_3 sea23
Vivaldi_Four_Seasons_3_Autumn_1 sea31
Vivaldi_Four_Seasons_3_Autumn_2 sea32
Vivaldi_Four_Seasons_3_Autumn_3 sea33
Vivaldi_Four_Seasons_4_Winter_1 sea41
Vivaldi_Four_Seasons_4_Winter_2 sea42
Vivaldi_Four_Seasons_4_Winter_3 sea43
Beethoven_Symphony5_1 fate1
Beethoven_Symphony5_2 fate2
Beethoven_Symphony5_3 fate3
Beethoven_Symphony5_4 fate4
Wagner_Ride_of_the_Valkyries walkure
Elgar_Pomp_and_Circumstance_No1 elgar
Bizet_Carmen_Prelude_Toreador carmen_toreador
Bizet_Carmen_Intermezzo carmen_intermezzo
Bizet_Carmen_Dragoons_of_Alcala carmen_alcala
Bizet_Carmen_Prelude_Fate_Motif carmen_fate
Bizet_Carmen_Aragonaise carmen_aragonaise
Bizet_Carmen_Habanera carmen_habanera
Bizet_Carmen_Seguidilla carmen_seguidilla
Bizet_Carmen_Chanson_Boheme carmen_boheme
Bizet_Carmen_Toreador_Song carmen_couplets
Verdi_Requiem_Dies_Irae verdi_dies
Sousa_The_Stars_and_Stripes_Forever stars
Tchaikovsky_Piano_Concerto_No1_1st_Movement tchaikovsky
Dvorak_Symphony_No9_1st_Movement newworld1
Dvorak_Symphony_No9_2nd_Movement newworld2
Dvorak_Symphony_No9_3rd_Movement newworld3
Dvorak_Symphony_No9_4th_Movement newworld4
Brahms_Hungarian_Dance_No5 hungarian5full
Joplin_The_Entertainer entertainer
Mussorgsky_Ravel_Pictures_Promenade promenade
Beethoven_Symphony9_1 ninth1
Beethoven_Symphony9_2 ninth2
Beethoven_Symphony9_3 ninth3
Beethoven_Symphony9_4 ninth4
Offenbach_Orpheus_Overture orpheus
Beethoven_Fur_Elise elise
Beethoven_Moonlight_1 moon1
Beethoven_Moonlight_2 moon2
Beethoven_Moonlight_3 moon3
Beethoven_Pathetique_1 pat1
Beethoven_Pathetique_2 pat2
Beethoven_Pathetique_3 pat3
Mozart_Turkish_March turca
Debussy_Clair_de_lune clair
Chopin_Etude_Op10_No3 et3
Chopin_Etude_Op10_No12 rev
Chopin_Waltz_Op64_No1 koi
Chopin_Fantaisie_Impromptu_Op66 fan
Chopin_Polonaise_Op53 ero
Chopin_Prelude_Op28_No15 rai
Mozart_Variations_K265 kir
Debussy_La_fille_aux_cheveux_de_lin ama
Liszt_Liebestraum_No3 ai
Satie_Gymnopedie_No1 gym
Schumann_Traumerei tra
Bach_Cello_Suite_1_1_Prelude cello1_1
Bach_Cello_Suite_1_2_Allemande cello1_2
Bach_Cello_Suite_1_3_Courante cello1_3
Bach_Cello_Suite_1_4_Sarabande cello1_4
Bach_Cello_Suite_1_5_Menuets cello1_5
Bach_Cello_Suite_1_6_Gigue cello1_6
Bach_Violin_Partita_3_1_Prelude vnp3_1
Bach_Violin_Partita_3_2_Loure vnp3_2
Bach_Violin_Partita_3_3_Gavotte vnp3_3
Bach_Violin_Partita_3_4_Menuets vnp3_4
Bach_Violin_Partita_3_5_Bourree vnp3_5
Bach_Violin_Partita_3_6_Gigue vnp3_6
Mozart_Symphony_40_1_Molto_Allegro moz40_1
Mozart_Symphony_40_2_Andante moz40_2
Mozart_Symphony_40_3_Menuetto moz40_3
Mozart_Symphony_40_4_Allegro_assai moz40_4
Tchaikovsky_Nutcracker_1_Miniature_Overture nut1
Tchaikovsky_Nutcracker_2_March nut2
Tchaikovsky_Nutcracker_3_Sugar_Plum_Fairy nut3
Tchaikovsky_Nutcracker_4_Trepak nut4
Tchaikovsky_Nutcracker_5_Arabian_Dance nut5
Tchaikovsky_Nutcracker_6_Chinese_Dance nut6
Tchaikovsky_Nutcracker_7_Reed_Flutes nut7
Tchaikovsky_Nutcracker_8_Waltz_of_the_Flowers nut8
Tchaikovsky_Swan_Lake_1_Scene swan1
Tchaikovsky_Swan_Lake_2_Waltz swan2
Tchaikovsky_Swan_Lake_3_Little_Swans swan3
Tchaikovsky_Swan_Lake_4_Scene_Odette_and_the_Prince swan4
Tchaikovsky_Swan_Lake_5_Hungarian_Dance swan5
Tchaikovsky_Swan_Lake_6_Final_Scene swan6
Smetana_The_Moldau moldau
Holst_The_Planets_4_Jupiter jupiter
Strauss_II_Blue_Danube donau"""

# 曲ごとの音量（コントロール 7。1曲の中では全パート同じ）。聴いた大きさを約 -18 LUFS にそろえる値。組の曲は1つの値
# Per-piece volume (CC 7, the same for every part), chosen so pieces play at about -18 LUFS. Movements of one work share a value.
VOLUME = dict(
    tellfull=46, radetzkyfull=53, bach=78, peer1=65, peer2=65, peer3=65, peer4=65, air=108, canon=100,
    ekn1=95, ekn2=95, ekn3=95, ekn4=95, nocturne=127, maiden=127, jtv=127, camp=111, fig=51,
    hallelujah=60, dies=53, sea11=86, sea12=86, sea13=86, sea21=86, sea22=86, sea23=86, sea31=86,
    sea32=86, sea33=86, sea41=86, sea42=86, sea43=86, fate1=53, fate2=53, fate3=53, fate4=53,
    walkure=51, elgar=42, carmen_toreador=48, carmen_intermezzo=99, carmen_alcala=115, carmen_fate=65, carmen_aragonaise=62, carmen_habanera=74, carmen_seguidilla=89, carmen_boheme=64, carmen_couplets=59, verdi_dies=38, stars=50, tchaikovsky=65, newworld1=54, newworld2=54, newworld3=54, newworld4=54, hungarian5full=50, entertainer=127, promenade=50, ninth1=55, ninth2=55, ninth3=55, ninth4=55, orpheus=53, elise=127, moon1=127, moon2=127, moon3=127, pat1=127, pat2=127, pat3=127, turca=109, clair=127, et3=103, rev=98, koi=127, fan=122, ero=97, rai=127, kir=127, ama=127, ai=113, gym=127, tra=127, cello1_1=120, cello1_2=120, cello1_3=120, cello1_4=120, cello1_5=120, cello1_6=120, vnp3_1=116, vnp3_2=116, vnp3_3=116, vnp3_4=116, vnp3_5=116, vnp3_6=116, moz40_1=58, moz40_2=58, moz40_3=58, moz40_4=58, nut1=54, nut2=54, nut3=54, nut4=54, nut5=54, nut6=54, nut7=54, nut8=54, swan1=41, swan2=40, swan3=80, swan4=105, swan5=46, swan6=49, moldau=48, jupiter=48, donau=55)

if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(root, 'midi')
    os.makedirs(out, exist_ok=True)
    for line in PIECES.split('\n'):
        name, f = line.split(); s = globals()[f]().check(); s.vol = VOLUME[f]
        with open(os.path.join(out, name + '.mid'), 'wb') as o: o.write(s.data())
        print('%-58s %6d notes %3d parts %7.1f s' % (name, len(s.notes), len(s.ch), max(s.seconds(t + d) for t, d, *_ in s.notes)))
