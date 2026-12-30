# 曲ごとの「直した所」(日本語, 英語)。main ブランチの docs/HOW_IT_WAS_MADE.md と、tools/reader の直しの記録に合わせて書く。新しい曲を足したら、ここにも足す
N={
'Bach_Air_on_the_G_String':('1885年の楽譜を見て書き起こし、別の打ち直し版と見比べました。違う所は2か所あり、どちらも1885年の楽譜のままにしました。速さと強弱は楽譜に書かれていないので、こちらで決めました。',
 'Transcribed from the 1885 edition and compared with a modern typeset. They differed in two places; both follow the 1885 edition. Tempo and dynamics are not in the score, so we chose them.'),
'Bach_Jesu_Joy_of_Mans_Desiring':('打ち直し版を、全曲、1884年の楽譜と見比べました。バイオリンの1か所とテノールの1か所を1884年の楽譜に合わせ、合唱に重なるトランペットを足しました。速さと強弱はこちらで決めました。',
 'The typeset was compared in full with the 1884 edition. One place in the violins and one in the tenors now follow 1884, and the trumpet that doubles the choir was added. Tempo and dynamics are our choice.'),
'Badarzewska_Maidens_Prayer':('昔の楽譜を見て書き起こし、アメリカ版と見比べました。楽譜から変えた音はありません。速さと細かい強弱はこちらで決めました。',
 'Transcribed from an old printed edition and compared with an American one. No notes were changed. Tempo and fine dynamics are our choice.'),
'Bizet_Carmen_Prelude_Fate_Motif':('1885年の楽譜を見て、全パートを書き起こしました。この楽譜の複写は端が切れて1小節なくなっていたので、1877年のオペラの楽譜から補いました。両方の楽譜を全小節で見比べ、手書きで♭が足されていたバイオリンの音は、印刷どおりに戻しました。',
 'Every part was transcribed from the 1885 score. One bar was cut off at the page edge in that copy, so it was restored from the 1877 opera score. All bars were compared between the two, and a violin note with a flat added by hand was kept as printed.'),
'Bizet_Carmen_Dragoons_of_Alcala':('1885年の楽譜を見て、全パートを書き起こしました。くり返しや受け渡しの57か所を突き合わせました。フルートの1つの音に、印刷で抜けていたと思われる♯を補いました。1877年のオペラの楽譜とも見比べ、抜けた小節がないことを確かめました。',
 'Every part was transcribed from the 1885 score, and 57 repeated or echoed passages were checked against each other. One sharp that appears to be missing in print was added in the flute. Checked against the 1877 opera score to confirm no bars are missing.'),
'Bizet_Carmen_Intermezzo':('1885年の楽譜を見て、全パートを書き起こしました。同じ旋律を弾く楽器どうしを突き合わせて確かめました。楽譜から変えた音はありません。1877年のオペラの楽譜とも見比べ、抜けた小節がないことを確かめました。',
 'Every part was transcribed from the 1885 score, and instruments sharing a melody were checked against each other. No notes were changed. Checked against the 1877 opera score to confirm no bars are missing.'),
'Bizet_Carmen_Prelude_Toreador':('打ち直し版には、変えられた和音や抜けた音がありました。全曲を1885年の楽譜と見比べ、ホルン4本を書き直し、コルネットの抜けていた駆け上がりと和音、第2バイオリンのハモリ、ほかの楽器の数音を直しました。',
 'The typeset had altered chords and missing notes. Compared in full with the 1885 score: the four horns were rewritten, and a missing cornet run, cornet chords, the second violins’ harmony and a few notes in other parts were corrected.'),
'Chopin_Nocturne_Op9_No2':('打ち直し版と1833年のドイツ初版の2つから作りました。2つが違う所は初版に合わせました。速さは初版の指定より遅くしています。',
 'Made from a modern typeset and the 1833 first German edition. Where they differ, the first edition is followed. The tempo is slower than the one printed there.'),
'Elgar_Pomp_and_Circumstance_No1':('1902年の楽譜を見て、全パートを書き起こしました。印刷の間違いと思われる所は、同じ旋律を弾くほかの楽器やくり返しに合わせて直しました（フルート、オーボエ、ホルン、バイオリン、チェロ、オルガンなどの約10か所）。別の版とは見比べていません。',
 'Every part was transcribed from the 1902 score. About ten likely misprints (flute, oboe, horn, violin, cello, organ and others) were corrected to match other instruments or repeats. Not compared with another edition.'),
'Grieg_Peer_Gynt_Suite1_1_Morning_Mood':('打ち直し版の最後のページだけを、昔の楽譜と見比べました。変えた音はありません。',
 'Only the last page of the typeset was compared with an old edition. No notes were changed.'),
'Grieg_Peer_Gynt_Suite1_2_Death_of_Ase':('打ち直し版のとおりです。この曲は、まだ昔の楽譜と見比べていません。',
 'As in the typeset. This movement has not yet been compared with an old edition.'),
'Grieg_Peer_Gynt_Suite1_3_Anitras_Dance':('打ち直し版の最初のページだけを、昔の楽譜と見比べました。変えた音はありません。',
 'Only the first page of the typeset was compared with an old edition. No notes were changed.'),
'Grieg_Peer_Gynt_Suite1_4_Hall_of_the_Mountain_King':('打ち直し版の2ページを、昔の楽譜と見比べました。抜けていた「もっと速く」の指示を足しました。だんだん速くなる度合いはこちらで決めました。',
 'Two pages of the typeset were compared with an old edition, and a missing “faster” marking was added. How much it speeds up is our choice.'),
'Handel_Hallelujah_Chorus':('2つの打ち直し版を音ごとに比べ、違う所を昔の全集で確かめました。第1バイオリンと第2バイオリンを1か所ずつ直しました。速さと強弱はこちらで決めました。',
 'Two typesets were compared note by note and differences checked in the old complete edition. One place each in the first and second violins was corrected. Tempo and dynamics are our choice.'),
'Liszt_La_Campanella':('昔の楽譜を見て全曲を書き起こし、同じ楽譜と機械でも照らし合わせました。楽譜から変えた音はありません。別の版とは見比べていません。',
 'Transcribed in full from an old printed edition and checked against it by software. No notes were changed. Not compared with another edition.'),
'Mozart_Marriage_of_Figaro_Overture':('打ち直し版を昔の全集と照らし合わせました。変えた音はありません。速さはこちらで決めました。',
 'The typeset was checked against the old complete edition. No notes were changed. The tempo is our choice.'),
'Mozart_Requiem_Dies_irae':('打ち直し版を昔の全集と照らし合わせ、低音の1音を直しました。昔の全集にある、合唱に重なるトロンボーン3本も足しました。',
 'The typeset was checked against the old complete edition. One bass note was corrected, and the three trombones that double the choir there were added.'),
'Pachelbel_Canon':('打ち直し版を見て書き起こし、1929年の楽譜とは第1バイオリンを全部見比べました。直した音はありません。聴いた人の希望で楽譜の指定よりゆっくりにし、最後の和音を長めにしました。1929年の版で足されたチェンバロの和音とトリルは入れていません。',
 'Transcribed from a typeset; the first violin was compared in full with a 1929 edition. No notes were corrected. At a listener’s request it is slower than marked, with a longer final chord. The harpsichord chords and trills added by the 1929 editor are left out.'),
'Rossini_William_Tell_Overture':('打ち直し版の一部のページを、1899年の楽譜と見比べました。抜けていたトライアングルの連打を足しました。全ページは見比べていません。',
 'Some pages of the typeset were compared with the 1899 edition, and missing triangle rolls were added. Not every page was compared.'),
'Satie_Je_te_veux':('昔の楽譜を見て書き起こし、同じ楽譜と機械でも照らし合わせました。楽譜から変えた音はありません。別の版とは見比べていません。',
 'Transcribed from an old printed edition and checked against it by software. No notes were changed. Not compared with another edition.'),
'Strauss_I_Radetzky_March':('打ち直し版の一部のページを、日本で出版された楽譜と見比べました。変えた音はありません。全ページは見比べていません。シュトラウス本人の版ではなく、ヴェニンガーが編曲したオーケストラ版です。',
 'Some pages of the typeset were compared with a Japanese edition. No notes were changed, and not every page was compared. This is Weninger’s orchestral arrangement, not Strauss’s own version.'),
'Wagner_Ride_of_the_Valkyries':('1877年ごろの楽譜を見て、全パートを書き起こしました。印刷の間違いと思われる所は、いっしょに鳴る楽器や和音に合わせて直しました（木管、バイオリン、チェロの十数か所）。別の版とは見比べていません。',
 'Every part was transcribed from the score of about 1877. A dozen or so likely misprints in the woodwinds, violins and cellos were corrected to fit the harmony and doubling instruments. Not compared with another edition.'),
}
e=('打ち直し版を、昔の楽譜2つと見比べました。','The typeset was compared with two printed editions. ')
for i,(a,b) in enumerate([('この楽章で直した音はありません。','No notes were corrected in this movement.'),('入力の間違いを直しました（ビオラの1小節と、第2バイオリンの1音）。','Typing errors were corrected: one bar of viola and one second-violin note.'),('抜けていた第2バイオリンの1音を足しました。','One missing second-violin note was added.'),('入力の間違いを直しました（第1バイオリンの1音と、第2バイオリンの3か所）。','Typing errors were corrected: one first-violin note and three places in the second violins.')],1): N[f'Mozart_Eine_kleine_Nachtmusik_{i}']=(e[0]+a,e[1]+b)
f=('打ち直し版に入力の間違いが多かったので、全パートを昔の全集と照らし合わせて直しました。','The typeset had many typing errors, so every part was checked against the old complete edition and corrected. ')
for i,(a,b) in enumerate([('終わり近くで、弦などが1小節ずれていた所も直しました。','Near the end, strings and other parts that were one bar out were realigned.'),('ファゴット、ビオラ、チェロなどを直しました。','Corrections are in the bassoons, violas, cellos and others.'),('バイオリン、チェロ、オーボエなどの数か所を直しました。','A few places in the violins, cellos, oboe and other parts were corrected.'),('フルート、ホルン、トランペット、バイオリンなどを直しました。','Corrections are in the flutes, horns, trumpets, violins and others.')],1): N[f'Beethoven_Symphony5_{i}']=(f[0]+a+'小さな間違いが残っているかもしれません。',f[1]+b+' Small errors may remain.')
s=('2つの打ち直し版を音ごとに比べ、違う所を印刷された楽譜で確かめました。','Two typesets were compared note by note and differences checked in a printed edition. ')
for k,(a,b) in {'1_Spring_1':('第1バイオリンの1か所を直しました。','One place in the first violins was corrected.'),'1_Spring_2':('独奏の1か所を直しました。','One place in the solo was corrected.'),'1_Spring_3':('独奏と伴奏の数か所を直しました。','Several places in the solo and accompaniment were corrected.'),
'2_Summer_1':('チェロの1か所を直しました。','One place in the cellos was corrected.'),'2_Summer_2':('ビオラの2小節を直しました。','Two bars of viola were corrected.'),'2_Summer_3':('チェロ、第1バイオリン、独奏の数か所を直しました。','A few places in the cellos, first violins and solo were corrected.'),
'3_Autumn_1':('独奏、バイオリン、チェロの数か所を直しました。','A few places in the solo, violins and cellos were corrected.'),'3_Autumn_2':('この楽章で直した音はありません。','No notes were corrected in this movement.'),'3_Autumn_3':('独奏、第1バイオリン、ビオラの数か所を直しました。独奏の和音は「前と同じように」という指示どおり、音を分けて弾きます。','Places in the solo, first violins and violas were corrected. Solo chords marked “segue” are played broken, like the bars before them.'),
'4_Winter_1':('この楽章で直した音はありません。','No notes were corrected in this movement.'),'4_Winter_2':('バイオリンの数か所を直しました。','A few places in the violins were corrected.'),'4_Winter_3':('独奏、第1バイオリン、ビオラの数か所を直しました。','A few places in the solo, first violins and violas were corrected.')}.items(): N['Vivaldi_Four_Seasons_'+k]=(s[0]+a+'速さはこちらで決めました。',s[1]+b+' The tempo is our choice.')
NOCMP={'Grieg_Peer_Gynt_Suite1_2_Death_of_Ase'} # 組では見比べたが、この楽章は見比べていない
BOTH={'Chopin_Nocturne_Op9_No2'} # もとの楽譜2つどうしを見比べた
