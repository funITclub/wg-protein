from django.test import TestCase
from django.urls import reverse


class SlidesViewTests(TestCase):
    """構想資料の中身。元の pptx から写したものが欠けていないか。"""

    def setUp(self):
        self.response = self.client.get(reverse('protein_activity:slides'))
        self.html = self.response.content.decode()

    def test_slides_page_is_under_the_activity_page(self):
        self.assertEqual(reverse('protein_activity:slides'), '/activity/slides/')
        self.assertEqual(self.response.status_code, 200)
        self.assertTemplateUsed(self.response, 'protein_activity/slides.html')

    def test_title_and_lead_are_shown(self):
        self.assertContains(self.response, '機能性タンパク質設計サジェストAI研究')
        self.assertContains(
            self.response,
            '目的の機能を持ったタンパク質のアミノ酸配列を推論する。',
        )

    def test_every_slide_has_a_section(self):
        """スライド 1 枚＝1 セクション。表紙を含めて 10 枚ぶん。"""
        self.assertEqual(self.html.count('<section class="slide'), 10)
        for number in range(1, 11):
            self.assertContains(self.response, 'id="s{}"'.format(number))

    def test_each_slide_heading_is_shown(self):
        headings = [
            '機能要求から、どこにも無い配列を生成する',
            '生成を操舵する舵である。',
            '機能要求と目的関数のあいだに、機序が要る',
            '機能要求から配列まで、1サイクルで何が起きるか',
            '何を開発し、何を既存で済ませるか',
            'バンクは検索の前ではなく、ループの中に入る',
            '生成が目的、推論が評価を書き、バンクが原料を溜める',
            '先に認めておくべき三つ',
            'いま何がどこまで確かめられているか',
        ]
        for heading in headings:
            self.assertContains(self.response, heading)

    def test_each_slide_keeps_its_kicker(self):
        for kicker in ['検討中', '出発点', '構想の核', '言語の推論が担う仕事', 'プロセス',
                       '機能', '生体部品バンク', '全体像', '原理的な制約',
                       '先行研究・ベンチマーク']:
            self.assertContains(self.response, '>{}</p>'.format(kicker))

    def test_speaker_notes_are_shown_as_supplements(self):
        """発表者ノートがあるスライドは、補足として本文の下に出す。"""
        self.assertEqual(self.html.count('note-label'), 6)  # CSS 1 + 本文 5
        self.assertContains(self.response, '生成器は既存を使います。')
        self.assertContains(
            self.response,
            '公開情報に失敗データがほぼ無いことは欠損ではなく、評価が浅い理由の一端です。',
        )

    def test_is_mobile_friendly(self):
        self.assertContains(self.response, 'name="viewport"')

    def test_keeps_the_deck_palette(self):
        """配色は元 pptx のテーマ FunctionToSequence から取る。"""
        for colour in ['#FFFFFF', '#1E2733', '#5A7187', '#2B3A49',
                       '#EEF3F9', '#D9E6F4', '#FCF1DE', '#E9A23B']:
            self.assertContains(self.response, colour)

    def test_has_a_close_button(self):
        """「閉じる」はタブを閉じる。閉じられないときは活動ページへ移る。"""
        self.assertContains(self.response, 'id="close-tab" href="{}"'.format(reverse('protein_activity:home')))

    def test_has_slide_navigation(self):
        """プレゼン風のページ送り。"""
        self.assertContains(self.response, 'id="prev"')
        self.assertContains(self.response, 'id="next"')
        self.assertContains(self.response, 'id="counter"')
        self.assertContains(self.response, 'id="dots"')
