from django.test import TestCase
from django.urls import reverse


class IndexViewTests(TestCase):
    def test_index_is_shown(self):
        response = self.client.get(reverse('core:index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'fun IT club')

    def test_index_links_to_slides(self):
        response = self.client.get(reverse('core:index'))
        self.assertContains(response, reverse('core:slides'))


class SlidesViewTests(TestCase):
    def setUp(self):
        self.response = self.client.get(reverse('core:slides'))

    def test_slides_page_is_shown(self):
        self.assertEqual(self.response.status_code, 200)
        self.assertTemplateUsed(self.response, 'core/slides.html')

    def test_title_and_lead_are_shown(self):
        self.assertContains(self.response, '機能性タンパク質設計サジェストAI研究')
        self.assertContains(
            self.response,
            '目的の機能を持ったタンパク質のアミノ酸配列を推論する。',
        )

    def test_every_slide_has_a_section(self):
        """スライド 1 枚＝1 セクション。表紙のほかに 9 枚ぶんの section がある。"""
        self.assertEqual(self.response.content.decode().count('<section class="slide"'), 9)
        for anchor in range(2, 11):
            self.assertContains(self.response, 'id="s{}"'.format(anchor))

    def test_each_slide_heading_is_shown(self):
        headings = [
            '機能要求から、どこにも無い配列を生成する',
            '目的関数は生成の後工程ではなく、生成を操舵する舵である。',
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

    def test_speaker_notes_are_shown_as_supplements(self):
        """発表者ノートがあるスライドは、補足として本文の下に出す。"""
        self.assertContains(self.response, '補足', count=5)
        self.assertContains(self.response, '生成器は既存を使います。')
        self.assertContains(
            self.response,
            '公開情報に失敗データがほぼ無いことは欠損ではなく、評価が浅い理由の一端です。',
        )

    def test_is_mobile_friendly(self):
        self.assertContains(self.response, 'name="viewport"')

    def test_uses_the_wg_colours(self):
        self.assertContains(self.response, '#001E3C')
        self.assertContains(self.response, '#5BB8FF')

    def test_links_back_to_the_index(self):
        self.assertContains(self.response, 'href="{}"'.format(reverse('core:index')))
