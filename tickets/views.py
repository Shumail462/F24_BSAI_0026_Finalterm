from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from .forms import TicketForm
from .models import Ticket

class TicketListView(LoginRequiredMixin, ListView):
    model = Ticket
    template_name = "tickets/ticket_list.html"
    context_object_name = "tickets"
    ordering = ["-created_at", "-pk"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total"] = Ticket.objects.count()
        context["high"] = Ticket.objects.filter(priority="High").count()
        context["medium"] = Ticket.objects.filter(priority="Medium").count()
        context["low"] = Ticket.objects.filter(priority="Low").count()
        return context
    
class TicketDetailView(LoginRequiredMixin, DetailView):
    model = Ticket
    template_name = "tickets/ticket_detail.html"
    context_object_name = "ticket"


class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def form_valid(self, form):
        form.instance.reporter = self.request.user
        return super().form_valid(form)


class TicketUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = "tickets/ticket_form.html"

    def test_func(self):
        return self.get_object().reporter_id == self.request.user.pk
