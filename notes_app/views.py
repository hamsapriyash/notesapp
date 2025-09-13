from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

import json

from .forms import SignUpForm, NoteForm
from .models import Note

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

@login_required
def home_view(request):
    notes = Note.objects.filter(user=request.user).order_by('order')
    form = NoteForm()
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.order = notes.count()
            note.save()
            return redirect('home')
    return render(request, 'home.html', {'form': form, 'notes': notes})


def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.delete()
    return redirect('home')


@login_required
def move_note(request, note_id, direction):
    note = Note.objects.get(id=note_id, user=request.user)
    if direction == 'up':
        swap = Note.objects.filter(user=request.user, order__lt=note.order).order_by('-order').first()
    else:
        swap = Note.objects.filter(user=request.user, order__gt=note.order).order_by('order').first()

    if swap:
        note.order, swap.order = swap.order, note.order
        note.save()
        swap.save()

    return redirect('home')

@login_required
def save_order(request):
    if request.method == "POST":
        data = json.loads(request.body)
        order = data.get("order", [])
        for i, note_id in enumerate(order):
            Note.objects.filter(id=note_id, user=request.user).update(order=i)
        return JsonResponse({"status": "ok"})
