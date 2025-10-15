from django.urls import path
from .views import sum_vie, substr, multi, divis
from django.contrib.sitemaps.views import sitemap

urlpatterns = [
    path('sum', sum_vie),
    path('sub', substr),
    path('mul', multi),
    path('div', divis)
]
