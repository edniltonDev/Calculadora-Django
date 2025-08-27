from django.shortcuts import render

def calculadora(request):
    resultado = None
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1'))
            num2 = float(request.POST.get('num2'))
            operacao = request.POST.get('operacao')

            if operacao == '+':
                resultado = num1 + num2
            elif operacao == '-':
                resultado = num1 - num2
            elif operacao == '*':
                resultado = num1 * num2
            elif operacao == '/':
                if num2 != 0:
                    resultado = num1 / num2
                else:
                    resultado = "Erro: Divisão por zero"
            
        except (ValueError, TypeError):
            resultado = "Entrada inválida"
    
    return render(request, 'calculadora/calculadora.html', {'resultado': resultado})

