
from django.shortcuts import render

def churn_rate(request):

    I = 0
    C = 0
    rate = 0

    if request.method == 'POST':
        I = float(request.POST.get('Initcust', 0))
        C = float(request.POST.get('Custlost', 0))

        if I != 0:
            rate = (C / I) * 100

    print("Initcust =", I)
    print("Custlost =", C)
    print("Churn rate =", rate)

    return render(request, 'churnapp/churn.html', {
        'I': I,
        'C': C,
        'rate': round(rate, 2)
    })
