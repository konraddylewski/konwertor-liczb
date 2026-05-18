from django.shortcuts import render

def index(request):
  if request.method == 'POST':
    dec = request.POST.get('liczba_dziesietna')
    dec = int(dec)
    binNr = str(bin(dec))[2:]
    hexNr = str(hex(dec))[2:].upper()
    return render(request, 'templates/index.html', {'dec': dec, 'bin': binNr, 'hex': hexNr})
  else:
    return render(request, 'templates/index.html', {'bin': '', 'hex': ''})