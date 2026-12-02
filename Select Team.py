import pyodbc
test = pyodbc.connect(
    'DRIVER = {ODBF Drover 18 for SQL Sever};'
    'SERVER=localhost;'
    'DATABASE = PremTeams;'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
)

curser = conn.cursor
print("Hello")