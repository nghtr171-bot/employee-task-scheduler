from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models.employee import Employee

employee_bp = Blueprint('employee', __name__)

# 1. Trang danh sách + Tìm kiếm nhân viên
@employee_bp.route('/')
def index():
    search = request.args.get('search', '')
    if search:
        employees = Employee.query.filter(
            Employee.name.contains(search) | Employee.department.contains(search)
        ).all()
    else:
        employees = Employee.query.all()
    return render_template('employee/index.html', employees=employees, search=search)

# 2. Thêm nhân viên mới
@employee_bp.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    department = request.form.get('department')

    if Employee.query.filter_by(email=email).first():
        flash('Email này đã tồn tại trong hệ thống!', 'danger')
        return redirect(url_for('employee.index'))

    new_emp = Employee(name=name, email=email, phone=phone, department=department)
    db.session.add(new_emp)
    db.session.commit()
    flash('Thêm nhân viên thành công!', 'success')
    return redirect(url_for('employee.index'))

# 3. Xóa nhân viên
@employee_bp.route('/delete/<int:id>')
def delete(id):
    emp = Employee.query.get_or_404(id)
    db.session.delete(emp)
    db.session.commit()
    flash('Đã xóa nhân viên!', 'success')
    return redirect(url_for('employee.index'))