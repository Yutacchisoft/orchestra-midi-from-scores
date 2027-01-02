# index.html を作り直す: python3 build.py （新しい楽器を使う曲を足したら、先に make_sounds.py。CREDITS.md は main ブランチの手元 ../orchestra-midi-from-scores から読む）
import os,re,html,sys
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here)
from instruments import instruments,duration
from notes import N as NOTE,NOCMP,BOTH
cred=open(os.path.join(here,'../orchestra-midi-from-scores/CREDITS.md')).read()
J={'Bach_Air_on_the_G_String':('G線上のアリア','Air on the G String'),'Bach_Jesu_Joy_of_Mans_Desiring':('主よ、人の望みの喜びよ',"Jesu, Joy of Man's Desiring"),
'Badarzewska_Maidens_Prayer':('乙女の祈り',"The Maiden's Prayer"),'Chopin_Nocturne_Op9_No2':('ノクターン 第2番','Nocturne Op. 9 No. 2'),
'Strauss_II_Blue_Danube':('美しく青きドナウ','On the Beautiful Blue Danube'),
'Holst_The_Planets_4_Jupiter':('木星（組曲『惑星』）','Jupiter, from The Planets'),
'Smetana_The_Moldau':('モルダウ（わが祖国 第2曲）','The Moldau (Vltava), from Má vlast'),
'Tchaikovsky_Swan_Lake_6_Final_Scene':('白鳥の湖 6 情景（終曲）','Swan Lake Suite, 6. Final Scene'),
'Tchaikovsky_Swan_Lake_5_Hungarian_Dance':('白鳥の湖 5 ハンガリーの踊り（チャールダーシュ）','Swan Lake Suite, 5. Hungarian Dance (Czardas)'),
'Tchaikovsky_Swan_Lake_4_Scene_Odette_and_the_Prince':('白鳥の湖 4 情景（オデットと王子の踊り）','Swan Lake Suite, 4. Scene (Odette and the Prince)'),
'Tchaikovsky_Swan_Lake_3_Little_Swans':('白鳥の湖 3 四羽の白鳥の踊り','Swan Lake Suite, 3. Dance of the Little Swans'),
'Tchaikovsky_Swan_Lake_2_Waltz':('白鳥の湖 2 ワルツ','Swan Lake Suite, 2. Waltz'),
'Tchaikovsky_Swan_Lake_1_Scene':('白鳥の湖 1 情景','Swan Lake Suite, 1. Scene'),
'Tchaikovsky_Nutcracker_8_Waltz_of_the_Flowers':('くるみ割り人形 8 花のワルツ','The Nutcracker Suite, 8. Waltz of the Flowers'),
'Tchaikovsky_Nutcracker_7_Reed_Flutes':('くるみ割り人形 7 葦笛の踊り','The Nutcracker Suite, 7. Dance of the Reed Flutes'),
'Tchaikovsky_Nutcracker_6_Chinese_Dance':('くるみ割り人形 6 中国の踊り','The Nutcracker Suite, 6. Chinese Dance'),
'Tchaikovsky_Nutcracker_5_Arabian_Dance':('くるみ割り人形 5 アラビアの踊り','The Nutcracker Suite, 5. Arabian Dance'),
'Tchaikovsky_Nutcracker_4_Trepak':('くるみ割り人形 4 トレパーク（ロシアの踊り）','The Nutcracker Suite, 4. Trepak (Russian Dance)'),
'Tchaikovsky_Nutcracker_3_Sugar_Plum_Fairy':('くるみ割り人形 3 金平糖の精の踊り','The Nutcracker Suite, 3. Dance of the Sugar Plum Fairy'),
'Tchaikovsky_Nutcracker_2_March':('くるみ割り人形 2 行進曲','The Nutcracker Suite, 2. March'),
'Tchaikovsky_Nutcracker_1_Miniature_Overture':('くるみ割り人形 1 小さな序曲','The Nutcracker Suite, 1. Miniature Overture'),
'Mozart_Symphony_40_4_Allegro_assai':('交響曲第40番 第4楽章','Symphony No. 40, 4. Allegro assai'),
'Mozart_Symphony_40_3_Menuetto':('交響曲第40番 第3楽章','Symphony No. 40, 3. Menuetto'),
'Mozart_Symphony_40_2_Andante':('交響曲第40番 第2楽章','Symphony No. 40, 2. Andante'),
'Mozart_Symphony_40_1_Molto_Allegro':('交響曲第40番 第1楽章','Symphony No. 40, 1. Molto Allegro'),
'Bach_Violin_Partita_3_6_Gigue':('無伴奏バイオリンのパルティータ第3番 ジーグ','Violin Partita No. 3, Gigue'),
'Bach_Violin_Partita_3_5_Bourree':('無伴奏バイオリンのパルティータ第3番 ブーレ','Violin Partita No. 3, Bourrée'),
'Bach_Violin_Partita_3_4_Menuets':('無伴奏バイオリンのパルティータ第3番 メヌエット','Violin Partita No. 3, Menuets I & II'),
'Bach_Violin_Partita_3_3_Gavotte':('無伴奏バイオリンのパルティータ第3番 ガヴォット・アン・ロンドー','Violin Partita No. 3, Gavotte en Rondeau'),
'Bach_Violin_Partita_3_2_Loure':('無伴奏バイオリンのパルティータ第3番 ルール','Violin Partita No. 3, Loure'),
'Bach_Violin_Partita_3_1_Prelude':('無伴奏バイオリンのパルティータ第3番 プレリュード','Violin Partita No. 3, Preludio'),
'Bach_Cello_Suite_1_6_Gigue':('無伴奏チェロ組曲第1番 ジーグ','Cello Suite No. 1, Gigue'),
'Bach_Cello_Suite_1_5_Menuets':('無伴奏チェロ組曲第1番 メヌエット','Cello Suite No. 1, Menuets'),
'Bach_Cello_Suite_1_4_Sarabande':('無伴奏チェロ組曲第1番 サラバンド','Cello Suite No. 1, Sarabande'),
'Bach_Cello_Suite_1_3_Courante':('無伴奏チェロ組曲第1番 クーラント','Cello Suite No. 1, Courante'),
'Bach_Cello_Suite_1_2_Allemande':('無伴奏チェロ組曲第1番 アルマンド','Cello Suite No. 1, Allemande'),
'Bach_Cello_Suite_1_1_Prelude':('無伴奏チェロ組曲第1番 プレリュード','Cello Suite No. 1, Prélude'),
'Schumann_Traumerei':('トロイメライ','Träumerei'),
'Satie_Gymnopedie_No1':('ジムノペディ 第1番','Gymnopédie No. 1'),
'Liszt_Liebestraum_No3':('愛の夢 第3番','Liebestraum No. 3'),
'Debussy_La_fille_aux_cheveux_de_lin':('亜麻色の髪の乙女','La fille aux cheveux de lin (The Girl with the Flaxen Hair)'),
'Mozart_Variations_K265':('きらきら星変奏曲','Variations on "Ah vous dirai-je, Maman" (Twinkle, Twinkle)'),
'Chopin_Prelude_Op28_No15':('雨だれ','Prelude Op. 28 No. 15 "Raindrop"'),
'Chopin_Polonaise_Op53':('英雄ポロネーズ','Polonaise Op. 53 "Heroic"'),
'Chopin_Fantaisie_Impromptu_Op66':('幻想即興曲','Fantaisie-Impromptu Op. 66'),
'Chopin_Waltz_Op64_No1':('子犬のワルツ','Waltz Op. 64 No. 1 "Minute Waltz"'),
'Chopin_Etude_Op10_No12':('革命','Étude Op. 10 No. 12 "Revolutionary"'),
'Chopin_Etude_Op10_No3':('別れの曲','Étude Op. 10 No. 3 "Tristesse"'),
'Debussy_Clair_de_lune':('月の光','Clair de lune'),
'Mozart_Turkish_March':('トルコ行進曲','Rondo alla turca (Turkish March)'),
'Beethoven_Pathetique_3':('悲愴 第3楽章','Pathétique Sonata, 3rd movement'),
'Beethoven_Pathetique_2':('悲愴 第2楽章','Pathétique Sonata, 2nd movement'),
'Beethoven_Pathetique_1':('悲愴 第1楽章','Pathétique Sonata, 1st movement'),
'Beethoven_Moonlight_3':('月光 第3楽章','Moonlight Sonata, 3rd movement'),
'Beethoven_Moonlight_2':('月光 第2楽章','Moonlight Sonata, 2nd movement'),
'Beethoven_Moonlight_1':('月光 第1楽章','Moonlight Sonata, 1st movement'),
'Beethoven_Fur_Elise':('エリーゼのために','Für Elise'),
'Offenbach_Orpheus_Overture':('天国と地獄 序曲（運動会のカンカン）','Orpheus in the Underworld: Overture (Can-can)'),
'Beethoven_Symphony9_4':('交響曲第9番「合唱つき」 第4楽章（歓喜の歌）','Symphony No. 9 "Choral", 4th movement (Ode to Joy)'),
'Beethoven_Symphony9_3':('交響曲第9番「合唱つき」 第3楽章','Symphony No. 9 "Choral", 3rd movement'),
'Beethoven_Symphony9_2':('交響曲第9番「合唱つき」 第2楽章','Symphony No. 9 "Choral", 2nd movement'),
'Beethoven_Symphony9_1':('交響曲第9番「合唱つき」 第1楽章','Symphony No. 9 "Choral", 1st movement'),
'Mussorgsky_Ravel_Pictures_Promenade':('展覧会の絵 プロムナード（ラヴェル編）','Pictures at an Exhibition: Promenade (orch. Ravel)'),
'Joplin_The_Entertainer':('ジ・エンターテイナー','The Entertainer'),
'Brahms_Hungarian_Dance_No5':('ハンガリー舞曲第5番','Hungarian Dance No. 5'),
'Dvorak_Symphony_No9_4th_Movement':('交響曲第9番「新世界より」第4楽章','Symphony No. 9 "From the New World": 4th movement'),
'Dvorak_Symphony_No9_3rd_Movement':('交響曲第9番「新世界より」第3楽章','Symphony No. 9 "From the New World": 3rd movement'),
'Dvorak_Symphony_No9_2nd_Movement':('交響曲第9番「新世界より」第2楽章','Symphony No. 9 "From the New World": 2nd movement'),
'Dvorak_Symphony_No9_1st_Movement':('交響曲第9番「新世界より」第1楽章','Symphony No. 9 "From the New World": 1st movement'),
'Tchaikovsky_Piano_Concerto_No1_1st_Movement':('ピアノ協奏曲第1番 第1楽章','Piano Concerto No. 1, 1st movement'),
'Sousa_The_Stars_and_Stripes_Forever':('星条旗よ永遠なれ','The Stars and Stripes Forever'),
'Verdi_Requiem_Dies_Irae':('レクイエム 怒りの日','Requiem: Dies irae'),
'Bizet_Carmen_Toreador_Song':('カルメン 闘牛士の歌','Carmen: Toreador Song'),
'Bizet_Carmen_Chanson_Boheme':('カルメン ジプシーの歌','Carmen: Chanson bohème'),
'Bizet_Carmen_Seguidilla':('カルメン セギディーリャ','Carmen: Seguidilla'),
'Bizet_Carmen_Habanera':('カルメン ハバネラ','Carmen: Habanera'),
'Bizet_Carmen_Aragonaise':('カルメン アラゴネーズ','Carmen: Aragonaise'),
'Bizet_Carmen_Prelude_Fate_Motif':('カルメン 前奏曲 運命の主題','Carmen: Prelude (Fate Motif)'),
'Bizet_Carmen_Dragoons_of_Alcala':('カルメン アルカラの竜騎兵','Carmen: The Dragoons of Alcala'),
'Bizet_Carmen_Intermezzo':('カルメン 間奏曲','Carmen: Intermezzo'),
'Bizet_Carmen_Prelude_Toreador':('カルメン 前奏曲「闘牛士」','Carmen: Prelude (Les Toréadors)'),
'Elgar_Pomp_and_Circumstance_No1':('威風堂々 第1番','Pomp and Circumstance March No. 1'),
'Grieg_Peer_Gynt_Suite1_1_Morning_Mood':('ペール・ギュント 朝','Peer Gynt: Morning Mood'),'Grieg_Peer_Gynt_Suite1_2_Death_of_Ase':('ペール・ギュント オーセの死','Peer Gynt: Death of Åse'),'Grieg_Peer_Gynt_Suite1_3_Anitras_Dance':('ペール・ギュント アニトラの踊り',"Peer Gynt: Anitra's Dance"),'Grieg_Peer_Gynt_Suite1_4_Hall_of_the_Mountain_King':('ペール・ギュント 山の魔王の宮殿にて','Peer Gynt: In the Hall of the Mountain King'),
'Handel_Hallelujah_Chorus':('ハレルヤ・コーラス','Hallelujah Chorus'),'Liszt_La_Campanella':('ラ・カンパネラ','La Campanella'),
'Mozart_Marriage_of_Figaro_Overture':('フィガロの結婚 序曲','The Marriage of Figaro: Overture'),'Mozart_Requiem_Dies_irae':('レクイエム 怒りの日','Requiem: Dies irae'),'Pachelbel_Canon':('カノン','Canon in D'),
'Rossini_William_Tell_Overture':('ウィリアム・テル 序曲','William Tell Overture'),'Satie_Je_te_veux':('あなたが欲しい（ジュ・トゥ・ヴー）','Je te veux'),'Strauss_I_Radetzky_March':('ラデツキー行進曲','Radetzky March'),'Wagner_Ride_of_the_Valkyries':('ワルキューレの騎行','Ride of the Valkyries')}
for i,(a,b) in enumerate([('アレグロ','Allegro'),('ロマンツェ','Romanze'),('メヌエット','Menuetto'),('ロンド','Rondo')],1): J[f'Mozart_Eine_kleine_Nachtmusik_{i}']=(f'アイネ・クライネ・ナハトムジーク 第{i}楽章 {a}',f'Eine kleine Nachtmusik: {i}. {b}')
for i in range(1,5): J[f'Beethoven_Symphony5_{i}']=(f'交響曲第5番「運命」第{i}楽章',f'Symphony No. 5: Movement {i}')
for i,(a,b) in enumerate([('春','Spring'),('夏','Summer'),('秋','Autumn'),('冬','Winter')],1):
    for k in (1,2,3): J[f'Vivaldi_Four_Seasons_{i}_{b}_{k}']=(f'四季「{a}」第{k}楽章',f'The Four Seasons, {b}: Movement {k}')
