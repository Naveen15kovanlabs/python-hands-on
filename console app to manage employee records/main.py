"""CustomTkinter desktop application for employee management."""

from tkinter import messagebox, ttk
from datetime import date
from collections import Counter

import customtkinter as ctk
from PIL import Image, ImageDraw

from employee_service import EmployeeService
from storage import StorageError
from validators import FIELDS, ValidationError

NAVY = '#142B37'
BLUE = '#245669'
BACKGROUND = '#F5F6F6'
WHITE = '#FFFFFF'
TEXT = '#172F39'
MUTED = '#556670'
BORDER = '#D8DDD8'
PALE_BLUE = '#E7F1EE'
GREEN = '#16836C'
UI_FONT = 'Calibri'
ALL_DEPARTMENTS = 'All departments'

ctk.set_appearance_mode('light')
ctk.set_default_color_theme('blue')


def role_summary(employee):
    return f"{employee['designation']} ({employee['department']})"


def icon(name, color=BLUE, size=20):
    """Draw a consistent set of scalable outline icons for the desktop UI."""
    image = Image.new('RGBA', (72, 72))
    draw = ImageDraw.Draw(image)
    def line(points):
        draw.line([(x * 3, y * 3) for x, y in points], fill=color, width=5, joint='curve')
    def box(bounds, radius=2):
        draw.rounded_rectangle(tuple(value * 3 for value in bounds), radius * 3, outline=color, width=5)
    def circle(bounds):
        draw.ellipse(tuple(value * 3 for value in bounds), outline=color, width=5)
    if name == 'dashboard':
        for x, y in ((3, 3), (13, 3), (3, 13), (13, 13)):
            box((x, y, x + 8, y + 8))
    elif name == 'people':
        circle((7, 3, 15, 11))
        draw.arc((9, 32, 57, 70), 180, 360, fill=color, width=5)
        line([(3, 19), (19, 19)])
        draw.arc((44, 10, 66, 34), 270, 90, fill=color, width=4)
    elif name == 'department':
        box((8, 2, 16, 8)); box((2, 16, 10, 22)); box((14, 16, 22, 22))
        line([(12, 8), (12, 12), (6, 12), (6, 16)])
        line([(12, 12), (18, 12), (18, 16)])
    elif name == 'plus':
        line([(12, 4), (12, 20)]); line([(4, 12), (20, 12)])
    elif name == 'search':
        circle((3, 3, 16, 16)); line([(15, 15), (21, 21)])
    elif name == 'edit':
        line([(4, 20), (5, 14), (17, 2), (22, 7), (10, 19), (4, 20)])
        line([(14, 5), (19, 10)])
    elif name == 'delete':
        line([(3, 6), (21, 6)]); line([(9, 6), (9, 3), (15, 3), (15, 6)])
        line([(6, 6), (7, 21), (17, 21), (18, 6)])
        line([(10, 10), (10, 17)]); line([(14, 10), (14, 17)])
    elif name == 'clock':
        circle((3, 3, 21, 21)); line([(12, 6), (12, 12), (16, 14)])
    elif name == 'arrow':
        line([(4, 12), (20, 12), (14, 6)]); line([(20, 12), (14, 18)])
    elif name == 'check':
        line([(4, 12), (9, 17), (20, 6)])
    return ctk.CTkImage(image, size=(size, size))


