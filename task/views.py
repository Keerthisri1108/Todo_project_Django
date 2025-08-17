from django.shortcuts import render,HttpResponse,redirect
from task.models import Task
# def home(request):
#     return HttpResponse("home Page")


# Create your views here.

def home(request):
    Incomplete_task=Task.objects.all().filter(is_completed=False)
    Complete_task=Task.objects.all().filter(is_completed=True)

    
    context={
        # 'task':task

        'incomplete':Incomplete_task,
        'complete':Complete_task
}

    # info={
    #     "batch": "M1",
    #     'course':'Django',

    # }
    
    return render(request,'home.html',context)
def marks_as_done(request,pk):
        task=Task.objects.get(id=pk)
        task.is_completed=True 
        task.save()
        return redirect('home')
    


def marks_as_undone(request,pk):
        task=Task.objects.get(id=pk)
        task.is_completed=False 
        task.save()
        return redirect('home')

def delete_task(request,pk):
    task=Task.objects.get(id=pk)
    task.delete()
    return redirect('home')


def edit(request,pk):
    task=Task.objects.get(id=pk)
    if request.method=='POST':
        task.task=request.POST.get('task')
        task.save()
        return redirect('home')
    context={
        'data':task
    }
    return render(request,'edit.html',context)


def add(request):
        if request.method=='POST':
            Task.objects.create(task=request.POST['task'], is_completed=False)
            return redirect('home')
