from ._anvil_designer import AssignmentRowTemplate
from anvil import *
import anvil.server
import datetime

class AssignmentRow(AssignmentRowTemplate):

  def __init__(self, **properties):
    self.init_components(**properties)
    self.update_display()

  def update_display(self):
    """Update display for each assignment."""
    item = self.item
    if not item:
      return

    self.title_label.text = item['title']
    self.subject_label.text = item['subject']
    self.notes_label.text = item['notes'] or ""
    self.status_label.text = item['status']

    due_date = item['due_date']
    if due_date:
      days_left = (due_date - datetime.date.today()).days
      formatted_date = due_date.strftime('%d/%m/%Y')  # Australian format

      if days_left < 0:
        self.due_date_label.text = f"Overdue by {abs(days_left)} days ({formatted_date})"
        self.due_date_label.foreground = "#D9534F"
      elif days_left == 0:
        self.due_date_label.text = f"Due today ({formatted_date})"
        self.due_date_label.foreground = "#F0AD4E"
      else:
        self.due_date_label.text = f"Due in {days_left} days ({formatted_date})"
        self.due_date_label.foreground = "#5CB85C"
    else:
      self.due_date_label.text = "No due date"
      self.due_date_label.foreground = "gray"

    # Colour-coded status
    status = item['status']
    if status == "Done":
      self.status_label.background = "#C8E6C9"  # green
    elif status == "In Progress":
      self.status_label.background = "#FFF9C4"  # yellow
    elif status == "Not Started":
      self.status_label.background = "#E0E0E0"  # grey

  def delete_button_click(self, **event_args):
    """Delete assignment."""
    if confirm(f"Delete '{self.item['title']}'?"):
      anvil.server.call('delete_assignment', self.item)
      get_open_form().refresh_assignments()




