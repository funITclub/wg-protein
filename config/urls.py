from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Django 標準の管理サイト。下のチケット管理とは別物で、互いに依存しない。
    path('admin/', admin.site.urls),

    # チケット管理（自作）。admin の認証もモデル登録も使わない。
    # 本番では /protein/tracker/ に付く（homepage の wg-apps.yml で決める）。
    path('tracker/', include('protein_tracker.urls', namespace='protein_tracker')),

    path('', include('protein.urls', namespace='protein')),
]
