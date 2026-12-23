# CampusFix — University IT Helpdesk
CS3633 Web Programming | Student ID: F24-BSAI-A-0026

Django generic class-based views, PostgreSQL and Bootstrap 5. The project is
named `helpdesk_project` and the app is `tickets`.

## 1. Set up PostgreSQL on Windows
1. Install Python 3.12, Git, PostgreSQL (with pgAdmin 4) and VS Code if not already installed.
2. Open pgAdmin, connect to your local PostgreSQL server using your existing
   postgres password. Right-click **Databases > Create > Database**.
   Name it `campusfix`, owner `postgres`, then Save. Do not recreate an existing database.
3. Extract this ZIP. Open the extracted `F24_BSAI_A_0026_Finalterm` folder in VS Code
   (the folder containing manage.py). Open Terminal > New Terminal (PowerShell).
4. Run these commands from that folder, one at a time:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:PGDATABASE = "campusfix"
$env:PGUSER = "postgres"
$env:PGPASSWORD = "YOUR_POSTGRES_PASSWORD"
$env:PGHOST = "127.0.0.1"
$env:PGPORT = "5432"
.\.venv\Scripts\python.exe manage.py makemigrations
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Replace YOUR_POSTGRES_PASSWORD with the password you chose when installing
PostgreSQL, not your Django admin password. If your port differs, change PGPORT.
Choose your Django superuser username, email and password during createsuperuser.
The settings use PostgreSQL by default. No need to activate the virtual
environment: the commands use its Python directly.

Open http://127.0.0.1:8000/ in Chrome. Open http://127.0.0.1:8000/admin/
to sign in as your administrator. Keep the terminal running.

If runserver is stopped, restart it from the same terminal. In a new terminal,
set the five PG environment variables again first.

## 2. Add required demo data using Django admin (paper's requested method)
At /admin/:
- **Users > Add**: create two normal users: `staff1` and `student1`. Give each
  the password `CampusFix-demo-2026!` for local testing. Do not select staff or
  superuser permissions for either.
- **Categories > Add**: create `Network` and `Hardware`.
- **Tickets > Add**: create the three entries below. Choose the reporter from
  the user dropdown. Save each row.

| Title | Description | Priority | Category | Reporter |
|---|---|---|---|---|
| Slow Wi-Fi in Lab 2 | The Wi-Fi disconnects frequently during lab sessions. | High | Network | student1 |
| Projector not displaying | The classroom projector does not show the connected laptop screen. | Medium | Hardware | staff1 |
| Keyboard key stuck | A keyboard in the computer lab has a stuck Enter key. | Low | Hardware | student1 |

Alternatively, for quick local practice only, run the included repeatable
`seed_demo` command in a second PowerShell terminal (set PG variables first).
It creates missing demo users, categories and tickets; do not use both methods
on an empty database. The paper specifically asks for the admin method.

```powershell
.\.venv\Scripts\python.exe manage.py seed_demo
```

## 3. Demonstrate in Chrome
- Sign out of the admin if necessary. Open http://127.0.0.1:8000/accounts/login/.
- Log in as staff1 (or student1), with the password set in admin.
- Home shows all tickets newest first. Click a title for details.
- Click + New Ticket, enter a 3-character title and press Save: validation appears.
- Enter a valid title, description, priority and category; Save. The reporter
  is assigned automatically from the logged-in account.
- Open a ticket reported by that account; click Edit and Save.
- Log out and sign in as the other account. Open the same detail: no Edit link.
  Visit the same ticket URL with /edit/ appended: Django returns HTTP 403.
- Log out; visiting / or any ticket page redirects to login.
- In the administrator site, open Tickets to see title, priority, category,
  reporter and created date columns.

## 4. Database tables in pgAdmin
Expand Servers > your server > Databases > campusfix > Schemas > public > Tables.
Refresh Tables after migration. Right-click `tickets_category`, `tickets_ticket`,
or `auth_user` > View/Edit Data > All Rows. In Query Tool, run the SELECT
statements in `Database/show_tables.sql`. The included verified output is
from a separate temporary PostgreSQL test database; your local data and dates
will depend on the records you create.

## 5. ORM and Git
Open a fresh terminal and set the PG environment variables again:
```powershell
.\.venv\Scripts\python.exe manage.py shell
```
Copy the lines from `queries.txt` into the shell. With the sample data, high
priority returns Slow Wi-Fi in Lab 2 and the Network count is 1.
Use exit() to leave the shell.

```powershell
git log --oneline
git status
.\.venv\Scripts\python.exe manage.py test
```
Four task commits are included inside the ZIP's .git directory. The test
command needs database creation permission (the local postgres role has it).
The paper requires .venv excluded from the submitted ZIP.

## File locations
- helpdesk_project/settings.py — database, app registration, template directory, login/logout redirects
- helpdesk_project/urls.py — admin, built-in authentication, app URLs
- tickets/models.py — Category and Ticket fields / relationships
- tickets/admin.py — admin model registrations and columns
- tickets/forms.py — ModelForm and title validation
- tickets/views.py — ListView, DetailView, CreateView, UpdateView, access checks
- tickets/urls.py — named ticket paths
- tickets/migrations/0001_initial.py — database schema migration
- templates/ — base, list, detail, form, login and 403 pages
- static/campusfix.css — responsive frontend styles (also works if Bootstrap CDN is offline)
- Database/ — read-only SELECT queries and verified PostgreSQL output
- Prompt_Engineering/ — English summary of requested AI assistance
- VIVA_GUIDE.md — Roman Urdu preparation
- tickets/tests.py — automated functional tests

For a local fallback ONLY when PostgreSQL isn't available, set
`$env:CAMPUSFIX_SQLITE = "1"` and migrate/seed with SQLite. Remove that variable
(`Remove-Item Env:CAMPUSFIX_SQLITE`) before the PostgreSQL demonstration.
This development project is not configured for public production hosting.
