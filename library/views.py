from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer

@api_view(['GET'])
def book_list(request):
    """
    Obtener todos los libros o filtrar por autor.
    Ruta: /api/books/ o /api/books/?author=Nombre
    """
    books = Book.objects.all()
    
    # Obtener el parámetro 'author' de la URL si existe
    author_param = request.query_params.get('author', None)
    if author_param is not None:
        # Filtra buscando coincidencia exacta (o usa __icontains para ignorar mayúsculas/minúsculas)
        books = books.filter(author__icontains=author_param)
        
    serializer = BookSerializer(books, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def book_detail(request, pk):
    """
    Obtener un libro específico mediante su ID.
    Ruta: /api/books/<id>/
    """
    try:
        book = Book.objects.get(pk=pk)
    except Book.DoesNotExist:
        return Response({'error': 'Libro no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        
    serializer = BookSerializer(book)
    return Response(serializer.data)