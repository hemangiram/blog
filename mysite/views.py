from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib import messages
from jeem.models import jeem
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth import get_user_model
from django.contrib.auth import views as auth_views
from django.urls import reverse_lazy
from django.core.mail import send_mail, BadHeaderError
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.forms import PasswordChangeForm, PasswordResetForm, SetPasswordForm
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.conf import settings
from django.contrib.auth.views import PasswordResetConfirmView, PasswordResetDoneView, PasswordResetCompleteView



User = get_user_model()
User = User

def home(request):
    return redirect('')  # This causes a loop

def con(request):
    return render(request,"contact.html")

def proper(request):
    return render(request,"properties.html")

def details(request):
    return render(request,"property-details.html")

def save(request):
    if request.method=="POST":
        jeem_name=request.POST.get('name')
        jeem_email=request.POST.get('email')
        jeem_subject=request.POST.get('subject')
        jeem_message=request.POST.get('message')
        en=jeem(jeem_name=jeem_name,jeem_email=jeem_email,jeem_subject=jeem_subject,jeem_message=jeem_message)
        en.save()
        
    return render(request,"contact.html")

def register(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')

        if User.objects.filter(username=username).exists():
           messages.error(request,"username already exists")
           return redirect("login") 
        else:
            user=User.objects.create_user(username=username,password=password,first_name=first_name,last_name=last_name,email=email)
            user.save()
            messages.success(request,"user created successfully")
            return redirect("login") 
          
    return render(request,"register.html")

def user_login(request):
    if request.method=="POST":
        print("POST:::")
        print(request.POST)
        username_form=request.POST.get('username')
        password_form=request.POST.get('password')

        print("username_form:", username_form)
        print("password_form:", password_form) 

        user= authenticate(username=username_form,password=password_form)
        print('user:', user)  
        print(username_form)
        if user is not None:
            print("asdsad vjhj")
            login(request,user)
            print("56565656545")
            return render(request,"index.html")
        else:
            messages.error(request,"invalid credentials")
            print("asdsad")
    return render(request,"login.html")


def user_logout(request):
    logout(request)
    return redirect("login")


@login_required(login_url='/login/')  # Redirect to login page if not logged in
def index_view(request):
    return redirect("login")

def index_redirect(request):
    return render(request, 'index.html')

@login_required(login_url='/login/')  # Redirect if user is not logged in
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()  # Save the new password
            update_session_auth_hash(request, user)  # Keep user logged in after password change
            messages.success(request, 'Your password was successfully updated!')
            return redirect('login')  # Optional: redirect to success page
        else:
            messages.error(request, 'Please correct the errors below.')
            # RETURN a response with the form and errors
            return render(request, 'change_password.html', {'fm': form})
    else:
        form = PasswordChangeForm(user=request.user)
        return render(request, 'change_password.html', {'fm': form})


def password_reset_request(request):
    print("Password reset request received")
    if request.method == "POST":
        print("Handling POST request for password reset")
        password_reset_form = PasswordResetForm(request.POST)
        if password_reset_form.is_valid():
            print("Password reset form is valid")
            data = password_reset_form.cleaned_data['email']
            print(f"Email from form: {data}")
           

            # Safe filtering for custom User model
            associated_users = User.objects.filter(email__iexact=data)
            print(f"Found {associated_users.count()} user(s) with this email.")

            if associated_users.exists():
                print("associated_users exists")
                for user in associated_users:
                    subject = "Password Reset Requested"
                    email_template_name = "password_reset_email.txt"
                    context = {
                        "email": user.email,
                        'domain': '127.0.0.1:8002',
                        'site_name': 'mySite',
                        "uid": urlsafe_base64_encode(force_bytes(user.pk)),
                        "user": user,
                        'token': default_token_generator.make_token(user),
                        'protocol': 'http',
                    }
                    email_content = render_to_string(email_template_name, context)
                    print("Email content prepared")
                    try:
                        send_mail(subject, email_content, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
                        print("hello")
                    except BadHeaderError:
                        print
                        messages.error(request, "Invalid header found.")
                        return redirect("password_reset")
                        
            else:
                print("No matching users found with the provided email.")

            messages.success(request, "If the email exists, a reset link has been sent.")
            return redirect("password_reset_done")
    password_reset_form = PasswordResetForm()
    return render(request, "password_reset.html", {"form": password_reset_form})

