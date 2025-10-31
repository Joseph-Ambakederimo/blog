from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User, Group, Permission
from blogy.models import ContactForm
from django.contrib.auth.decorators import login_required
from .models import Manager
from django.contrib import messages
from django.core.mail import send_mail
from django.core.mail import EmailMessage



# Create your views here.


@login_required
def manager_list(request):
    
    manager = Manager.objects.all()
   
    return render(request, 'dashboard/manager_list.html', {'manager': manager})



@login_required
def manager_del(request, pk):
    # login check end

    manager =Manager.objects.get(pk=pk)
    b = User.objects.filter(username=manager.utxt)
    b.delete()
   
    manager.delete()

    return redirect( 'manager_list')



@login_required
def answer_contact(request, contact_id):
    contact = get_object_or_404(ContactForm, pk=contact_id)

    if request.method == 'POST':
        to_email = request.POST.get('to_email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Send the email
        email = EmailMessage(subject, message, to=[to_email])
        email.send()

        # Update the ContactForm object to indicate that a reply has been sent
        contact.response = f"Reply sent to {to_email}:\n{message}"
        contact.save()

        return redirect('contact_list')

    return render(request, 'dashboard/answer_contact.html', {'contact': contact})