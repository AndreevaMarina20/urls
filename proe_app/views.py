from django.shortcuts import HttpResponse

def sum_vie(request):
    some_var = int(request.GET.get('a', 0))
    some_var2 = int(request.GET.get('b', 0))
    result = some_var + some_var2

    return HttpResponse(str(result))

def substr(request):
    some_var = int(request.GET.get('a', 0))
    some_var2 = int(request.GET.get('b', 0))
    result = some_var - some_var2

    return HttpResponse(str(result))

def multi(request):
    some_var = int(request.GET.get('a', 0))
    some_var2 = int(request.GET.get('b', 0))
    result = some_var * some_var2

    return HttpResponse(str(result))

def divis(request):
    some_var = int(request.GET.get('a', 0))
    some_var2 = int(request.GET.get('b', 0))
    result = some_var / some_var2

    return HttpResponse(str(result))