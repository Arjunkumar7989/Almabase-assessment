from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from .models import User, Contact

@csrf_exempt
def register_user(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            phone_number = data.get('phone_number')
            email = data.get('email', '')

            if not name or not phone_number:
                return JsonResponse({'error': 'Name and phone number are required'}, status=400)

            # Prevent duplicate numbers
            if User.objects.filter(phone_number=phone_number).exists():
                return JsonResponse({'message': 'User already exists'}, status=200)

            User.objects.create(name=name, phone_number=phone_number, email=email)
            return JsonResponse({'message': 'User registered successfully'}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)

    return JsonResponse({'error': 'Only POST method allowed'}, status=405)


@csrf_exempt
def import_contacts(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_phone = data.get('user_phone')
            contacts = data.get('contacts', [])

            try:
                user = User.objects.get(phone_number=user_phone)
            except User.DoesNotExist:
                return JsonResponse({'error': 'User not found'}, status=404)

            for contact in contacts:
                Contact.objects.create(
                    user=user,
                    name=contact.get('name', ''),
                    phone_number=contact.get('phone_number', '')
                )

            return JsonResponse({'message': 'Contacts imported successfully'}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)


@csrf_exempt
def report_spam(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            phone_number = data.get('phone_number')

            if not phone_number:
                return JsonResponse({'error': 'Phone number required'}, status=400)

            contact, _ = Contact.objects.get_or_create(phone_number=phone_number)
            contact.spam_count += 1
            contact.save()

            return JsonResponse({'message': 'Spam reported successfully', 'spam_count': contact.spam_count}, status=200)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)

    return JsonResponse({'error': 'Only POST allowed'}, status=405)


def search_contacts(request):
    query = request.GET.get('query', '')
    if not query:
        return JsonResponse({'error': 'Query parameter is required'}, status=400)

    users = User.objects.filter(name__icontains=query) | User.objects.filter(phone_number__icontains=query)
    contacts = Contact.objects.filter(name__icontains=query) | Contact.objects.filter(phone_number__icontains=query)

    results = []

    for user in users:
        results.append({
            'name': user.name,
            'phone_number': user.phone_number,
            'spam_likelihood': 0
        })

    for contact in contacts:
        results.append({
            'name': contact.name,
            'phone_number': contact.phone_number,
            'spam_likelihood': contact.spam_count
        })

    return JsonResponse({'results': results}, status=200)
