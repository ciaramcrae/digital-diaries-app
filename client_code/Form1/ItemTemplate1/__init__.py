from ._anvil_designer import ItemTemplate1Template
from anvil import *
import anvil.server
import datetime


class ItemTemplate1(ItemTemplate1Template):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.display_assignment()

  def display_assignment(self):
    """Display each assignment"""
    row = self.item
    if not row:
      return

    self.title_label.text = f"Title: {row['title']}"
    self.subject_label.text = f"Subject: {row['subject']}"
    self.notes_label.text = f"Notes: {row['notes']}"
    self.status_label.text = f"Status: {row['status']}"

    # Handle due date formatting
    due_date = row['due_date']
    if isinstance(due_date, datetime.date):
      days_left = (due_date - datetime.date.today()).days
      if days_left < 0:
        self.due_label.text = f"Overdue by {abs(days_left)} days"
      else:
        self.due_label.text = f"Due in {days_left} days ({due_date})"
    else:
      self.due_label.text = "No due date"

  def delete_button_click(self, **event_args):
    """Delete assignment"""
    if confirm("Delete this assignment?"):
      try:
        anvil.server.call('delete_assignment', self.item.get_id())
        get_open_form().refresh_assignments()
      except Exception as e:
        alert(f"Error deleting assignment: {e}")

