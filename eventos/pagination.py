from rest_framework.pagination import PageNumberPagination

#este es para la paginación de los eventos, se puede ajustar el 
# tamaño de página y el máximo permitido.
# ahora devulve count, next, previous y results con los eventos paginados.

class EventoPagination(PageNumberPagination):
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 50