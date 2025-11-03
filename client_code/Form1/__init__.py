from ._anvil_designer import Form1Template
from anvil import *
import anvil.server


class Form1(Form1Template):
  def __init__(self, **properties):
    # Initialize components and load assignments
    self.init_components(**properties)

    # Dropdown setup
    self.status_dropdown.items = ["To Do", "In Progress", "Done"]
    self.status_dropdown.selected_value = "To Do"

    # Load existing assignments when app starts
    self.refresh_assignments()

  def refresh_assignments(self):
    """Reload all assignments from the database"""
    try:
      rows = anvil.server.call('get_assignments')
      self.repeating_panel_1.items = rows
    except Exception as e:
      alert(f"Error loading assignments: {e}")

  def add_button_click(self, **event_args):
    """Triggered when Add Assignment button is clicked"""
    title = self.assignment_title_box.text.strip()
    subject = self.subject_box.text.strip()
    due = self.due_date_picker.date
    notes = self.notes_area.text.strip()
    status = self.status_dropdown.selected_value

    # Validation
    if not (title and subject and due):
      alert("Please fill Title, Subject, and Due Date.")
      return

    # Add assignment to the database
    try:
      anvil.server.call('add_assignment', title, subject, due, notes, status)
      print("Assignment added successfully!")

      # Clear form fields
      self.assignment_title_box.text = ""
      self.subject_box.text = ""
      self.due_date_picker.date = None
      self.notes_area.text = ""
      self.status_dropdown.selected_value = "To Do"

      # Refresh the list to display new data
      self.refresh_assignments()

    except Exception as e:
      alert(f"Error adding assignment: {e}")



