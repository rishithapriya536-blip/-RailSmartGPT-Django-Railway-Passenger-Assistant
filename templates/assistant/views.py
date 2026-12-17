from datetime import date
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import views as auth_views
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import ChatMessage, BookingRequest, PassengerEnquiry, Train
from .chatbot import reply
from .data import TRAINS, PNRS

def home(request):
    return render(request, 'assistant/home.html', {'train_count': len(TRAINS)})

def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(); login(request, user); return redirect('dashboard')
    return render(request, 'assistant/register.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, 'assistant/dashboard.html', {
        'recent': ChatMessage.objects.filter(user=request.user)[:5],
        'booking_count': BookingRequest.objects.filter(user=request.user).count(),
        'enquiry_count': PassengerEnquiry.objects.filter(user=request.user).count(),
        'chat_count': ChatMessage.objects.filter(user=request.user).count(),
        'open_enquiries': PassengerEnquiry.objects.filter(user=request.user).exclude(status='resolved').count(),
    })

@login_required
@require_POST
def chat(request):
    question = request.POST.get('message', '').strip()
    if not question: return JsonResponse({'error': 'Enter a question.'}, status=400)
    if len(question) > 1500: return JsonResponse({'error': 'Please keep your question under 1,500 characters.'}, status=400)
    answer = reply(question)
    ChatMessage.objects.create(user=request.user, question=question, answer=answer)
    return JsonResponse({'answer': answer})

@login_required
def trains(request):
    source = request.GET.get('source', '').strip()
    destination = request.GET.get('destination', '').strip()
    query = request.GET.get('q', '').strip()
    rows = TRAINS
    if source: rows = [t for t in rows if source.lower() in t['source'].lower()]
    if destination: rows = [t for t in rows if destination.lower() in t['destination'].lower()]
    if query: rows = [t for t in rows if query.lower() in (t['number'] + ' ' + t['name'] + ' ' + t['source'] + ' ' + t['destination']).lower()]
    return render(request, 'assistant/trains.html', {'trains': rows, 'source': source, 'destination': destination, 'query': query})

@login_required
def pnr(request):
    result = None; number = ''
    if request.method == 'POST':
        number = request.POST.get('pnr', '').strip()
        if not number.isdigit() or len(number) != 10:
            messages.error(request, 'Enter a valid 10-digit PNR number.')
        else:
            result = PNRS.get(number, {'status': 'No matching demonstration record. Live PNR lookup is not connected.'})
    return render(request, 'assistant/pnr.html', {'result': result, 'number': number})

@login_required
def booking(request):
    if request.method == 'POST':
        try:
            journey_date = date.fromisoformat(request.POST['journey_date'])
            passengers = int(request.POST['passengers'])
        except (ValueError, KeyError):
            messages.error(request, 'Enter a valid journey date and passenger count.'); return redirect('booking')
        passenger_name = request.POST.get('passenger_name', '').strip()
        source = request.POST.get('source', '').strip(); destination = request.POST.get('destination', '').strip()
        if journey_date < date.today() or not 1 <= passengers <= 6 or not passenger_name or not source or not destination or source.casefold() == destination.casefold():
            messages.error(request, 'Check the passenger name, different source/destination, future date and 1–6 passengers.'); return redirect('booking')
        BookingRequest.objects.create(user=request.user, passenger_name=passenger_name, source=source, destination=destination, journey_date=journey_date, passengers=passengers, train_preference=request.POST.get('train_preference', '').strip(), contact_number=request.POST.get('contact_number', '').strip(), notes=request.POST.get('notes', '').strip())
        messages.success(request, 'Your assistance request was saved. No ticket was booked and no payment was taken.'); return redirect('my_bookings')
    return render(request, 'assistant/booking.html')

@login_required
def my_bookings(request):
    return render(request, 'assistant/my_bookings.html', {'bookings': BookingRequest.objects.filter(user=request.user)})

@login_required
def support(request):
    if request.method == 'POST':
        subject = request.POST.get('subject', '').strip(); message = request.POST.get('message', '').strip()
        if subject and message:
            PassengerEnquiry.objects.create(user=request.user, subject=subject, message=message)
            messages.success(request, 'Your enquiry has been submitted and saved to your support history.'); return redirect('support')
        messages.error(request, 'Complete both fields.')
    return render(request, 'assistant/support.html', {'enquiries': PassengerEnquiry.objects.filter(user=request.user)})

@login_required
def history(request):
    return render(request, 'assistant/history.html', {'chats': ChatMessage.objects.filter(user=request.user)})
