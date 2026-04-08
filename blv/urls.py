from django.urls import re_path, include
from django.urls import path #, re_path
from rest_framework import routers
from blv import api_views, views

from blv.admin import admin_site

router = routers.DefaultRouter()
router.register(r'location', api_views.LocationViewSet)
router.register(r'material', api_views.MaterialViewSet)
router.register(r'sheet', api_views.SheetViewSet)

urlpatterns = [
    # path('templog/list', views.templog_list, name='templog_list'),
    re_path(r'api/', include(router.urls)),
    re_path(r'api/', include('rest_framework.urls')), #, namespace='rest_framework')),
    re_path(r'api-auth/', include('rest_framework.urls')),
    path('Verwaltung/', admin_site.urls),
    path('print/material/<int:mid>/thickness/<int:thick>/location/<int:lid>/size_x/<int:size_x>/size_y/<int:size_y>', views.printableView),
        ]