class EmployeeApp(ctk.CTk):
    def __init__(self, service=None):
        super().__init__()
        self.service = service or EmployeeService()
        self.title('PeopleDesk | Employee Management')
        self.geometry('1320x820')
        self.minsize(980, 660)
        self.configure(fg_color=BACKGROUND)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.page = 'Dashboard'
        self.records = {}
        self.nav_buttons = {}
        self.notice = ''
        self.build_sidebar()
        self.content = ctk.CTkFrame(self, fg_color=BACKGROUND, corner_radius=0)
        self.content.grid(row=0, column=1, sticky='nsew', padx=28, pady=24)
        self.content.grid_columnconfigure(0, weight=1)
        self.configure_table_style()
        self.show_dashboard()
        self.bind('<Control-n>', lambda event: self.open_add())
        self.bind('<Control-f>', self.focus_search)

    def build_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=232, fg_color=NAVY, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky='ns')
        sidebar.grid_propagate(False)
        sidebar.grid_columnconfigure(0, weight=1)
        sidebar.grid_rowconfigure(7, weight=1)
        brand = ctk.CTkFrame(sidebar, fg_color='transparent')
        brand.grid(row=0, column=0, sticky='ew', padx=20, pady=(30, 38))
        mark = ctk.CTkFrame(brand, fg_color=PALE_BLUE, width=43, height=43, corner_radius=12)
        mark.pack(side='left', padx=(0, 10))
        mark.pack_propagate(False)
        ctk.CTkLabel(mark, text='', image=icon('people', NAVY, 24)).pack(expand=True)
        names = ctk.CTkFrame(brand, fg_color='transparent')
        names.pack(side='left')
        ctk.CTkLabel(names, text='PeopleDesk', text_color=WHITE, font=(UI_FONT, 21)).pack(anchor='w')
        ctk.CTkLabel(names, text='Employee management', text_color='#A0B3CD', font=(UI_FONT, 10)).pack(anchor='w')
        for row, (label, symbol, command) in enumerate([
                ('Dashboard', 'dashboard', self.show_dashboard),
                ('Employees', 'people', self.show_employees),
                ('Add employee', 'plus', self.open_add)], start=2):
            button = ctk.CTkButton(sidebar, text=label, image=icon(symbol, WHITE), command=command,
                                   anchor='w', height=46, corner_radius=8, font=(UI_FONT, 14),
                                   fg_color='transparent', hover_color='#294752', text_color='#E3EBF7')
            button.grid(row=row, column=0, padx=14, pady=3, sticky='ew')
            self.nav_buttons[label] = button

    def configure_table_style(self):
        style = ttk.Style(self)
        style.theme_use('clam')
        style.configure('Employees.Treeview', background=WHITE, fieldbackground=WHITE,
                        foreground=TEXT, rowheight=45, borderwidth=0, relief='flat', bordercolor=WHITE,
                        lightcolor=WHITE, darkcolor=WHITE, font=(UI_FONT, 11))
        style.configure('Employees.Treeview.Heading', background='#EDF0EB', foreground='#415553',
                        font=(UI_FONT, 10, 'bold'), relief='flat', padding=12)
        style.map('Employees.Treeview', background=[('selected', '#D2E5DE')],
                  foreground=[('selected', NAVY)])

    def reset_page(self, page, subtitle):
        self.page = page
        for widget in self.content.winfo_children():
            widget.destroy()
        for row in range(5):
            self.content.grid_rowconfigure(row, weight=0)
        for label, button in self.nav_buttons.items():
            button.configure(fg_color=BLUE if label == page else 'transparent')
        heading = ctk.CTkFrame(self.content, fg_color='transparent')
        heading.grid(row=0, column=0, sticky='ew', pady=(0, 22))
        heading.grid_columnconfigure(0, weight=1)
        dashboard = page == 'Dashboard'
        title = 'Workforce overview' if dashboard else 'Employee directory'
        ctk.CTkLabel(heading, text=title, font=(UI_FONT, 32, 'bold'), text_color=TEXT).grid(
            row=0, column=0, sticky='w', pady=(0, 2))
        ctk.CTkLabel(heading, text=subtitle, font=(UI_FONT, 13), text_color=MUTED).grid(
            row=1, column=0, sticky='w')
        self.action_button(heading, 'Add employee', self.open_add,
                           image=icon('plus', WHITE, 17)).grid(
                               row=0, column=1, rowspan=2, sticky='e')
        if self.notice:
            ctk.CTkLabel(heading, text=self.notice, image=icon('check', GREEN, 16), compound='left', text_color=GREEN, font=(UI_FONT, 12, 'bold')).grid(row=2, column=0, sticky='w', padx=24, pady=(0, 10))
            self.notice = ''

    def action_button(self, parent, text, command, **kwargs):
        options = dict(height=42, corner_radius=8, font=(UI_FONT, 13, 'bold'), fg_color=BLUE, hover_color='#163E4E')
        options.update(kwargs)
        return ctk.CTkButton(parent, text=text, command=command, **options)

    def show_error(self, error):
        messagebox.showerror('Employee management', str(error), parent=self)

    def show_dashboard(self):
        self.reset_page('Dashboard', date.today().strftime('%A, %d %B %Y'))
        try:
            stats = self.service.dashboard()
            records = self.service.list_employees()
        except StorageError as exc:
            self.show_error(exc)
            return
        summary = ctk.CTkFrame(self.content, fg_color=WHITE, corner_radius=6,
                               border_width=1, border_color=BORDER)
        summary.grid(row=1, column=0, sticky='ew', pady=(0, 20))
        month = date.today().strftime('%Y-%m')
        starters = sum(record['joining_date'].startswith(month) for record in records)
        for column, (label, value) in enumerate([
                ('Total employees', stats['total']), ('Departments', stats['departments']),
                ('Joining this month', starters)]):
            summary.grid_columnconfigure(column, weight=1, uniform='metrics')
            ctk.CTkLabel(summary, text=label, text_color=MUTED, font=(UI_FONT, 14)).grid(
                row=0, column=column, sticky='w', padx=20, pady=(12, 0))
            ctk.CTkLabel(summary, text=str(value), text_color=TEXT, font=(UI_FONT, 30, 'bold')).grid(
                row=1, column=column, sticky='w', padx=20, pady=(0, 12))
        self.content.grid_rowconfigure(3, weight=1)
        body = ctk.CTkFrame(self.content, fg_color='transparent')
        body.grid(row=3, column=0, sticky='nsew')
        body.grid_columnconfigure(0, weight=3)
        body.grid_columnconfigure(1, weight=2)
        body.grid_rowconfigure(0, weight=1)
        panel = ctk.CTkFrame(body, fg_color=WHITE, corner_radius=6, border_width=1, border_color=BORDER)
        panel.grid(row=0, column=0, sticky='nsew', padx=(0, 12))
        panel_header = ctk.CTkFrame(panel, fg_color='transparent')
        panel_header.pack(fill='x', padx=16, pady=14)
        ctk.CTkLabel(panel_header, text='Recent additions', font=(UI_FONT, 22), text_color=TEXT).pack(side='left')
        self.action_button(panel_header, 'Directory', self.show_employees, width=88, height=32,
                           image=icon('arrow', BLUE, 14), compound='right', fg_color=PALE_BLUE,
                           text_color=BLUE, hover_color='#D9E9E5').pack(side='right')
        if stats['recent']:
            roster = ctk.CTkScrollableFrame(panel, fg_color=WHITE, scrollbar_button_color=BORDER)
            roster.pack(fill='both', expand=True, padx=10, pady=(0, 12))
            for record in stats['recent']:
                self.recent_employee(roster, record)
        else:
            self.empty_state(panel, 'Your directory is empty', 'Add your first employee to get started.', self.open_add)
        distribution = ctk.CTkFrame(body, fg_color=WHITE, corner_radius=6, border_width=1, border_color=BORDER)
        distribution.grid(row=0, column=1, sticky='nsew')
        ctk.CTkLabel(distribution, text='Department mix', text_color=TEXT, font=(UI_FONT, 22)).pack(anchor='w', padx=18, pady=(18, 4))
        ctk.CTkLabel(distribution, text='Share of total headcount', text_color=MUTED, font=(UI_FONT, 12)).pack(anchor='w', padx=18, pady=(0, 12))
        if records:
            counts = Counter(record['department'].casefold() for record in records)
            names = {record['department'].casefold(): record['department'] for record in records}
            chart = ctk.CTkScrollableFrame(distribution, fg_color=WHITE, scrollbar_button_color=BORDER)
            chart.pack(fill='both', expand=True, padx=10, pady=(0, 12))
            for department, count in counts.most_common():
                bar_row = ctk.CTkFrame(chart, fg_color='transparent')
                bar_row.pack(fill='x', padx=5, pady=6)
                ctk.CTkLabel(bar_row, text=names[department], text_color=TEXT, font=(UI_FONT, 12)).pack(side='left')
                ctk.CTkLabel(bar_row, text=f'{count}  ({count / len(records):.0%})', text_color=MUTED, font=(UI_FONT, 11)).pack(side='right')
                bar = ctk.CTkProgressBar(chart, height=5, fg_color=PALE_BLUE, progress_color=BLUE)
                bar.pack(fill='x', padx=5, pady=(0, 8))
                bar.set(count / len(records))
        else:
            self.empty_state(distribution, 'No departments yet', 'Departments appear as employees are added.')

    def recent_employee(self, parent, record):
        row = ctk.CTkFrame(parent, fg_color='transparent')
        row.pack(fill='x', padx=4)
        row.grid_columnconfigure(1, weight=1)
        initials = ''.join(word[0] for word in record['name'].split()[:2]).upper()
        ctk.CTkLabel(row, text=initials, width=42, height=42, corner_radius=21,
                     fg_color=PALE_BLUE, text_color=BLUE, font=(UI_FONT, 15)).grid(
                         row=0, column=0, rowspan=2, padx=(2, 12), pady=9)
        name = ctk.CTkButton(row, text=record['name'], anchor='w', width=1, height=26,
                             border_spacing=0, fg_color='transparent', hover_color=PALE_BLUE,
                             text_color=TEXT, font=(UI_FONT, 14, 'bold'),
                             command=lambda: EmployeeForm(self, record, read_only=True))
        name.grid(row=0, column=1, sticky='sw')
        ctk.CTkLabel(row, text=role_summary(record),
                     text_color=MUTED, height=22, font=(UI_FONT, 12)).grid(row=1, column=1, sticky='nw')
        ctk.CTkFrame(row, height=1, fg_color=BORDER).grid(row=2, column=0, columnspan=2, sticky='ew')

    def empty_state(self, parent, title, description, command=None):
        frame = ctk.CTkFrame(parent, fg_color='transparent')
        frame.pack(fill='both', expand=True, padx=14, pady=12)
        center = ctk.CTkFrame(frame, fg_color='transparent')
        center.place(relx=.5, rely=.45, anchor='center')
        ctk.CTkLabel(center, text='', image=icon('people', BLUE, 32), fg_color=PALE_BLUE, corner_radius=16, width=64, height=64).pack(pady=(0, 12))
        ctk.CTkLabel(center, text=title, text_color=TEXT, font=(UI_FONT, 15, 'bold')).pack()
        ctk.CTkLabel(center, text=description, text_color=MUTED, wraplength=205, font=(UI_FONT, 12), justify='center').pack(pady=(4, 14))
        if command:
            self.action_button(center, 'Add employee', command, image=icon('plus', WHITE, 16)).pack()

    def make_table(self, parent, columns):
        frame = ctk.CTkFrame(parent, fg_color=WHITE)
        frame.pack(fill='both', expand=True, padx=16, pady=(0, 16))
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)
        table = ttk.Treeview(frame, columns=columns, show='headings', selectmode='browse', style='Employees.Treeview')
        widths = {'employee_id': 100, 'name': 165, 'age': 60, 'department': 130,
                  'designation': 145, 'email': 210, 'mobile': 120, 'salary': 105, 'joining_date': 120}
        for column in columns:
            table.heading(column, text=FIELDS[column], anchor='w', command=lambda key=column: self.sort_table(table, key))
            table.column(column, width=widths[column], minwidth=60, anchor='w')
        vertical = ctk.CTkScrollbar(frame, orientation='vertical', command=table.yview,
                                    fg_color='transparent', button_color='#C9D4E3', button_hover_color='#9DAEC5', width=13)
        horizontal = ctk.CTkScrollbar(frame, orientation='horizontal', command=table.xview,
                                      fg_color='transparent', button_color='#C9D4E3', button_hover_color='#9DAEC5', height=13)
        table.configure(yscrollcommand=vertical.set, xscrollcommand=horizontal.set)
        table.grid(row=0, column=0, sticky='nsew')
        vertical.grid(row=0, column=1, sticky='ns')
        horizontal.grid(row=1, column=0, sticky='ew')
        table.tag_configure('alternate', background='#F7F8F5')
        return table

    def sort_table(self, table, column, descending=None):
        if descending is None:
            descending = getattr(table, 'sorted_column', None) == column and not getattr(table, 'descending', False)
        def value(item):
            text = table.set(item, column)
            return float(text.replace(',', '')) if column in ('salary', 'age') else text.casefold()
        for index, item in enumerate(sorted(table.get_children(), key=value, reverse=descending)):
            table.move(item, '', index)
            table.item(item, tags=('alternate',) if index % 2 else ())
        table.sorted_column, table.descending = column, descending
        for key in table['columns']:
            suffix = ('  ↓' if descending else '  ↑') if key == column else ''
            table.heading(key, text=FIELDS[key] + suffix)

    def fill_table(self, table, records):
        table.delete(*table.get_children())
        for index, employee in enumerate(records):
            values = [f'{float(employee[key]):,.2f}' if key == 'salary' else employee[key] for key in table['columns']]
            table.insert('', 'end', iid=employee['employee_id'], values=values,
                         tags=('alternate',) if index % 2 else ())
        if getattr(table, 'sorted_column', None):
            self.sort_table(table, table.sorted_column, table.descending)

    def show_employees(self):
        self.reset_page('Employees', 'Search, filter and manage employee records')
        toolbar = ctk.CTkFrame(self.content, fg_color=WHITE, corner_radius=12, border_width=1, border_color=BORDER)
        toolbar.grid(row=1, column=0, sticky='ew', pady=(0, 14))
        toolbar.grid_columnconfigure(1, weight=1)
        ctk.CTkLabel(toolbar, text='', image=icon('search', MUTED)).grid(row=0, column=0, padx=(15, 5), pady=14)
        self.search = ctk.CTkEntry(toolbar, placeholder_text='Search employee ID or name', height=42, border_color=BORDER, fg_color=BACKGROUND, text_color=TEXT, font=(UI_FONT, 13))
        self.search.grid(row=0, column=1, sticky='ew', padx=(0, 10), pady=14)
        self.search.bind('<KeyRelease>', lambda event: self.refresh_employees())
        try:
            all_records = self.service.list_employees()
        except StorageError as exc:
            self.show_error(exc)
            return
        departments = sorted({record['department'].casefold(): record['department'] for record in all_records}.values(), key=str.casefold)
        self.department_values = {'All departments': None}
        for department in departments:
            label = department if department != ALL_DEPARTMENTS else f'{department} (department)'
            while label in self.department_values:
                label += ' (department)'
            self.department_values[label] = department
        self.department = ctk.CTkOptionMenu(toolbar, values=list(self.department_values), height=42, width=158,
                                            fg_color=PALE_BLUE, button_color='#D9E9E5', button_hover_color='#C6DCD7', text_color=NAVY, font=(UI_FONT, 12), command=lambda value: self.refresh_employees())
        self.department.grid(row=0, column=2, padx=(0, 10))
        self.action_button(toolbar, 'Reset', self.reset_filters, width=65, fg_color=WHITE, text_color=BLUE, hover_color=PALE_BLUE).grid(row=0, column=3, padx=(0, 8))
        panel = ctk.CTkFrame(self.content, fg_color=WHITE, corner_radius=6, border_width=1, border_color=BORDER)
        panel.grid(row=2, column=0, sticky='nsew')
        self.content.grid_rowconfigure(2, weight=1)
        controls = ctk.CTkFrame(panel, fg_color='transparent')
        controls.pack(fill='x', padx=16, pady=14)
        self.count_label = ctk.CTkLabel(controls, text='', text_color=TEXT, font=(UI_FONT, 15, 'bold'))
        self.count_label.pack(side='left')
        self.delete_button = self.action_button(controls, 'Delete', self.delete_selected, image=icon('delete', '#B42335', 17), fg_color='#FFF1F2', text_color='#B42335', hover_color='#FFE0E5', width=92, state='disabled')
        self.delete_button.pack(side='right')
        self.edit_button = self.action_button(controls, 'Edit', self.edit_selected, image=icon('edit', BLUE, 17), fg_color=PALE_BLUE, text_color=BLUE, hover_color='#D9E9E5', width=85, state='disabled')
        self.edit_button.pack(side='right', padx=8)
        self.view_button = self.action_button(controls, 'Details', self.view_selected, image=icon('people', BLUE, 17), fg_color=PALE_BLUE, text_color=BLUE, hover_color='#D9E9E5', width=95, state='disabled')
        self.view_button.pack(side='right')
        self.table_status = ctk.CTkLabel(panel, text='Select a row to view its details or make changes.', text_color=MUTED, font=(UI_FONT, 12))
        self.table_status.pack(side='bottom', anchor='w', padx=18, pady=(0, 14))
        self.table = self.make_table(panel, ('name', 'department', 'designation', 'employee_id', 'email', 'mobile', 'joining_date', 'age', 'salary'))
        self.table.bind('<Double-1>', lambda event: self.edit_selected() if self.table.identify_row(event.y) else None)
        self.table.bind('<<TreeviewSelect>>', self.selection_changed)
        self.table.bind('<Return>', lambda event: self.view_selected())
        self.refresh_employees()

    def focus_search(self, event=None):
        if self.page != 'Employees':
            self.show_employees()
        if hasattr(self, 'search') and self.search.winfo_exists():
            self.search.focus_set()

    def reset_filters(self):
        self.search.delete(0, 'end')
        self.department.set(ALL_DEPARTMENTS)
        self.refresh_employees()

    def selection_changed(self, event=None):
        if not self.table.winfo_exists():
            return
        selected = bool(self.table.selection())
        for button in (self.edit_button, self.delete_button, self.view_button):
            button.configure(state='normal' if selected else 'disabled')

    def view_selected(self):
        employee = self.selected_employee()
        if employee:
            EmployeeForm(self, employee, read_only=True)

    def refresh_employees(self):
        try:
            records = self.service.list_employees(self.search.get(), self.department_values[self.department.get()])
        except StorageError as exc:
            self.show_error(exc)
            return
        self.records = {record['employee_id']: record for record in records}
        self.fill_table(self.table, records)
        self.count_label.configure(text=f'{len(records)} employee' + ('' if len(records) == 1 else 's'))
        self.table_status.configure(text='No matching employees. Clear the filters or add a new employee.' if not records else 'Select a row for details. Click a column heading to sort.')
        self.selection_changed()

    def selected_employee(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showinfo('Select employee', 'Select an employee from the table first.', parent=self)
            return None
        return self.records[selection[0]]

    def open_add(self):
        EmployeeForm(self)

    def edit_selected(self):
        employee = self.selected_employee()
        if employee:
            EmployeeForm(self, employee)

    def delete_selected(self):
        employee = self.selected_employee()
        if employee and self.confirm_delete(employee):
            try:
                self.service.delete_employee(employee['employee_id'])
            except (StorageError, ValidationError) as exc:
                self.show_error(exc)
                return
            self.notice = 'Employee deleted successfully.'
            self.show_employees()

    def confirm_delete(self, employee):
        dialog = ctk.CTkToplevel(self)
        dialog.title('Delete employee')
        dialog.configure(fg_color=WHITE)
        width, height = 440, 245
        x = self.winfo_x() + (self.winfo_width() - width) // 2
        y = self.winfo_y() + (self.winfo_height() - height) // 2
        dialog.geometry(f'{width}x{height}+{x}+{y}')
        dialog.resizable(False, False)
        dialog.transient(self)
        confirmed = False

        def accept():
            nonlocal confirmed
            confirmed = True
            dialog.destroy()

        ctk.CTkLabel(dialog, text='', image=icon('delete', '#B42335', 24), fg_color='#FFF1F2', corner_radius=12, width=46, height=46).pack(anchor='w', padx=24, pady=(20, 8))
        ctk.CTkLabel(dialog, text='Delete employee?', font=(UI_FONT, 20, 'bold'), text_color=TEXT).pack(anchor='w', padx=24)
        ctk.CTkLabel(dialog, text=f"Remove {employee['name']} ({employee['employee_id']}) from the directory? This action cannot be undone.", text_color=MUTED, justify='left', wraplength=390, font=(UI_FONT, 13)).pack(anchor='w', padx=24, pady=(6, 12))
        buttons = ctk.CTkFrame(dialog, fg_color='transparent')
        buttons.pack(side='bottom', fill='x', padx=24, pady=(0, 20))
        self.action_button(buttons, 'Delete employee', accept, fg_color='#B42335', hover_color='#8D1827').pack(side='right')
        cancel = self.action_button(buttons, 'Cancel', dialog.destroy, fg_color=BACKGROUND, hover_color=PALE_BLUE, text_color=TEXT, width=95)
        cancel.pack(side='right', padx=10)
        dialog.bind('<Escape>', lambda event: dialog.destroy())
        dialog.wait_visibility()
        dialog.grab_set()
        cancel.focus_set()
        self.wait_window(dialog)
        return confirmed

    def operation_completed(self):
        if self.page == 'Dashboard':
            self.show_dashboard()
        else:
            self.show_employees()


class EmployeeForm(ctk.CTkToplevel):
    def __init__(self, app, employee=None, read_only=False):
        super().__init__(app)
        self.app = app
        self.employee = employee
        self.read_only = read_only
        self.title('Employee details' if read_only else 'Edit employee' if employee else 'Add employee')
        width, height = 710, 720
        app.update_idletasks()
        x = app.winfo_x() + max(0, (app.winfo_width() - width) // 2)
        y = app.winfo_y() + max(0, (app.winfo_height() - height) // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
        self.minsize(560, 500)
        self.configure(fg_color=BACKGROUND)
        self.transient(app)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        header = ctk.CTkFrame(self, fg_color='transparent')
        header.grid(row=0, column=0, sticky='ew', padx=24, pady=(22, 16))
        ctk.CTkLabel(header, text='', image=icon('people', BLUE, 25), fg_color=PALE_BLUE, width=50, height=50, corner_radius=12).pack(side='left', padx=(0, 14))
        labels = ctk.CTkFrame(header, fg_color='transparent')
        labels.pack(side='left')
        ctk.CTkLabel(labels, text=employee['name'] if read_only else self.title(), font=(UI_FONT, 27), text_color=NAVY).pack(anchor='w')
        ctk.CTkLabel(labels, text=role_summary(employee) if read_only else 'Complete all required employee fields.', font=(UI_FONT, 12), text_color=MUTED).pack(anchor='w')
        form = ctk.CTkScrollableFrame(self, fg_color=WHITE, corner_radius=6, border_width=1, border_color=BORDER)
        form.grid(row=1, column=0, sticky='nsew', padx=24)
        form.grid_columnconfigure((0, 1), weight=1, uniform='fields')
        self.entries = {}
        sections = [('Personal information', ('employee_id', 'name', 'age', 'mobile')),
                    ('Employment information', ('department', 'designation', 'salary', 'joining_date')),
                    ('Contact information', ('email',))]
        placeholders = {'employee_id': 'e.g. EMP-001', 'name': 'First and last name', 'age': '18–100', 'mobile': '10-digit number', 'department': 'e.g. Finance', 'designation': 'Job title', 'salary': 'e.g. 45000', 'joining_date': 'YYYY-MM-DD', 'email': 'name@example.com'}
        row = 0
        for title, keys in sections:
            ctk.CTkLabel(form, text=title, text_color=BLUE, font=(UI_FONT, 14, 'bold')).grid(row=row, column=0, columnspan=2, sticky='w', padx=14, pady=(15, 4))
            row += 1
            for index, key in enumerate(keys):
                offset, column = divmod(index, 2)
                span = 2 if len(keys) == 1 else 1
                label = FIELDS[key] + ('' if read_only else ' *')
                ctk.CTkLabel(form, text=label, text_color=TEXT, font=(UI_FONT, 12, 'bold')).grid(row=row + offset * 2, column=column, sticky='w', padx=14, pady=(6, 3))
                entry = ctk.CTkEntry(form, height=42, corner_radius=8, border_color=BORDER, fg_color=BACKGROUND, text_color=TEXT, font=(UI_FONT, 13), placeholder_text=placeholders[key])
                entry.grid(row=row + offset * 2 + 1, column=column, columnspan=span, sticky='ew', padx=14, pady=(0, 8))
                if not read_only:
                    entry.bind('<FocusIn>', lambda event, field=entry: field.configure(border_color=BLUE), add='+')
                    entry.bind('<FocusOut>', lambda event, field=entry: field.configure(border_color=BORDER), add='+')
                self.entries[key] = entry
                if employee:
                    entry.insert(0, str(employee[key]))
                elif key == 'joining_date':
                    entry.insert(0, date.today().isoformat())
                if read_only:
                    entry.configure(state='readonly')
            row += ((len(keys) + 1) // 2) * 2
        self.error = ctk.CTkLabel(self, text='', text_color='#B42335', wraplength=470, justify='left')
        self.error.grid(row=2, column=0, sticky='w', padx=24, pady=(8, 0))
        actions = ctk.CTkFrame(self, fg_color='transparent')
        actions.grid(row=3, column=0, sticky='ew', padx=24, pady=(8, 20))
        if read_only:
            app.action_button(actions, 'Edit employee', self.switch_to_edit, image=icon('edit', WHITE, 17)).pack(side='right')
        else:
            app.action_button(actions, 'Save employee', self.save, image=icon('check', WHITE, 17)).pack(side='right')
            self.bind('<Control-Return>', lambda event: self.save())
        app.action_button(actions, 'Close' if read_only else 'Cancel', self.destroy, fg_color=WHITE, hover_color=PALE_BLUE, text_color=NAVY, border_width=1, border_color=BORDER).pack(side='right', padx=10)
        self.bind('<Escape>', lambda event: self.destroy())
        self.activation_job = self.after(100, self.activate)

    def activate(self):
        self.activation_job = None
        self.grab_set()
        self.entries['employee_id'].focus_set()

    def switch_to_edit(self):
        self.destroy()
        EmployeeForm(self.app, self.employee)

    def destroy(self):
        if getattr(self, 'activation_job', None) is not None:
            self.after_cancel(self.activation_job)
            self.activation_job = None
        super().destroy()

    def save(self):
        data = {key: entry.get() for key, entry in self.entries.items()}
        try:
            if self.employee:
                self.app.service.update_employee(self.employee['employee_id'], data)
            else:
                self.app.service.add_employee(data)
        except (StorageError, ValidationError) as exc:
            self.error.configure(text=str(exc))
            return
        self.app.notice = 'Employee updated successfully.' if self.employee else 'Employee added successfully.'
        self.destroy()
        self.app.operation_completed()


if __name__ == '__main__':
    EmployeeApp().mainloop()
