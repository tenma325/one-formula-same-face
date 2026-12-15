"""一つの公式で、どこへ行っても同じ顔が帰ってくる仕組みを書いた。

着想は量産の逆転である。普通、同じ指示を繰り返すほど顔は少しずつ
崩れていく。そこで顔・画風・光の三つを「変えてはいけない定数」として
最初に固定し、動かしてよいのは場面とポーズだけに絞った。量産される
のは崩れた別人ではなく、寸分違わぬ同一人物のほうだ、という狙いだ。
顔は「美しい」といった曖昧な言葉では留まらないので、目の間隔や眉の
形、分け目の位置まで、後から目視で照合できる具体的な特徴で縛った。
画風と光も数値と方向で固定し、誰が使っても条件がぶれないようにした。
オチの工夫は末尾の検査表にある。似ていない、光が違う、肌が作り物
めいた、そのどれか一つでも当てはまれば採用せずにやり直す。公式は
作って終わりではなく、不合格を弾く運用まで含めて一つの公式なのだ。
このプログラムは、その公式をそのままファイルへ書き出すだけである。
"""

from pathlib import Path

ENTRY = (
    "FORMULA 'MINA LOCK' - FACE: Mina Vale, 28, oval face, wide-set "
    "amber eyes, straight dark brows, small straight nose, full lower "
    "lip, warm olive skin, freckles on the nose bridge, chin-length "
    "black bob, left part, blunt ends. STYLE: soft painterly realism, "
    "muted teal-and-amber palette, fine grain, never plastic skin. "
    "LIGHT: warm key 45 degrees camera-left, 3200K, cool teal rim "
    "from the right, soft shadows, 3:1 ratio - never change. "
    "TEMPLATE: '[FACE] in [SCENE: night market], [POSE: three-quarter, "
    "chin level], [WARDROBE: rust coat], [CAMERA: 85mm, eye level], "
    "painterly, teal-amber, grain, warm key left, teal rim right.' "
    "SCENES, same face/style/light: 1) night market, holding a "
    "lantern; 2) rainy train window, same bob and coat; 3) dawn "
    "rooftop with a telescope. CHECKLIST (any fail = reject, rerun): "
    "eye shape and spacing same? brows, nose, lips unchanged? "
    "hairline and left part same? key still warm from left, rim teal "
    "from right? palette only teal-amber? skin textured, not plastic?"
)


def formula_lock_holds(text: str) -> bool:
    """All three locks and the checklist must survive in the text.

    A formula that drops the face features, the light direction or
    the checklist is just a loose prompt again, so this helper
    refuses any text that is missing a lock, a scene or a check,
    and it keeps the whole formula inside the 1,000 character cap.
    """
    return (
        1 <= len(text) <= 1000
        and "FACE:" in text
        and "STYLE:" in text
        and "LIGHT:" in text
        and "TEMPLATE:" in text
        and "CHECKLIST" in text
        and text.count(")") >= 3
        and text.strip() == text
    )


def formula_signature(text: str) -> str:
    """Build a short fingerprint from the formula's length and words.

    The signature packs the character count and the word count into
    one compact token, so two copies of the formula can be compared
    at a glance: if either number drifts, the signature changes and
    the copy is no longer the same formula, even if it looks close.
    """
    words = [w for w in text.replace("\n", " ").split(" ") if w]
    return f"OFSF-{len(text)}c-{len(words)}w-{len(set(words))}u"


def scene_slots_are_named(text: str) -> bool:
    """The template must expose its reusable slots by name.

    Scene, pose, wardrobe and camera are the four things a reader is
    allowed to change; if any slot name goes missing, the formula
    stops being reusable and becomes a single fixed prompt instead.
    """
    return all(slot in text for slot in ("[SCENE:", "[POSE:", "[WARDROBE:", "[CAMERA:"))


# Entry point: verify both locks first, then write the formula out.
def main() -> None:
    assert formula_lock_holds(ENTRY), "the formula must keep all three locks"
    assert scene_slots_are_named(ENTRY), "the template slots must stay named"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
