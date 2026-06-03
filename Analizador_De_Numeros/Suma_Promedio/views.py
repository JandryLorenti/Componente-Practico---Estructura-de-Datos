from django.shortcuts import render

def suma(request):
    resultado = None
    if request.method == 'POST':
        datos = request.POST.get('numeros')
        if datos:
            try:
                numeros = list(map(int, datos.split()))
                if len(numeros) > 0:
                    resultado = {
                        'Numeros': numeros,
                        'Suma' : sum(numeros),
                        'Promedio' : sum(numeros) / len(numeros),
                        'Mayor' : max(numeros),
                        'Menor' : min(numeros),
                        'Pares' : list(filter(lambda x : x % 2 == 0, numeros)),
                        'Impares' : list(filter(lambda x : x % 2 != 0, numeros)),
                        'Cuadrados' : list(map(lambda x : x **2, numeros)),
                        'MenorA' : list(filter(lambda x : x > 10 and x < 100, numeros))
                    }
            except ValueError:
                resultado = "Ingrese valores separados por un espacio"
    return render(request,'taller.html',{'resultado': resultado})

