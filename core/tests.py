from django.test import TestCase
from django.urls import reverse

from .models import Issue, Project


class SlidesViewTests(TestCase):
    def setUp(self):
        self.response = self.client.get(reverse('core:slides'))
        self.html = self.response.content.decode()

    def test_slides_page_is_served_at_the_root(self):
        self.assertEqual(reverse('core:slides'), '/')
        self.assertEqual(self.response.status_code, 200)
        self.assertTemplateUsed(self.response, 'core/slides.html')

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

    def test_has_slide_navigation(self):
        """プレゼン風のページ送り。"""
        self.assertContains(self.response, 'id="prev"')
        self.assertContains(self.response, 'id="next"')
        self.assertContains(self.response, 'id="counter"')
        self.assertContains(self.response, 'id="dots"')


class TrackerTestCase(TestCase):
    def setUp(self):
        self.project = Project.objects.create(
            name='設計サジェスト基盤', identifier='suggest')
        self.other = Project.objects.create(
            name='生体部品バンク', identifier='bank')
        self.open_issue = Issue.objects.create(
            project=self.project, subject='目的関数コンパイラの素案',
            tracker=Issue.Tracker.FEATURE, status=Issue.Status.IN_PROGRESS,
            priority=Issue.Priority.HIGH, assignee='hirahira', done_ratio=40,
        )
        self.closed_issue = Issue.objects.create(
            project=self.other, subject='失敗記録スキーマの調査',
            tracker=Issue.Tracker.SUPPORT, status=Issue.Status.CLOSED,
            assignee='yamada',
        )


