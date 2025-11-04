from ._anvil_designer import Form1Template
from anvil import *
import anvil.server


class Form1(Form1Template):
  def __init__(self, **properties):
    # Initialize form
    self.init_components(**properties)

    # Dropdown setup
    self.status_dropdown.items = ["To Do", "In Progress", "Done"]
    self.status_dropdown.selected_value = "To Do"

    # Load existing assignments
    self.refresh_assignments()

  def refresh_assignments(self):
    """Reload assignments from the database"""
    try:
      rows = anvil.server.call('get_assignments')
      self.repeating_panel_1.items = rows
    except Exception as e:
      alert(f"Error loading assignments: {e}")

  def add_button_click(self, **event_args):
    """Triggered when Add Assignment button is clicked"""
    title = self.assignment_title_box.text
    subject = self.subject_box.text
    due = self.due_date_picker.date
    notes = self.notes_area.text
    status = self.status_dropdown.selected_value

    if title and subject and due:
      anvil.server.call('add_assignment', title, subject, due, notes, status)

      # Clear inputs
      self.assignment_title_box.text = ''
      self.subject_box.text = ''
      self.due_date_picker.date = None
      self.notes_area.text = ''
      self.status_dropdown.selected_value = 'To Do'

      # Refresh displayed data
      self.refresh_assignments()



