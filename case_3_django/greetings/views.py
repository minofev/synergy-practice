from django.shortcuts import render

from .forms import VisitorForm


def home(request):
    visitor = None

    if request.method == "POST":
        form = VisitorForm(request.POST)
        if form.is_valid():
            visitor = form.save()
            form = VisitorForm()
    else:
        form = VisitorForm()

    return render(request, "greetings/home.html", {"form": form, "visitor": visitor})
