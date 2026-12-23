# CampusFix viva — Roman Urdu

## 1. Basic
**Project kya karta hai?** Staff aur students login kar ke campus IT complaints report
kar sakte hain. Sab logged-in users tickets dekh sakte hain, lekin edit sirf reporter
kar sakta hai.

**Django project aur app?** helpdesk_project main settings aur main URLs rakhta hai.
tickets app mein ticket ka data, forms, views aur app URLs hain.

**Virtual environment?** Project ki Python libraries ko doosray projects se separate
rakhta hai. ZIP mein .venv nahi bhejna; requirements.txt se dobara install karte hain.

## 2. Models and PostgreSQL
**Model?** Python class jo database table ka structure define karti hai.
Category mein name hai; Ticket mein title, description, priority, created_at, category
aur reporter hain.

**ForeignKey?** Aik category ke multiple tickets aur aik user ke multiple tickets
ho sakte hain. Ticket mein category_id aur reporter_id database columns hotay hain.

**PROTECT vs CASCADE?** Category ke tickets hon to PROTECT us category ko delete nahi
hony deta. Reporter user delete ho to CASCADE us ki tickets bhi delete kar deta hai.
Yeh delete rules Django ORM implement karta hai.

**auto_now_add?** Record create hotay waqt created_at automatic set karta hai.

**__str__?** Admin aur shell mein object ko readable naam deta hai.

**get_absolute_url?** reverse() se ticket_detail named URL banata hai, pk pass kar ke.
Create/update successful ho to Django isi detail page par redirect karta hai.

**Migration?** makemigrations model ki schema changes ki migration file banata hai;
migrate file ke according PostgreSQL database ki tables create/update karta hai.

**PostgreSQL kahan set hai?** helpdesk_project/settings.py mein DATABASES.
Django psycopg driver use karta hai. pgAdmin mein tickets_category,
tickets_ticket aur auth_user tables dikhana.

## 3. Views, URLs, templates
**ListView?** Multiple tickets fetch karta hai; -created_at descending (newest first).
**DetailView?** URL mein pk se aik ticket fetch karta hai.
**CreateView?** Form display aur naya ticket save karta hai.
**UpdateView?** Existing ticket edit karta hai.
**Named URL?** path ka name; templates mein url tag aur Python mein reverse use hota hai.
**base.html?** Navbar aur common layout aik jagah rakhte hain; baqi templates extend
karte hain.
**Bootstrap?** Ready CSS framework; viewport mobile screens ke liye zaroori hai.

## 4. Forms and security
**ModelForm?** Model ke fields se form automatically generate karta hai.
**clean_title?** Title strip kar ke length check karta hai; less than 5 par
ValidationError deta hai.
**form_valid?** Save se pehle form.instance.reporter = self.request.user set karta hai.
User reporter choose nahi kar sakta.
**LoginRequiredMixin?** Anonymous user ko login page par redirect karta hai.
**UserPassesTestMixin?** test_func() check karta hai ke current user hi ticket reporter
hai. Other logged-in user ko 403 milta hai; sirf Edit link hide karna enough nahi.
**CSRF token?** POST forms ko cross-site request forgery se protect karta hai.
**Logout POST kyun?** Logout state change karta hai, is liye CSRF-protected POST form hai.

## 5. ORM and Git
**High priority query?** Ticket.objects.filter(priority="High")
**Category count?** Ticket.objects.filter(category__name="Network").count()
Double underscore related model field access karta hai.

**Git?** Version control, commits changes ki history save karte hain.
git log --oneline se 4 task commits dekho. .gitignore virtual env, cache aur
SQLite file track nahi karta. requirements.txt pip freeze se dependencies list karta hai.

## Practical sequence
1. PostgreSQL aur Django run karna practice karo.
2. Admin mein categories/users/tickets show karo.
3. Staff1 login, list/detail, short title validation, new ticket, edit.
4. Student1 login, same ticket detail mein Edit nahi; direct edit URL par 403.
5. pgAdmin mein tables aur queries show karo.
6. Git log aur models.py, views.py, forms.py explain karo.
