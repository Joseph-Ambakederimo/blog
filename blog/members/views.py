from django.contrib.auth import authenticate, login as auth_login , logout as auth_logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from manager.models import Manager



def Register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Check if passwords match
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        # Create a new user
        user = User.objects.create(username=username, email=email)
        user.set_password(password1)  # Set the password
        user.save()

        messages.success(request, 'Account created successfully! You can now sign in.')
        return redirect('login')

    return render(request, 'registration/register.html')



# class UserRegisterView(SuccessMessageMixin, generic.CreateView):
#     form_class = SignUpForm
#     template_name = 'registration/register.html'
#     success_url = reverse_lazy('login')
#     success_message = "You have successfully registered. Please log in to continue."

#     def form_valid(self, form):
#         messages.success(self.request, self.success_message)
#         return super().form_valid(form)


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Log in the user
            auth_login(request, user)
            return redirect('panel')  # Redirect to your desired page after login
        else:
            # Authentication failed
            messages.error(request, 'Invalid username or password.')

    return render(request, 'registration/login.html')



def logout(request):
    
    auth_logout(request)
    messages.success(request, 'You have logged out')
    return redirect('login')




@login_required
def change_pass(request):

    if request.method == 'POST':
        oldpass = request.POST.get('oldpass')
        newpass = request.POST.get('newpass')

        if  oldpass == "" or  newpass == "":
            messages.error(request, 'Both old password and new password are required.')
            return redirect('change-password')
        user = authenticate(username=request.user, password=oldpass)

        if user != None :
            user = User.objects.get(username=request.user)
            user.set_password(newpass)
            # request.user.set_password(newpass)
            user.save()
            # request.user.save()
            messages.success(request, 'Password successfully changed.')
            return redirect('logout')
        else:
            messages.error(request, 'Incorrect old password.')
            return redirect('change-password')

    return render(request, 'registration/change-password.html')





def change_pass(request):
    if request.method == 'POST':
        oldpass = request.POST.get('oldpass')
        newpass = request.POST.get('newpass')

        if not oldpass or not newpass:
            messages.error(request, 'Both old password and new password are required.')
            return redirect('change-password')

        if request.user.check_password(oldpass):
            # Change the user's password
            request.user.set_password(newpass)
            request.user.save()
            messages.success(request, 'Password successfully changed.')
            return redirect('login')
        else:
            messages.error(request, 'Incorrect old password.')
            return redirect('change-password')

    return render(request, 'registration/change-password.html')