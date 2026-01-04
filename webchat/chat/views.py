from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods

from .forms import EnvironmentForm, UsernameForm
from .models import Environment


@require_http_methods(['GET', 'POST'])
def index(request):
    username_initial = request.session.get('username', '')
    username_form = UsernameForm(request.POST or None, prefix='user', initial={'username': username_initial})
    environment_form = EnvironmentForm(request.POST or None, prefix='env')
    environments = Environment.objects.all()

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'set_username':
            if username_form.is_valid():
                request.session['username'] = username_form.cleaned_data['username']
                messages.success(request, 'Username saved. Pick an environment on the right.')
                return redirect(reverse('chat:index'))
        elif action == 'create_environment':
            if environment_form.is_valid():
                name = environment_form.cleaned_data['name']
                Environment.objects.get_or_create(name=name)
                messages.success(request, f'Environment "{name}" added.')
                return redirect(reverse('chat:index'))

    context = {
        'username_form': username_form,
        'environment_form': environment_form,
        'environments': environments,
    }
    return render(request, 'chat/index.html', context)


@require_http_methods(['GET', 'POST'])
def room(request, room_name):
    username_initial = request.session.get('username', '')
    username_form = UsernameForm(request.POST or None, prefix='user', initial={'username': username_initial})
    environment_form = EnvironmentForm(request.POST or None, prefix='env')
    environments = Environment.objects.all().order_by('name')
    normalized_room = (room_name or '').lower()
    target_room = normalized_room or room_name

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'set_username':
            if username_form.is_valid():
                request.session['username'] = username_form.cleaned_data['username']
                messages.success(request, 'Username saved.')
                return redirect(reverse('chat:room', args=[target_room]))
        elif action == 'create_environment':
            if environment_form.is_valid():
                name = environment_form.cleaned_data['name']
                Environment.objects.get_or_create(name=name)
                messages.success(request, f'Environment "{name}" added.')
                return redirect(reverse('chat:room', args=[name]))

    username = request.session.get('username')
    if not username:
        messages.warning(request, 'Add a username to start chatting.')

    context = {
        'username': username,
        'room_name': normalized_room,
        'username_form': username_form,
        'environment_form': environment_form,
        'environments': environments,
    }
    return render(request, 'chat/room.html', context)
