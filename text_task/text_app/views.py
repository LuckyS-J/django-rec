from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from .forms import UploadFileForm
from .utils import process_text_preserve_punct


def upload_file(request):
    processed = None
    original = None
    if request.method == 'POST':
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded = request.FILES['file']
            original = uploaded.read().decode('utf-8')
            processed = process_text_preserve_punct(original)
            return render(request, 'text_app/result.html', {'original': original, 'processed': processed})
    else:
        form = UploadFileForm()
    return render(request, 'text_app/upload.html', {'form': form})
