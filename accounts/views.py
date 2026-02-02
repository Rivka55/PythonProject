
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.shortcuts import render, redirect, get_object_or_404


from PythonProject.accounts.forms import UserForm
from .models import Task



# הרשמה
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("choose_role")
    else:
        form = UserCreationForm()
    return render(request, "accounts/register.html", {"form": form})


# התנתקות
def logout_view(request):
    logout(request)
    return redirect("login")

def choose_role(request):
    user = request.user
    if request.method == "POST":
        form = UserForm(request.POST, instance=user)

        if form.is_valid():
            form.save()
            if(user.customuser.role == "Manager"):
                return redirect('manager_view')
            return redirect('employee_view')
            
        else:
            return render(request, "accounts/choose_role.html", {
                "error": "חובה לבחור תפקיד וצוות"
            })
    return render(request, "accounts/choose_role.html")



def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # בדיקה אם המשתמש כבר בחר תפקיד
            role = request.session.get("role")
            if role:
                if role == "manager":
                    return redirect("task:manager")
                else:
                    return redirect("task:employee")
            else:
                return redirect('choose_role')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})
