from django.urls import path
from ktrknadmin import views

app_name = "ktrknadmin" # これは、他のテンプレートからviewを呼び出す際に用いるが、この記事では無関係

urlpatterns = [
    path("registterminal/<str:terminal_id>", views.registTerminal, name='registterminal'), 

]