C={'Holst':('ホルスト','Holst'),'Debussy':('ドビュッシー','Debussy'),'Offenbach':('オッフェンバック','Offenbach'),'Joplin':('ジョプリン','Joplin'),'Mussorgsky':('ムソルグスキー','Mussorgsky'),'Dvorak':('ドヴォルザーク','Dvořák'),'Bach':('バッハ','J. S. Bach'),'Badarzewska':('バダジェフスカ','Bądarzewska'),'Beethoven':('ベートーベン','Beethoven'),'Bizet':('ビゼー','Bizet'),'Brahms':('ブラームス','Brahms'),'Chopin':('ショパン','Chopin'),'Elgar':('エルガー','Elgar'),'Grieg':('グリーグ','Grieg'),'Handel':('ヘンデル','Handel'),'Liszt':('リスト','Liszt'),'Mozart':('モーツァルト','Mozart'),'Pachelbel':('パッヘルベル','Pachelbel'),'Rossini':('ロッシーニ','Rossini'),'Satie':('サティ','Satie'),'Schumann':('シューマン','Schumann'),'Smetana':('スメタナ','Smetana'),'Sousa':('スーザ','Sousa'),'Strauss':('シュトラウス1世','J. Strauss I'),'StraussII':('シュトラウス2世','J. Strauss II'),'Tchaikovsky':('チャイコフスキー','Tchaikovsky'),'Verdi':('ヴェルディ','Verdi'),'Vivaldi':('ヴィヴァルディ','Vivaldi'),'Wagner':('ワーグナー','Wagner')}
rows=[[c.strip() for c in l.strip().strip('|').split('|')] for l in cred.split('\n') if l.startswith('| `')]
def md(s): return re.sub(r'\[([^\]]+)\]\((https://[^)]+)\)',r'<a href="\2">\1</a>',html.escape(s,quote=False).replace('**',''))
def credit(n):
    r=[r for r in rows if (r[0].strip('`')==n+'.mid' or r[0].endswith('*.mid`') and n.startswith(r[0].strip('`')[:-5]))]; assert len(r)==1,(n,r); assert len(r[0])>=7 and r[0][6] in ('Claude','Muse'),(n,r[0]); return md(r[0][2]),md(r[0][3]),md(r[0][4]),md(r[0][5]),r[0][6]
