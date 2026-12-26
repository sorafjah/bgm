# 曲づくりのプログラム（Claude用）

いろどりタウンの曲を作ったプログラムです。次の曲でも同じ楽器を使い回せます。

- `synth.py` 楽器（木琴・オルゴール・ピアノ・ウクレレ・口笛など）、残響、和音の組み立て
- `songs.py` 曲の楽譜と音量のバランス。`python3 songs.py` で試聴用のMP3を3曲書き出す
- `game.py` ゲーム用。楽器ごとに分けた、切れ目なくくり返せるファイルを書き出す。`python3 game.py 出力先`

必要なもの：Python（numpy・scipy）、ffmpeg

ゲーム側の鳴らし方は https://github.com/sorafjah/town の `js/audio.js` を参照。
