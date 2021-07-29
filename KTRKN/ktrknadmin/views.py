from django.shortcuts import render

# Create your views here.
def registTerminal(request, terminal_id):
    params = {
        "terminal_id": terminal_id,
    }

    return render(request, 'ktrknadmin/registterminal.html', params)
