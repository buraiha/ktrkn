from django.shortcuts import render
from ktrknadmin.models import Terminal
from django.http import HttpResponse
from .common import authUser
from .models import Terminal
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse
from django.shortcuts import redirect
from ktrkn.models import Schedule, Checkin

# Create your views here.
#端末Cookie登録
def registTerminal(request, terminal_id):
    #管理者認証 始まり
    authresult = authUser(terminal_id)
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    #管理者認証 終わり

    terminals = Terminal.objects.filter(terminal_id=terminal_id).first()
    params = {
        "auth_terminal": terminals.terminal_id,
        "regist_id": terminal_id,
        "user_name": terminals.terminal_user_name,
        "current_host": request._current_scheme_host,
    }

    return render(request, 'ktrknadmin/registterminal.html', params)

# ユーザリスト
def userList(requests, auth_id):
    #管理者認証 始まり
    authresult = authUser(auth_id)
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    elif authresult[0] == 1:
        return HttpResponse("あなたは登録ユーザではありません") # 管理者以外も弾く
    #管理者認証 終わり

    userList = Terminal.objects.all().order_by("id")

    params = {
        'auth_terminal': authresult[1],
        'userList': userList,
    }

    return render(requests, 'ktrknadmin/userlist.html', params)

# ユーザ編集
def userUpdate(requests, auth_id, terminal_id):
    #管理者認証 始まり
    authresult = authUser(auth_id)
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    elif authresult[0] == 1:
        return HttpResponse("あなたは登録ユーザではありません") # 管理者以外も弾く
    #管理者認証 終わり

    if requests.method == "POST":
        #データ登録
        target = Terminal.objects.get(terminal_id=terminal_id)
        target.terminal_user_name = requests.POST['terminal_user_name']
        if requests.POST['admin'] == "True":
            target.admin_flg = True
        else:
            target.admin_flg = False
        target.save()
        #リスト表示に戻ります
        return redirect("ktrknadmin:userlist", auth_id)
    else:
        #データ表示
        terminal = Terminal.objects.filter(terminal_id=terminal_id).first()

        params = {
            'auth_terminal': authresult[1],
            'terminal': terminal,
        }
        #修正画面に飛びます
        return render(requests, 'ktrknadmin/userupdate.html', params)


#管理者メニュー
def adminMenu(requests, auth_id):
    #管理者認証 始まり
    authresult = authUser(auth_id)
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    elif authresult[0] == 1:
        return HttpResponse("あなたは登録ユーザではありません") # 管理者以外も弾く
    #管理者認証 終わり

    params = {
        'auth_terminal': authresult[1],
        'auth_id': auth_id,
    }
    return render(requests, 'ktrknadmin/adminmenu.html', params)

#利用履歴
def showHistory(requests, auth_id):
    #管理者認証 始まり
    authresult = authUser(auth_id)
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    elif authresult[0] == 1:
        return HttpResponse("あなたは登録ユーザではありません") # 管理者以外も弾く
    #管理者認証 終わり

    # DBの中身はUTCで入っているため、そのまま出すと世界標準時になってしまう。
    #行くかも履歴取得 
    sc_sql = """
select 
A.id,A.scheduled_date, 
B.terminal_user_name, 
A.updated_at
from ktrkn_schedule as A,
ktrknadmin_terminal as B
WHERE A.terminal_id = B.terminal_id
ORDER BY 1
"""
    sc = Schedule.objects.raw(sc_sql)
    
    #チェックイン履歴取得
    ci_sql = """
select 
A.id,
A.checkin_date,
B.terminal_user_name, 
A.updated_at
from ktrkn_checkin as A,
ktrknadmin_terminal as B
WHERE A.terminal_id = B.terminal_id
ORDER BY 1
"""
    ci = Checkin.objects.raw(ci_sql)

    params = {
        'auth_terminal': authresult[1],
        'schedules': sc,
        'checkins': ci,
    }

    return render(requests, 'ktrknadmin/history.html', params)
