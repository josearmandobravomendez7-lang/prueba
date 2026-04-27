from django.shortcuts import render
from .models import Alumnos #Accedemos al modelo Alumnos que contiene la estructura de la tabla.
from .forms import ComentarioContactoForm
from .models import ComentarioContacto
from django.shortcuts import get_object_or_404


def registros(request):
    alumnos=Alumnos.objects.all()
#all recupera todos los objetos del modelo (registros de la tabla alumnos)
    return render(request,"registros/principal.html",{'alumnos':alumnos})
#Indicamos el lugar donde se renderizará el resultado de esta vista
# y enviamos la lista de alumnos recuparados

def registrar(request):
    if request.method == 'POST':
        form = ComentarioContactoForm(request.POST)
        if form.is_valid():#Si los datos recibidos son correctos
            form.save()#Inserta
            comentarios=ComentarioContacto.objects.all()
            return render(request,"registros/consultarContacto.html", {'comentarios':comentarios})
    form = ComentarioContactoForm()
    #si algo sale mal se reenvian al formulario los datos ingresados
    return render(request,'inicio/contacto.html',{'form': form})

def consultarComentarioContacto(request):
    comentarios=ComentarioContacto.objects.all()
    #All recupera todos los objetos del modelo (registros de la tabla comentariosContacto)
    return render(request,"registros/consultarContacto.html",{'comentarios':comentarios})
#indicamos el lugar donde se renderizara el resultado de esta vista y enviamos la lista de comentarios recuperados

def eliminarComentarioContacto(request, id,
        confirmacion ='registros/confirmarEliminacion.html'):
        comentario = get_object_or_404(ComentarioContacto, id=id)
        if request.method=='POST':
            comentario.delete()
            comentarios=ComentarioContacto.objects.all()
            return render(request,"registros/consultarContacto.html",{'comentarios':comentarios})
        return render(request, confirmacion, {'object':comentario}) 

def consultarComentarioIndividual(request, id):
    comentario=ComentarioContacto.objects.get(id=id)    
    return render(request,"registros/formEditarComentario.html",{'comentario':comentario})

def editarComentarioContacto(request, id):
     comentario=get_object_or_404(ComentarioContacto, id=id)
     form=ComentarioContactoForm(request.POST, instance=comentario)
     if form.is_valid():
        form.save()
        comentarios=ComentarioContacto.objects.all()
        return render(request, "registros/consultarContacto.html", {'comentarios':comentarios})
     return render(request, "registros/formEditarComentario.html", {'comentario':comentario})