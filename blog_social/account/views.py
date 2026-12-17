from django.contrib.auth import authenticate,login
from django.http import HttpResponse
from django.shortcuts import render
from .forms import LoginForm
# pagina 14
from django.contrib.auth.decorators import login_required
# SSS

# pagina 14
@ login_required
def dashboard(request):
    return render(
        request,
        'account/dashboard.html',
        {'section':'dashboard'}
    )
# SSS
def user_login(request) :
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid() :
            cd = form.cleaned_data
            user = authenticate(
                request,
                username = cd['username'],
                password = cd['password']
        )    
        if user is not None:
            if user.is_active:
                login(request,user)
                return HttpResponse('Authenticated Sucessfully!')
            else :
                return HttpResponse('Disabled Account!')
        else :
            return HttpResponse('Invalid Login')
    else :
        form =LoginForm()
        return render(
            request,
            'account/login.html',
            {'form': form}
        )



        