from django.shortcuts import redirect, render

from .forms import VisitorForm
from .models import Visitor


def home(request):
    if request.method == "POST":
        form = VisitorForm(request.POST)
        if form.is_valid():
            visitor = form.save()
            request.session["visitor_id"] = visitor.pk
            return redirect("greetings:home")
    else:
        form = VisitorForm()

    visitor_id = request.session.pop("visitor_id", None)
    visitor = Visitor.objects.filter(pk=visitor_id).first() if visitor_id else None

    return render(request, "greetings/home.html", {"form": form, "visitor": visitor})
