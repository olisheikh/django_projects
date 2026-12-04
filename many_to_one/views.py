from django.http import HttpResponse, HttpResponseNotAllowed

def hello(request):
    return HttpResponse("Hello, Django!")

def posts(request):
    keyword = request.GET.get('search')
    demo = ''
    if request.method == 'GET':
        demo = HttpResponse('This is a GET request')
    elif request.method == 'POST':
        demo = HttpResponse('This is a POST request')
    elif request.method == 'PUT':
        demo = HttpResponse('This is a PUT request')
    elif request.method == 'DELETE':
        demo = HttpResponse('This is a DELETE request')
    return HttpResponse(f'This is searched {keyword} and {demo}')



    
