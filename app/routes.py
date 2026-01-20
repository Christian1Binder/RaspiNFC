from flask import Blueprint, render_template, request, flash, redirect, url_for
from app.service import TimeTrackingService
from app.models import Employee, TimeLog, Absence
from app import db
from datetime import datetime

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return render_template('terminal.html')

@bp.route('/scan', methods=['POST'])
def scan():
    nfc_id = request.form.get('nfc_id')
    action = request.form.get('action') # KOMMEN, GEHEN, etc.

    success, msg = TimeTrackingService.handle_scan(nfc_id, action)

    if success:
        flash(msg, 'success')
    else:
        flash(msg, 'error')

    return redirect(url_for('main.index'))

@bp.route('/dashboard')
def dashboard():
    employees = Employee.query.all()
    return render_template('dashboard.html', employees=employees)

@bp.route('/employee/edit', defaults={'id': None}, methods=['GET', 'POST'])
@bp.route('/employee/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    employee = None
    if id:
        employee = Employee.query.get_or_404(id)

    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        personnel_number = int(request.form['personnel_number'])
        nfc_id = request.form['nfc_id'] or None
        hours_val = request.form['hours']

        if not employee:
            employee = Employee()
            db.session.add(employee)

        employee.first_name = first_name
        employee.last_name = last_name
        employee.email = email
        employee.personnel_number = personnel_number
        employee.nfc_id = nfc_id
        employee.is_40_hours = (hours_val == '40')
        employee.is_41_hours = (hours_val == '41')

        try:
            db.session.commit()
            flash('Mitarbeiter gespeichert.', 'success')
            return redirect(url_for('main.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f'Fehler beim Speichern: {str(e)}', 'error')

    return render_template('employee_form.html', employee=employee)

@bp.route('/timesheet/<int:id>')
def view_timesheet(id):
    employee = Employee.query.get_or_404(id)
    logs = employee.time_logs.order_by(TimeLog.timestamp.desc()).all()
    return render_template('timesheet.html', employee=employee, logs=logs)

@bp.route('/absences/<int:employee_id>', methods=['GET', 'POST'])
def manage_absences(employee_id):
    employee = Employee.query.get_or_404(employee_id)

    if request.method == 'POST':
        absence_type = request.form.get('absence_type')
        start_date_str = request.form.get('start_date')
        end_date_str = request.form.get('end_date')

        try:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').date()

            absence = Absence(
                absence_type=absence_type,
                start_date=start_date,
                end_date=end_date,
                employee=employee
            )
            db.session.add(absence)
            db.session.commit()
            flash('Abwesenheit hinzugefügt.', 'success')
        except ValueError:
            flash('Ungültiges Datumsformat.', 'error')
        except Exception as e:
            flash(f'Fehler: {str(e)}', 'error')

        return redirect(url_for('main.manage_absences', employee_id=employee.id))

    absences = employee.absences.order_by(Absence.start_date.desc()).all()
    return render_template('absences.html', employee=employee, absences=absences)

@bp.route('/absences/delete/<int:id>', methods=['POST'])
def delete_absence(id):
    absence = Absence.query.get_or_404(id)
    employee_id = absence.employee_id
    db.session.delete(absence)
    db.session.commit()
    flash('Abwesenheit gelöscht.', 'success')
    return redirect(url_for('main.manage_absences', employee_id=employee_id))
