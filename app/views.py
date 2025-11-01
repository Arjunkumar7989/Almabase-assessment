from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Contact

@api_view(['POST'])
def add_contact(request):
    name = request.data.get('name')
    phone = request.data.get('phone')
    email = request.data.get('email')

    if not name or not phone:
        return Response({'error': 'Name and phone are required.'}, status=status.HTTP_400_BAD_REQUEST)

    contact = Contact.objects.create(name=name, phone=phone, email=email)
    return Response({'message': 'Contact added successfully', 'id': contact.id}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def get_contacts(request):
    contacts = Contact.objects.all().values()
    return Response(list(contacts), status=status.HTTP_200_OK)


@api_view(['DELETE'])
def delete_contact(request, id):
    try:
        contact = Contact.objects.get(id=id)
        contact.delete()
        return Response({'message': 'Contact deleted successfully'}, status=status.HTTP_200_OK)
    except Contact.DoesNotExist:
        return Response({'error': 'Contact not found'}, status=status.HTTP_404_NOT_FOUND)
