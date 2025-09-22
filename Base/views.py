from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages

# Create your views here.
def home(request):
    return render(request, 'home.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        subject = f"New Contact Form Submission from {name}"
        body = f"""
        Name: {name}
        Email: {email}
        Message: {message}
        """

        try:
            send_mail(
                subject,
                body,
                settings.EMAIL_HOST_USER,   # FROM
                [settings.EMAIL_HOST_USER], # TO
                fail_silently=False,
            )
            messages.success(request, "Message sent successfully!")
        except Exception as e:
            messages.error(request, f" Error: {e}")

        return redirect("contact")

    return render(request, "home.html")