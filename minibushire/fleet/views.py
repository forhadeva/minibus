from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Vehicle, QuoteRequest, ContactMessage
from django.utils import timezone
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings

def home(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'index.html', {'vehicles': vehicles})

def about(request):
    return render(request, 'about.html')

def locations(request):
    return render(request, 'locations.html')

def vehicle_details(request):
    return render(request, 'vehicle-details.html')

def services(request):
    return render(request, 'services.html')

def policies(request):
    return render(request, 'policies.html')

def terms(request):
    return render(request, 'terms.html')

def confirmation(request):
    return render(request, 'confirmation.html')

@login_required
def admin_panel(request):
    total_quotes = QuoteRequest.objects.count()
    unread_messages = ContactMessage.objects.filter(is_read=False).count()
    active_vehicles = Vehicle.objects.filter(status='available').count()
    total_vehicles = Vehicle.objects.count()
    
    recent_quotes = QuoteRequest.objects.all().order_by('-created_at')[:5]
    recent_messages = ContactMessage.objects.all().order_by('-created_at')[:5]
    vehicles = Vehicle.objects.all()
    
    context = {
        'total_quotes': total_quotes,
        'unread_messages': unread_messages,
        'active_vehicles': active_vehicles,
        'total_vehicles': total_vehicles,
        'recent_quotes': recent_quotes,
        'recent_messages': recent_messages,
        'vehicles': vehicles,
    }
    return render(request, 'admin_index.html', context)

def submit_quote(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        pickup = request.POST.get('pickup')
        destination = request.POST.get('destination')
        date = request.POST.get('date')
        time = request.POST.get('time')
        passengers = request.POST.get('passengers')
        vehicle_type = request.POST.get('vehicle_type', 'minibus')
        trip_type = request.POST.get('trip_type', 'one-way')
        
        QuoteRequest.objects.create(
            name=name,
            email=email,
            phone=phone,
            pickup=pickup,
            destination=destination,
            pickup_date=date,
            pickup_time=time,
            passengers=passengers,
            vehicle_type=vehicle_type,
            trip_type=trip_type
        )

        # Prepare and send email
        subject = f"New Booking Quote Request from {name}"
        message = f"""
        New Booking Details:
        
        Name: {name}
        Email: {email}
        Phone: {phone}
        
        Trip Details:
        Pickup Location: {pickup}
        Destination: {destination}
        Date: {date}
        Time: {time}
        Number of Passengers: {passengers}
        Vehicle Type: {vehicle_type}
        Trip Type: {trip_type}
        """
        
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.DEFAULT_FROM_EMAIL],
                fail_silently=False,
            )
        except Exception as e:
            print(f"Error sending email: {e}")

        return redirect('confirmation')
    return redirect('home')

def submit_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject_line = request.POST.get('subject')
        message_text = request.POST.get('message')
        
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject_line,
            message=message_text
        )

        # Prepare and send email
        subject = f"New Contact Message: {subject_line}"
        full_message = f"""
        New Contact Message received from {name}:
        
        Customer Name: {name}
        Customer Phone: {phone}
        Customer Email: {email}
        Subject: {subject_line}
        
        Message:
        {message_text}
        """
        
        try:
            send_mail(
                subject,
                full_message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.DEFAULT_FROM_EMAIL],
                fail_silently=False,
            )
        except Exception as e:
            print(f"Error sending email: {e}")

        return redirect('confirmation')
    return redirect('home')

@login_required
def add_vehicle(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        v_type = request.POST.get('type')
        capacity = request.POST.get('capacity')
        features = request.POST.get('features')
        status = request.POST.get('status', 'available').lower()
        image_path = request.POST.get('image_path') or 'images/minibus.jpeg'
        
        Vehicle.objects.create(
            name=name,
            type=v_type,
            capacity=capacity,
            features=features,
            status=status,
            image_path=image_path
        )
        messages.success(request, "Vehicle added successfully!")
    return redirect('admin_panel')

@login_required
def update_vehicle(request, vehicle_id):
    if request.method == 'POST':
        try:
            vehicle = Vehicle.objects.get(id=vehicle_id)
            vehicle.name = request.POST.get('name')
            vehicle.type = request.POST.get('type')
            vehicle.capacity = request.POST.get('capacity')
            vehicle.features = request.POST.get('features')
            vehicle.status = request.POST.get('status', 'available').lower()
            if request.POST.get('image_path'):
                vehicle.image_path = request.POST.get('image_path')
            
            vehicle.save()
            messages.success(request, f"Vehicle '{vehicle.name}' updated successfully!")
        except Vehicle.DoesNotExist:
            messages.error(request, "Vehicle not found.")
    return redirect('admin_panel')

@login_required
def delete_vehicle(request, vehicle_id):
    try:
        vehicle = Vehicle.objects.get(id=vehicle_id)
        name = vehicle.name
        vehicle.delete()
        messages.success(request, f"Vehicle '{name}' deleted successfully!")
    except Vehicle.DoesNotExist:
        messages.error(request, "Vehicle not found.")
    return redirect('admin_panel')

def admin_login(request):
    if request.method == 'POST':
        user_name = request.POST.get('username')
        pass_word = request.POST.get('password')
        user = authenticate(request, username=user_name, password=pass_word)
        if user is not None:
            login(request, user)
            return redirect('admin_panel')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'admin_login.html')

def admin_logout(request):
    logout(request)
    return redirect('admin_login')
