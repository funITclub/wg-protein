# 活動ページに出す WG の情報。WG が自分で書き換える（変えたら PR を出す）。
#
# 個人の名前・連絡先は書かない（メンバーは Classroom と Chat で分かる）。

# WG 一覧のカードと同じ識別子と名前
CODE = 'WG-01'
NAME = '機能性タンパク質設計サジェストAI研究'

# 何をしている WG かを 1 文で。ページの見出しの下に出る
LEAD = '目的の機能を持ったタンパク質のアミノ酸配列を推論する仕組みを調べ、作っている。'

# WG の紹介。空行で段落を分ける
INTRO = '''
機能要求から、どこにも無い配列を生成することを目指す。配列を生成するモデル自体は既存の
もの（RFdiffusion, ProteinMPNN 等）を使い、何を良しとするかの定義＝目的関数を立てる
ところを自分たちで作る、という構想で進めている。

いまは検討中の資料をもとに、進め方を詰めている段階。
'''

# 構想資料（templates/protein_activity/slides.html）。まだ無いうちは None のままにする。
# 入れると、トップに案内が出て /slides/ が開く
SLIDES_TITLE = '機能性タンパク質設計サジェストAI研究'
SLIDES_SUMMARY = '検討中の資料（スライド 10 枚）。鍵は生成器ではなく、何を良しとするかの定義にある。'

# トップの「関連リンク」。（名前, URL）を並べる。WG が作っている Web アプリなど
LINKS = [
    # ('Webアプリ', 'https://funitclub.org/protein/'),
]

# チケットを読む GitHub のリポジトリ（funITclub/ の下）。チケットは会員がここに直接書く。
# 題名と本文は活動ページで一般公開される（issue テンプレートにも書いてある）
GITHUB_REPO = 'wg-protein'

# ステータス・優先度・期日などを持つ org の Project の番号（https://github.com/orgs/funITclub/projects/<番号>）。
# org のテンプレートから複製して入れる（wg-activity スキルの手順）。None のあいだは Issue の
# Open/Closed とラベルだけで動き、優先度・期日・プロジェクトは出ない
GITHUB_PROJECT = None

# 「参加するには」のリンク先。WG 一覧の「WG に参加」から入ってもらう
JOIN_URL = 'https://funitclub.org/wg/'


def as_dict():
    """テンプレートに渡す形。"""
    return {
        'code': CODE,
        'name': NAME,
        'lead': LEAD,
        'intro': INTRO.strip(),
        'slides_title': SLIDES_TITLE,
        'slides_summary': SLIDES_SUMMARY,
        'links': LINKS,
        'join_url': JOIN_URL,
    }
