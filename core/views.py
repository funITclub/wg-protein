from django.views import generic


class IndexView(generic.TemplateView):
    """トップページ。WG のアプリに合わせて書き換える。"""

    template_name = 'core/index.html'


class SlidesView(generic.TemplateView):
    """発表資料「機能性タンパク質設計サジェストAI研究」の Web 版。"""

    template_name = 'core/slides.html'
