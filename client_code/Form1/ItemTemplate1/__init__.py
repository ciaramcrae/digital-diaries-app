from ._anvil_designer import ItemTemplate1Template
from anvil import *
import anvil.server
import datetime

class ItemTemplate1(ItemTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.display_assignment()

  def display_assignment(self):
    """Display each assignment row"""
    row = self.item
    if not row:
      return

    # Get fields safely
    title = getattr(row, 'title', '(no title)')
    subject = getattr(row, 'subject', '(no subject)')
    notes = getattr(row, 'notes', '(no notes)')
    status = getattr(row, 'status', 'To Do')
    due_date = getattr(row, 'due_date', None)

    # Show text in labels
    self.title_label.text = f"Title: {title}"
    self.subject_label.text = f"Subject: {subject}"
    self.notes_label.text = f"Notes: {notes}"
    self.status_label.text = f"Status: {status}"

    # Format due date and colour-code
    if isinstance(due_date, datetime.date):
      days_left = (due_date - datetime.date.today()).days
      if days_left < 0:
        self.due_label.foreground = "red"
        self.due_label.text = f"Overdue ({abs(days_left)} days ago)"
      elif days_left == 0:
        self.due_label.foreground = "orange"
        self.due_label.text = "Due today"
      else:
        self.due_label.foreground = "green"
        self.due_label.text = f"Due in {days_left} days ({due_date})"
    else:
      self.due_label.text = "No due date"

    # Colour-code the status
    if status == "Done":
      self.status_label.foreground = "green"
    elif status == "In Progress":
      self.status_label.foreground = "orange"
    else:
      self.status_label.foreground = "grey"

  def delete_button_click(self, **event_args):
    """Delete this assignment"""
    if confirm("Are you sure you want to delete this assignment?"):
      try:
        anvil.server.call('delete_assignment', self.item.get_id())
        get_open_form().refresh_assignments()
      except Exception as e:
        alert(f"Error deleting assignment: {e}")


