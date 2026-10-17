from django.views import generic


class SlidesView(generic.TemplateView):
    """発表資料「機能性タンパク質設計サジェストAI研究」の Web 版。"""

    template_name = 'core/slides.html'
