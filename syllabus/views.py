from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import SyllabusForm, TopicForm
from .models import Syllabus, Topic


class SyllabusListView(ListView):
    model = Syllabus
    template_name = 'syllabus/syllabus_list.html'
    context_object_name = 'syllabuses'


class SyllabusDetailView(DetailView):
    model = Syllabus
    template_name = 'syllabus/syllabus_detail.html'
    context_object_name = 'syllabus'


class SyllabusCreateView(CreateView):
    model = Syllabus
    form_class = SyllabusForm
    template_name = 'syllabus/syllabus_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Силлабус илова шуд.')
        return super().form_valid(form)


class SyllabusUpdateView(UpdateView):
    model = Syllabus
    form_class = SyllabusForm
    template_name = 'syllabus/syllabus_form.html'

    def form_valid(self, form):
        messages.success(self.request, 'Силлабус навсозӣ шуд.')
        return super().form_valid(form)


class SyllabusDeleteView(DeleteView):
    model = Syllabus
    template_name = 'syllabus/confirm_delete.html'
    success_url = '/'

    def form_valid(self, form):
        messages.success(self.request, 'Силлабус нест карда шуд.')
        return super().form_valid(form)


def topic_create(request, syllabus_id):
    syllabus = get_object_or_404(Syllabus, pk=syllabus_id)
    form = TopicForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        topic = form.save(commit=False)
        topic.syllabus = syllabus
        topic.save()
        messages.success(request, 'Мавзӯъ илова шуд.')
        return redirect(syllabus)
    return render(request, 'syllabus/topic_form.html', {'form': form, 'syllabus': syllabus, 'title': 'Иловаи мавзӯъ'})


def topic_update(request, pk):
    topic = get_object_or_404(Topic, pk=pk)
    form = TopicForm(request.POST or None, instance=topic)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Мавзӯъ навсозӣ шуд.')
        return redirect(topic.syllabus)
    return render(request, 'syllabus/topic_form.html', {'form': form, 'syllabus': topic.syllabus, 'title': 'Таҳрири мавзӯъ'})


class TopicDeleteView(DeleteView):
    model = Topic
    template_name = 'syllabus/confirm_delete.html'

    def get_success_url(self):
        return reverse('syllabus:detail', kwargs={'pk': self.object.syllabus_id})

    def form_valid(self, form):
        messages.success(self.request, 'Мавзӯъ нест карда шуд.')
        return super().form_valid(form)
