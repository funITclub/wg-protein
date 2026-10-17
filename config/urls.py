from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # 本番（funitclub.org）では /protein/ に付く。ここでは手元で見るための入口。
    path('', include('protein.urls', namespace='protein')),
]
