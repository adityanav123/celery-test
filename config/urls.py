from django.contrib import admin
from django.urls import path

from taskapp.views import get_chain_result, get_result, trigger_addition, trigger_chain

urlpatterns = [
    path("admin/", admin.site.urls),
    path("trigger-add/", trigger_addition),
    path("get-result/", get_chain_result),
    path("trigger-chain/", trigger_chain),
]
