import anvil.server
import anvil.tables as tables
from anvil.tables import app_tables

@anvil.server.callable
def get_assignments():
  """Return all assignments sorted by due date."""
  return app_tables.assignments.search(tables.order_by('due_date', ascending=True))

@anvil.server.callable
def add_assignment(title, subject, due_date, notes, status):
  """Add a new assignment."""
  app_tables.assignments.add_row(
    title=title,
    subject=subject,
    due_date=due_date,
    notes=notes,
    status=status
  )
  print(f"Assignment added: {title}")

@anvil.server.callable
def delete_assignment(row):
  """Delete a given assignment row."""
  row.delete()









