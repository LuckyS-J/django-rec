from django.shortcuts import render
from .forms import PESELForm
from .utils import decode_pesel

# Create your views here.


def pesel_view(request):
    result = None
    if request.method == 'POST':
        form = PESELForm(request.POST)
        if form.is_valid():
            pesel = form.cleaned_data['pesel']
            ok, message, birthdate, gender = decode_pesel(pesel)
            result = {
                'pesel': pesel,
                'ok': ok,
                'message': message,
                'birthdate': birthdate,
                'gender': gender
            }
    else:
        form = PESELForm()
    return render(request, 'pesel_app/pesel.html', {'form': form, 'result': result})