def two(t,ja,en): return f'<{t} lang="ja">{html.escape(ja)}</{t}><{t} lang="en">{html.escape(en)}</{t}>'
mids=sorted(f[:-4] for f in os.listdir(os.path.join(here,'midi')) if f.endswith('.mid')); assert set(mids)==set(J)==set(NOTE),(set(mids)^set(J),set(mids)^set(NOTE))
def who(n): return 'StraussII' if n.startswith('Strauss_II_') else n.split('_')[0]
O=[]; last=None
for n in sorted(mids,key=lambda n:(list(C).index(who(n)),n)):
    c=who(n); src,sl,ck,li,maker=credit(n)
    ck=two("span","上の2つの楽譜どうし","The two scores above, with each other") if n in BOTH else two("span","なし","None") if n in NOCMP or ck=="—" else ck
    if c!=last: O.append(('</ol></section>' if last else '')+f'<section><h2>{two("span",*C[c])}</h2><ol>'); last=c
    p=f'{here}/midi/{n}.mid'; d=duration(p); ins=instruments(p)[0]; assert all(os.path.exists(f'{here}/sounds/{x}.bin') for x in ins),(n,'先に make_sounds.py'); mm=f'{int(d)//60}:{int(d)%60:02d}'
    O.append(f'<li data-n="{n}" data-i="{" ".join(ins)}" data-c="{html.escape("|".join(C[c]))}"><button class="play" type="button"><i aria-hidden="true"></i>{two("span",*J[n])}<time>{mm}</time></button><details><summary>{two("span","MIDIの保存・楽譜・直した所・利用条件","MIDI, score, corrections & license")}</summary><p>{two("b","もとの楽譜: ","Source score: ")}{src}（{sl}）</p><p>{two("b","見比べた楽譜: ","Compared with: ")}{ck}</p><p>{two("b","直した所: ","Corrections: ")}{two("span",*NOTE[n])}</p><p>{two("b","作り手: ","Made by: ")}{maker}</p><p>{two("b","この曲の条件: ","License of this file: ")}{li}</p><p><a href="midi/{n}.mid" download>{two("span","MIDIファイルを保存","Download MIDI")}</a></p></details></li>')
O.append('</ol></section>'); t=open(os.path.join(here,'template.html')).read(); assert t.count('<!--SONGS-->')==1
open(os.path.join(here,'index.html'),'w').write(t.replace('<!--SONGS-->','\n'.join(O)).replace('{{N}}',str(len(mids)))); print(len(mids),'曲')
