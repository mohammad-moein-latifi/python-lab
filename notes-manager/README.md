
<!-- 🌐 Language Switcher -->
<p align="center">
  <a href="#english">English</a>
  &nbsp; | &nbsp;
  <a href="#persian">فارسی</a>
</p>

---

<a id="english"></a>

# 📝 Notes Manager

A simple command-line note management application built with Python. It allows users to create, view, and edit personal notes stored as individual `.txt` files.

## ✨ Features

- Create and save new notes as `.txt` files.
- View a list of previously saved notes.
- Read the content of existing notes.
- Edit and update saved notes.
- Support multiline note content.
- Support UTF-8 encoding for Persian and English text.
- Validate note titles and prevent duplicate filenames.
- Handle invalid user input.
- Manage common file system errors and exceptions.
- Automatically create the notes directory if it does not exist.

## 🔄 How It Works

Each note is stored in a separate text file inside the `notes` directory.

- **Create:** Creates a new text file using the specified note title.
- **View:** Displays saved notes and allows users to read their content.
- **Edit:** Opens an existing note and replaces its content with updated text.
- **Storage:** Uses UTF-8 encoding to support multilingual content.

To finish entering a note, type `END` on a separate line.

## 🎮 How to Use

1. Run the program.
2. Choose one of the following operations:

   - `1`: Create a new note.
   - `2`: View saved notes.
   - `3`: Edit an existing note.
   - `4`: Exit the application.

3. Enter the requested information.
4. Type your note content.
5. Enter `END` on a separate line to finish writing.
6. View or edit your saved notes whenever needed.

## 📂 Project Structure

```text
notes-manager/
│
├── notes/
│   └── .gitkeep
│
├── main.py
└── README.md
```

Each note is saved as an individual `.txt` file inside the `notes` directory.

## ⚙️ Requirements

- Python 3
- No external packages required.

## ▶️ Run

From the project directory, execute:

```bash
py main.py
```

### Git Bash on Windows

If interactive input does not work when running the program directly in Git Bash, use:

```bash
winpty py main.py
```

In PowerShell or Command Prompt, use:

```powershell
py main.py
```

---

<a id="persian"></a>

# 📝 مدیریت یادداشت‌ها | Notes Manager

یک برنامه ساده مدیریت یادداشت در محیط خط فرمان که با Python پیاده‌سازی شده است. این برنامه به کاربران امکان می‌دهد یادداشت‌های شخصی خود را ایجاد، مشاهده و ویرایش کنند. هر یادداشت به‌صورت یک فایل متنی مستقل با پسوند `.txt` ذخیره می‌شود.

## ✨ امکانات

- ایجاد و ذخیره یادداشت‌های جدید در فایل‌های متنی.
- مشاهده فهرست یادداشت‌های ذخیره‌شده.
- مشاهده محتوای یادداشت‌های قبلی.
- ویرایش و به‌روزرسانی یادداشت‌های موجود.
- پشتیبانی از ثبت متن چندخطی.
- پشتیبانی از متن فارسی و انگلیسی با کدگذاری UTF-8.
- اعتبارسنجی عنوان یادداشت‌ها.
- جلوگیری از ایجاد فایل‌های هم‌نام.
- مدیریت ورودی‌های نامعتبر.
- مدیریت خطاها و استثناهای متداول فایل و سیستم‌عامل.
- ایجاد خودکار پوشه ذخیره‌سازی یادداشت‌ها در صورت نبود آن.

## 🔄 نحوه عملکرد

هر یادداشت در قالب یک فایل متنی مستقل داخل پوشه `notes` ذخیره می‌شود.

- **Create (ایجاد):** با دریافت عنوان، یک فایل متنی جدید ایجاد می‌کند.
- **View (مشاهده):** فهرست یادداشت‌ها را نمایش داده و امکان مشاهده محتوای آن‌ها را فراهم می‌کند.
- **Edit (ویرایش):** محتوای یادداشت انتخاب‌شده را دریافت کرده و با متن جدید جایگزین می‌کند.
- **Storage (ذخیره‌سازی):** از UTF-8 برای پشتیبانی از محتوای فارسی و انگلیسی استفاده می‌کند.

برای پایان وارد کردن محتوای یادداشت، عبارت `END` را در یک خط جداگانه وارد کنید.

## 🎮 نحوه استفاده

۱. برنامه را اجرا کنید.

۲. یکی از عملیات زیر را انتخاب کنید:

- `1`: ایجاد یادداشت جدید.
- `2`: مشاهده یادداشت‌های ذخیره‌شده.
- `3`: ویرایش یادداشت موجود.
- `4`: خروج از برنامه.

۳. اطلاعات درخواستی را وارد کنید.

۴. محتوای یادداشت خود را بنویسید.

۵. برای پایان نوشتن، عبارت `END` را در یک خط جداگانه وارد کنید.

۶. در هر زمان می‌توانید یادداشت‌های ذخیره‌شده را مشاهده یا ویرایش کنید.

## 📂 ساختار پروژه

```text
notes-manager/
│
├── notes/
│   └── .gitkeep
│
├── main.py
└── README.md
```

هر یادداشت به‌صورت یک فایل مستقل با پسوند `.txt` در پوشه `notes` ذخیره می‌شود.

## ⚙️ پیش‌نیازها

- Python 3
- بدون نیاز به نصب کتابخانه خارجی.

## ▶️ اجرا

در پوشه پروژه دستور زیر را اجرا کنید:

```bash
py main.py
```

### اجرای برنامه در Git Bash ویندوز

اگر ورودی تعاملی هنگام اجرای مستقیم برنامه در Git Bash کار نکرد، از دستور زیر استفاده کنید:

```bash
winpty py main.py
```

در PowerShell یا Command Prompt نیز می‌توانید از دستور زیر استفاده کنید:

```powershell
py main.py
```
