from django.contrib.auth.decorators import login_not_required
from django.utils.decorators import method_decorator
from django.views import generic


# 公開サイト（funitclub.org）の中で動く。ログインは要らない。
# 本番では homepage 側の LoginRequiredMiddleware が既定で全画面を閉じるので、
# 公開する画面には login_not_required を付ける。
@method_decorator(login_not_required, name='dispatch')
class IndexView(generic.TemplateView):
    """トップページ。WG のアプリに合わせて書き換える。"""

    template_name = 'protein/index.html'
