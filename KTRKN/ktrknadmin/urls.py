from django.urls import path
from ktrknadmin import views

app_name = "ktrknadmin" # これは、他のテンプレートからviewを呼び出す際に用いるが、この記事では無関係

urlpatterns = [
    #管理者メニュー
    path("<str:auth_id>", views.adminMenu, name='adminmenu'),

    # ユーザ登録 未実装

    #ユーザリスト
    path("userlist/<str:auth_id>", views.userList, name='userlist'),

    # ユーザ修正
    path("userupdate/<str:auth_id>/<str:terminal_id>", views.userUpdate, name='userupdate'), 

    # 端末登録
    path("registterminal/<str:terminal_id>", views.registTerminal, name='registterminal'), 

    # 利用履歴
    path("history/<str:auth_id>", views.showHistory, name='history'), 

]