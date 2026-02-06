from django.shortcuts import render,redirect
from .models import *
from .forms import *

def homepage(req):

    return render(req,'home.html')


def info_list(req):

    all_info=InformationModel.objects.all()

    context={
        'all_info':all_info
    }

    return render(req,'info-list.html',context)


def add_info(req):

    add_info=InformationForm()

    context={
        'add_info':add_info
    }

    if req.method == 'POST':
        add_info=InformationForm(req.POST)

        if add_info.is_valid():
            add_info.save()
            return redirect('info_list')

    return render(req,'add-info.html',context)


def edit_info(req,id):
    edit_info=InformationModel.objects.get(id=id)
    add_info=InformationForm(instance=edit_info)

    context={
        'add_info':add_info,
        'edit_info':edit_info
    }

    if req.method == 'POST':
        add_info=InformationForm(req.POST,instance=edit_info)

        if add_info.is_valid():
            add_info.save()
            return redirect('info_list')

    return render(req,'edit-info.html',context)

def delete_info(req,id):
    InformationModel.objects.get(id=id).delete()
    return redirect('info_list')


def dept_list(req):

    all_dept=DepartmentModel.objects.all()

    context={
        'all_dept':all_dept
    }

    return render(req,'dept/dept-list.html',context)

def add_dept(req):
    if req.method == 'POST':
        dept=departmentform(req.POST)

        if dept.is_valid():
            dept.save()
            return redirect('dept_list')
    else:
        dept=departmentform()

        
    context={
        'dept':dept
    }

    return render(req,'dept/add-dept.html',context)

def edit_dept(req,id):

    edit_dept=DepartmentModel.objects.get(id=id)
    if req.method == 'POST':
        dept=departmentform(req.POST,instance=edit_dept)

        if dept.is_valid():
            dept.save()
            return redirect('dept_list')
    else:
        dept=departmentform(instance=edit_dept)

        
    context={
        'dept':dept,
        'edit_dept':edit_dept
    }

    return render(req,'dept/edit-dept.html',context)

def delete_dept(req,id):

    DepartmentModel.objects.get(id=id).delete()

    return redirect('dept_list')