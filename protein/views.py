from django.contrib.auth.decorators import login_not_required
from django.utils.decorators import method_decorator
from django.views import generic


@method_decorator(login_not_required, name='dispatch')
class SlidesView(generic.TemplateView):
    """発表資料「機能性タンパク質設計サジェストAI研究」の Web 版。

    本番は既定で全画面がログイン必須なので、公開するこのページだけ外す。
    """

    template_name = 'protein/slides.html'