class IssueListTests(TrackerTestCase):
    def test_list_is_shown(self):
        response = self.client.get(reverse('core:issue_list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/tracker/issue_list.html')

    def test_open_issues_only_by_default(self):
        response = self.client.get(reverse('core:issue_list'))
        self.assertContains(response, '目的関数コンパイラの素案')
        self.assertNotContains(response, '失敗記録スキーマの調査')

    def test_closed_state_shows_closed_issues(self):
        response = self.client.get(reverse('core:issue_list'), {'state': 'closed'})
        self.assertContains(response, '失敗記録スキーマの調査')
        self.assertNotContains(response, '目的関数コンパイラの素案')

    def test_all_state_shows_everything(self):
        response = self.client.get(reverse('core:issue_list'), {'state': 'all'})
        self.assertContains(response, '目的関数コンパイラの素案')
        self.assertContains(response, '失敗記録スキーマの調査')

    def test_filter_by_project(self):
        response = self.client.get(
            reverse('core:issue_list'),
            {'state': 'all', 'project': self.other.pk},
        )
        self.assertContains(response, '失敗記録スキーマの調査')
        self.assertNotContains(response, '目的関数コンパイラの素案')

    def test_filter_by_assignee_is_partial(self):
        response = self.client.get(
            reverse('core:issue_list'), {'state': 'all', 'assignee': 'hira'})
        self.assertContains(response, '目的関数コンパイラの素案')
        self.assertNotContains(response, '失敗記録スキーマの調査')

    def test_sorting_by_subject(self):
        response = self.client.get(
            reverse('core:issue_list'), {'state': 'all', 'sort': 'subject'})
        subjects = [issue.subject for issue in response.context['issues']]
        self.assertEqual(subjects, sorted(subjects))

    def test_unknown_sort_key_falls_back(self):
        response = self.client.get(
            reverse('core:issue_list'), {'sort': 'drop table'})
        self.assertEqual(response.status_code, 200)


class IssueDetailTests(TrackerTestCase):
    def test_detail_is_shown(self):
        response = self.client.get(self.open_issue.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '目的関数コンパイラの素案')
        self.assertContains(response, '進行中')
        self.assertContains(response, 'hirahira')


class IssueEditingTests(TrackerTestCase):
    def test_create_issue(self):
        response = self.client.post(reverse('core:issue_create'), {
            'project': self.project.pk,
            'tracker': Issue.Tracker.BUG,
            'subject': '評価器オーケストレータが落ちる',
            'description': '長い入力でタイムアウトする。',
            'status': Issue.Status.NEW,
            'priority': Issue.Priority.URGENT,
            'assignee': 'yamada',
            'done_ratio': 0,
        })
        self.assertEqual(response.status_code, 302)
        issue = Issue.objects.get(subject='評価器オーケストレータが落ちる')
        self.assertEqual(issue.project, self.project)

    def test_update_issue(self):
        response = self.client.post(
            reverse('core:issue_update', args=[self.open_issue.pk]), {
                'project': self.project.pk,
                'tracker': self.open_issue.tracker,
                'subject': self.open_issue.subject,
                'description': '',
                'status': Issue.Status.RESOLVED,
                'priority': self.open_issue.priority,
                'assignee': 'hirahira',
                'done_ratio': 100,
            })
        self.assertEqual(response.status_code, 302)
        self.open_issue.refresh_from_db()
        self.assertEqual(self.open_issue.status, Issue.Status.RESOLVED)
        self.assertFalse(self.open_issue.is_open)

    def test_due_date_before_start_date_is_rejected(self):
        response = self.client.post(reverse('core:issue_create'), {
            'project': self.project.pk,
            'tracker': Issue.Tracker.FEATURE,
            'subject': '順番のおかしい日付',
            'description': '',
            'status': Issue.Status.NEW,
            'priority': Issue.Priority.NORMAL,
            'assignee': 'yamada',
            'start_date': '2026-10-20',
            'due_date': '2026-10-10',
            'done_ratio': 0,
        })
        self.assertEqual(response.status_code, 200)
        self.assertFormError(
            response.context['form'], 'due_date', '期日は開始日より後にしてください。')

    def test_assignee_is_required(self):
        response = self.client.post(reverse('core:issue_create'), {
            'project': self.project.pk,
            'tracker': Issue.Tracker.FEATURE,
            'subject': '担当者のないチケット',
            'description': '',
            'status': Issue.Status.NEW,
            'priority': Issue.Priority.NORMAL,
            'assignee': '',
            'done_ratio': 0,
        })
        self.assertEqual(response.status_code, 200)
        self.assertFormError(
            response.context['form'], 'assignee', 'このフィールドは必須です。')
        self.assertFalse(Issue.objects.filter(subject='担当者のないチケット').exists())

    def test_assignee_is_free_text(self):
        """選択式ではなく、好きな文字列を入れられる。"""
        response = self.client.post(reverse('core:issue_create'), {
            'project': self.project.pk,
            'tracker': Issue.Tracker.FEATURE,
            'subject': '自由入力の担当者',
            'description': '',
            'status': Issue.Status.NEW,
            'priority': Issue.Priority.NORMAL,
            'assignee': '生成チーム（当番制）',
            'done_ratio': 0,
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            Issue.objects.get(subject='自由入力の担当者').assignee, '生成チーム（当番制）')

    def test_filtering_by_assignee_stays_optional(self):
        """一覧の絞り込みでは担当者は任意。"""
        response = self.client.get(reverse('core:issue_list'), {'state': 'all'})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.context['filter_form'].fields['assignee'].required)

    def test_delete_issue(self):
        response = self.client.post(
            reverse('core:issue_delete', args=[self.closed_issue.pk]))
        self.assertRedirects(response, reverse('core:issue_list'))
        self.assertFalse(Issue.objects.filter(pk=self.closed_issue.pk).exists())


class ProjectViewTests(TrackerTestCase):
    def test_project_list_counts_issues(self):
        response = self.client.get(reverse('core:project_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '設計サジェスト基盤')
        projects = {p.identifier: p for p in response.context['projects']}
        self.assertEqual(projects['suggest'].open_count, 1)
        self.assertEqual(projects['bank'].open_count, 0)
        self.assertEqual(projects['bank'].total_count, 1)

    def test_project_detail_lists_its_issues(self):
        response = self.client.get(self.project.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '目的関数コンパイラの素案')
        self.assertNotContains(response, '失敗記録スキーマの調査')

    def test_create_project(self):
        response = self.client.post(reverse('core:project_create'), {
            'name': '実験接続', 'identifier': 'wetlab', 'description': '',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Project.objects.filter(identifier='wetlab').exists())


class ProjectDeleteTests(TrackerTestCase):
    def test_confirm_page_warns_about_the_issues(self):
        response = self.client.get(
            reverse('core:project_delete', args=[self.project.identifier]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'まとめて削除されます')
        self.assertContains(response, self.open_issue.subject)

    def test_delete_project_takes_its_issues_with_it(self):
        response = self.client.post(
            reverse('core:project_delete', args=[self.project.identifier]))
        self.assertRedirects(response, reverse('core:project_list'))
        self.assertFalse(
            Project.objects.filter(identifier=self.project.identifier).exists())
        self.assertFalse(Issue.objects.filter(pk=self.open_issue.pk).exists())
        # 別プロジェクトのチケットは残る
        self.assertTrue(Issue.objects.filter(pk=self.closed_issue.pk).exists())

    def test_empty_project_says_so(self):
        empty = Project.objects.create(name='空っぽ', identifier='empty')
        response = self.client.get(
            reverse('core:project_delete', args=[empty.identifier]))
        self.assertContains(response, 'チケットはありません')


class ListOperationLinkTests(TrackerTestCase):
    """一覧からそのまま編集・削除へ行ける。"""

    def test_issue_list_has_edit_and_delete_links(self):
        html = self.client.get(reverse('core:issue_list')).content.decode()
        self.assertIn(reverse('core:issue_update', args=[self.open_issue.pk]), html)
        self.assertIn(reverse('core:issue_delete', args=[self.open_issue.pk]), html)

    def test_project_list_has_edit_and_delete_links(self):
        html = self.client.get(reverse('core:project_list')).content.decode()
        self.assertIn(
            reverse('core:project_update', args=[self.project.identifier]), html)
        self.assertIn(
            reverse('core:project_delete', args=[self.project.identifier]), html)

    def test_project_detail_has_edit_and_delete_links(self):
        html = self.client.get(self.project.get_absolute_url()).content.decode()
        self.assertIn(
            reverse('core:project_update', args=[self.project.identifier]), html)
        self.assertIn(
            reverse('core:project_delete', args=[self.project.identifier]), html)

    def test_issue_detail_has_edit_and_delete_links(self):
        html = self.client.get(self.open_issue.get_absolute_url()).content.decode()
        self.assertIn(reverse('core:issue_update', args=[self.open_issue.pk]), html)
        self.assertIn(reverse('core:issue_delete', args=[self.open_issue.pk]), html)


class NoCrossLinkTests(TrackerTestCase):
    """スライドと管理画面は相互にリンクしない。"""

    def test_slides_do_not_link_to_the_tracker(self):
        html = self.client.get(reverse('core:slides')).content.decode()
        self.assertNotIn(reverse('core:issue_list'), html)
        self.assertNotIn(reverse('core:project_list'), html)

    def test_tracker_does_not_link_to_the_slides(self):
        html = self.client.get(reverse('core:issue_list')).content.decode()
        self.assertNotIn('href="/"', html)
