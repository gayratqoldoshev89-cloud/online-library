from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Book
from .serializers import BookSerializer


# generics: DETAIL va DELETE
class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDeleteView(generics.DestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# APIView: LIST
class BookListView(APIView):
    def get(self, request):
        books = Book.objects.all().order_by("id")
        return Response(BookSerializer(books, many=True).data)


# APIView: CREATE
class BookCreateView(APIView):
    def post(self, request):
        serializer = BookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# APIView: UPDATE (PUT - hamma field, PATCH - ayrim field)
class BookUpdateView(APIView):
    def put(self, request, pk):
        return self._update(request, pk, partial=False)

    def patch(self, request, pk):
        return self._update(request, pk, partial=True)

    def _update(self, request, pk, partial):
        book = get_object_or_404(Book, pk=pk)
        serializer = BookSerializer(book, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


# APIView: MIXED (hamma amal bitta klassda)
class BookMixedView(APIView):
    def get(self, request, pk=None):
        if pk is None:
            return BookListView().get(request)
        book = get_object_or_404(Book, pk=pk)
        return Response(BookSerializer(book).data)

    def post(self, request, pk=None):
        if pk is not None:
            return self.http_method_not_allowed(request)
        return BookCreateView().post(request)

    def put(self, request, pk=None):
        if pk is None:
            return self.http_method_not_allowed(request)
        return BookUpdateView().put(request, pk)

    def patch(self, request, pk=None):
        if pk is None:
            return self.http_method_not_allowed(request)
        return BookUpdateView().patch(request, pk)

    def delete(self, request, pk=None):
        if pk is None:
            return self.http_method_not_allowed(request)
        get_object_or_404(Book, pk=pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)