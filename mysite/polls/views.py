from django.shortcuts import render, redirect

from .predictor import predict

FEATURES = ['NumDots', 'PathLevel', 'NumDash', 'NumSensitiveWords', 'PctExtHyperlinks',
            'PctExtResourceUrls', 'InsecureForms', 'PctNullSelfRedirectHyperlinks',
            'FrequentDomainNameMismatch', 'SubmitInfoToEmail', 'IframeOrFrame']


def index_func(request):
    res = 0
    if request.method == 'POST':
        if not request.POST.get('name'):
            return redirect('homepage')
        try:
            values = {name: float(request.POST[name]) for name in FEATURES}
        except (KeyError, ValueError):
            return redirect('homepage')
        res = predict(values)

    return render(request, "index.html", {'response': res})
