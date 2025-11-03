from ._anvil_designer import Form1Template
from anvil import *
import anvil.server


class Form1(Form1Template):
  def __init__(self, **properties):
    self.init_components(**properties)

    # --- Dropdown setup ---
    self.status_dropdown.items = ["To Do", "In Progress", "Done"]
    self.status_dropdown.selected_value = "To Do"

    # --- Load assignments on startup ---
    self.refresh_assignments()

    # --- Clear text when user clicks ---
    self.assignment_title_box.set_event_handler('focus', lambda **e: self.clear_text(self.assignment_title_box))
    self.subject_box.set_event_handler('focus', lambda **e: self.clear_text(self.subject_box))
    self.notes_area.set_event_handler('focus', lambda **e: self.clear_text(self.notes_area))

  # --- Helper to clear placeholder text ---
  def clear_text(self, textbox):
    if textbox.text.strip() == textbox.placeholder:
      textbox.text = ""

  # --- Refresh assignments sorted by due date ---
  def refresh_assignments(self):
    try:
      rows = anvil.server.call('get_assignments')
      self.repeating_panel_1.items = rows
    except Exception as e:
      alert(f"Error loading assignments: {e}")

  # --- Add button logic ---
  def add_button_click(self, **event_args):
    title = self.assignment_title_box.text.strip()
    subject = self.subject_box.text.strip()
    due = self.due_date_picker.date
    notes = self.notes_area.text.strip()
    status = self.status_dropdown.selected_value

    if not (title and subject and due):
      alert("Please fill out Title, Subject, and Due Date.")
      return

    try:
      anvil.server.call('add_assignment', title, subject, due, notes, status)

      # Clear form fields
      self.assignment_title_box.text = ""
      self.subject_box.text = ""
      self.due_date_picker.date = None
      self.notes_area.text = ""
      self.status_dropdown.selected_value = "To Do"

      # Refresh the displayed list
      self.refresh_assignments()

    except Exception as e:
      alert(f"Error adding assignment: {e}")



