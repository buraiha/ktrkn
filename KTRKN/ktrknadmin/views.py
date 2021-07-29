from django.shortcuts import render
from ktrknadmin.models import Terminal

# Create your views here.
def registTerminal(request, terminal_id):
    #端末IDを検索して情報を取得する。
    terminals = Terminal.objects.filter(terminal_id=terminal_id).first()
    print(terminals)

    params = {
        "terminal_id": terminals.terminal_id,
        "user_name": terminals.terminal_user_name,
        "current_host": request._current_scheme_host,
    }

    return render(request, 'ktrknadmin/registterminal.html', params)
