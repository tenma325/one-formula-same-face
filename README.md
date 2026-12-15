# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/tenma325/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/tenma325/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the make.fun bounty [One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631) ($2 prize pool).

**Entry:** 一つの再利用できる公式で、Mina Vale の顔と、絵画調の
ティールと琥珀の画風、そして左から暖かく右から冷たい光を、
三つの場面を通して固定し、名前付きのテンプレート枠と
合格・不合格を判定する品質チェックリストまで含めたものです。

## About this entry

このエントリーの出発点は、生成のたびに顔が別人へ寄っていく
あの小さな違和感を、どうすれば最初から封じられるかでした。
答えは、顔を形容詞ではなく検査できる特徴の束として書くことです。
目の形と間隔、眉、鼻、唇、肌の質感、髪の分け目までを並べれば、
描く側も確かめる側も、同じ物差しで顔を見比べられます。
画風と光についても同じ考え方で、色の組み合わせと光の方向、
色温度と比率を固定し、場面が変わっても条件は動かしません。
変えてよいのは場面・ポーズ・衣装・カメラの四つの枠だけです。
だからこそ、夜の市場でも雨の車窓でも夜明けの屋上でも、
帰ってくるのは別人ではなく、同じ一人の人物になります。
最後のチェックリストは飾りではなく、不合格をやり直しへ回す
ための実務的な関門として、公式の一部に組み込んであります。

## 使い方の要点

テンプレートの角括弧の枠だけを差し替えれば、新しい場面でも
顔・画風・光の固定部分には手を触れずに使い回せます。
生成後はチェックリストの各問いに一つずつ答えていき、
一つでも失敗があれば、その画像は採用せずに再生成します。

## Run

```bash
python3 main.py  # writes the entry to /output/entry.txt
```

MIT licensed.

補足：顔・画風・光の固定部分は公式の核なので、場面を差し替える際も書き換えず、そのまま使うことを想定しています。
