# 漢字画数データ

姓名判断、漢字検索、学習用ツールなどで利用できる、漢字と画数の対応データです。
複数の公開情報を参照しながら、独自に収集・整理・精査した20,719件を収録しています。

## データ形式

文字コードはいずれもUTF-8です。

- `kanji-kakusu.csv`: ヘッダーは `kanji,kakusu`
- `kanji-kakusu.json`: 漢字をキー、画数を整数値とするオブジェクト（例: `{"漢":13,"字":6}`）

画数は1画から64画までです。旧字体、異体字、CJK統合漢字拡張領域の文字を一部含みます。

## 利用例

### JavaScript

```javascript
const response = await fetch('./kanji-kakusu.json');
const kakusu = await response.json();

console.log(kakusu['漢']); // 13
console.log(kakusu['字']); // 6
```

### Python

```python
import json

with open('kanji-kakusu.json', encoding='utf-8') as file:
    kakusu = json.load(file)

print(kakusu['漢'])  # 13
print(kakusu['字'])  # 6
```

## 利用条件

このデータセットは [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) で公開します。

- 個人利用・商用利用が可能です。
- 加工・改変が可能です。
- 再配布が可能です。
- クレジット表記は不要です。

詳しくは `LICENSE` を参照してください。

## 注意事項・免責

漢字の画数は、新字体・旧字体・異体字、康熙字典体、姓名判断の流派や数え方などにより異なる場合があります。
本データセットの正確性、完全性、特定目的への適合性は保証しません。利用によって生じた損害について、提供者は責任を負いません。

元データは複数の公開情報を参照し、独自に収集・整理・精査したものです。

## 検証

```console
python scripts/validate_data.py
```

検証スクリプトでは、CSV/JSONの件数、重複、欠損、画数範囲、UTF-8、および両形式の一致を確認します。
