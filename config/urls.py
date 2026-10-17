from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Django 標準の管理サイト。下の tracker とは別物で、互いに依存しない。
    path('admin/', admin.site.urls),

    # チケット管理（自作）。admin の認証もモデル登録も使わない。
    path('tracker/', include('tracker.urls', namespace='tracker')),

    path('', include('protein.urls', namespace='protein')),
]
