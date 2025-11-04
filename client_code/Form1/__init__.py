from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
import datetime


class Form1(Form1Template):

  def __init__(self, **properties):
    self.init_components(**properties)

    # --- Placeholder text ---
    self.assignment_title_box.placeholder = "Assignment Title"
    self.subject_box.placeholder = "Subject"
    self.notes_area.placeholder = "Notes..."

    # --- Dropdown items ---
    self.status_dropdown.items = ["To Do", "In Progress", "Done"]
    self.status_dropdown.selected_value = "To Do"

    # --- Clear placeholder text when focused ---
    self.assignment_title_box.set_event_handler('focus', lambda **e: self.clear_placeholder(self.assignment_title_box))
    self.subject_box.set_event_handler('focus', lambda **e: self.clear_placeholder(self.subject_box))
    self.notes_area.set_event_handler('focus', lambda **e: self.clear_placeholder(self.notes_area))

    # --- Load data when app starts ---
    self.refresh_assignments()

  def clear_placeholder(self, textbox):
    """Clear placeholder text when user starts typing"""
    if textbox.text == textbox.placeholder:
      textbox.text = ''

  def refresh_assignments(self):
    """Reload assignments (auto-sorted by due date)"""
    try:
      assignments = anvil.server.call('get_assignments')
      # Sort by due date, with undated items last
      sorted_assignments = sorted(assignments, key=lambda a: a['due_date'] or datetime.date.max)
      self.repeating_panel_1.items = sorted_assignments
    except Exception as e:
      alert(f"Error loading assignments: {e}")

  def add_button_click(self, **event_args):
    """Called when the Add Assignment button is clicked"""
    title = self.assignment_title_box.text
    subject = self.subject_box.text
    notes = self.notes_area.text
    status = self.status_dropdown.selected_value
    due_date = self.due_date_picker.date if hasattr(self, "due_date_picker") else None

    if title and subject and due_date:
      anvil.server.call('add_assignment', title, subject, due_date, notes, status)

      # Clear fields after adding
      self.assignment_title_box.text = ''
      self.subject_box.text = ''
      self.notes_area.text = ''
      self.status_dropdown.selected_value = "To Do"
      if hasattr(self, "due_date_picker"):
        self.due_date_picker.date = None

      # Refresh the list
      self.refresh_assignments()
    else:
      alert("Please fill out Title, Subject, and Due Date before adding.")



