{
    "name": "School Student",
    "version": "20.0.1.0.0",
    "summary": "Simple student records",
    "category": "Education",
    "author": "Aishwarya",
    "depends": ["base", "mail","sale"],
    "data": [
        "security/ir.access.csv",
        "views/student_views.xml",
        "views/school_assignment.xml",
        "views/sale_info.xml",
    ],
    "installable": True,
    "application": True,
    "license": "LGPL-3",
}
