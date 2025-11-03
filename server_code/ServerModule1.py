import anvil.server
from anvil.tables import app_tables
import anvil.tables as tables

@anvil.server.callable
def add_assignment(title, subject, due_date, notes, status):
  """Add a new assignment"""
  app_tables.assignments.add_row(
    title=title,
    subject=subject,
    due_date=due_date,
    notes=notes,
    status=status
  )
  return True

@anvil.server.callable
def get_assignments():
  """Return all assignments sorted by due date"""
  return app_tables.assignments.search(tables.order_by("due_date"))

@anvil.server.callable
def delete_assignment(row_id):
  """Delete assignment by ID"""
  row = app_tables.assignments.get_by_id(row_id)
  if row:
    row.delete()
    return True
  else:
    raise Exception("Assignment not found.")


