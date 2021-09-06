from django.urls import path
from ktrkn import views

app_name = "ktrkn" # これは、他のテンプレートからviewを呼び出す際に用いるが、この記事では無関係

urlpatterns = [
    #メインメニュー
    path("", views.mainMenu, name='mainmenu'),
    #いこうかな登録
    path("registSchedule/<int:fac_id>", views.registSchedule, name='registSchedule'), 
    path("registSchedule_post/", views.registSchedulePOST, name='registSchedule_post'), 

    #きてるかな確認
    path("show/", views.show, name="show"),

    #チェックイン
    path("checkin/<int:fac_id>", views.checkin, name="checkin"),

]