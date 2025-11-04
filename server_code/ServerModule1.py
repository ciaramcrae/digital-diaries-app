import anvil.server
from anvil.tables import app_tables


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
  print("Assignment added successfully!")


@anvil.server.callable
def get_assignments():
  """Return all assignments"""
  rows = app_tables.assignments.search()
  return list(rows)


@anvil.server.callable
def delete_assignment(row):
  """Delete an assignment row"""
  row.delete()





