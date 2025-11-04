from ._anvil_designer import Form1Template
from anvil import *
import anvil.server

class Form1(Form1Template):

  def __init__(self, **properties):
    self.init_components(**properties)

    # Placeholders
    self.assignment_title_box.placeholder = "Assignment Title"
    self.subject_box.placeholder = "Subject"
    self.notes_area.placeholder = "Notes..."

    # Dropdown setup
    self.status_dropdown.items = ["Not Started", "In Progress", "Done"]
    self.status_dropdown.selected_value = "Not Started"

    # Load assignments
    self.refresh_assignments()

  def refresh_assignments(self):
    """Refresh the list of assignments."""
    try:
      self.repeating_panel_1.items = anvil.server.call('get_assignments')
    except Exception as e:
      alert(f"Error loading assignments: {e}")

  def add_button_click(self, **event_args):
    """Triggered when Add Assignment button is clicked."""
    title = self.assignment_title_box.text
    subject = self.subject_box.text
    notes = self.notes_area.text
    due_date = self.due_date_picker.date
    status = self.status_dropdown.selected_value

    if not (title and subject and due_date):
      alert("Please fill out title, subject, and due date.")
      return

    anvil.server.call('add_assignment', title, subject, due_date, notes, status)

    # Success message
    Notification(f" Assignment '{title}' added successfully!", 
                 style='success', timeout=2).show()

    # Clear fields
    self.assignment_title_box.text = ""
    self.subject_box.text = ""
    self.notes_area.text = ""
    self.due_date_picker.date = None
    self.status_dropdown.selected_value = "Not Started"

    # Reload table
    self.refresh_assignments()




