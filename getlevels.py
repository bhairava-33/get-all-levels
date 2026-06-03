from Autodesk.Revit.DB import *
from Autodesk.Revit.UI import TaskDialog

doc = __revit__.ActiveUIDocument.Document

levels = FilteredElementCollector(doc).OfClass(Level).ToElements()

names = "\n".join([lvl.Name for lvl in levels])

TaskDialog.Show("LEVELS IN PROJECT", names)
