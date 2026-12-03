<!-- 🌐 Language Switcher -->
<p align="center">
  <a href="#english">English</a>
  &nbsp; | &nbsp;
  <a href="#persian">فارسی</a>
</p>

---

<a id="english"></a>

# 📋 Log Analyzer

A command-line log management and analysis tool built with Python. It stores structured log entries in a `.log` file, validates their format, and provides basic log statistics and error reporting.

## ✨ Features

- Add new log entries to the main `app.log` file.
- Read and display logs from one file or two separate files.
- Edit an existing log entry by its line number.
- Count `ERROR`, `INFO`, `WARNING`, and `DEBUG` entries for a selected date.
- Find the date or dates with the highest number of `ERROR` entries.
- Export all valid `ERROR` entries to `ERROR.log`.
- Validate every log line and report all detected errors with their line numbers.
- Handle common file, permission, encoding, and input errors.
- Create `app.log` with sample records on the first run.

## 🔄 Log Format

Each log entry uses the following format:

```text
YYYY-MM-DD HH:MM:SS TYPE MESSAGE
```

Example:

```text
2026-12-03 12:00:00 INFO Application is running
2026-12-03 12:05:10 WARNING Disk space is getting low
2026-12-03 12:10:25 ERROR Database connection failed
2026-12-03 12:11:00 DEBUG Retrying database connection
```

Supported log types:

- `ERROR`
- `INFO`
- `WARNING`
- `DEBUG`

Dates must use the exact `YYYY-MM-DD` format and times must use the exact `HH:MM:SS` format. Messages may contain spaces.

## 🔍 How It Works

1. At startup, you can enter the main log file path or press Enter to use `app.log`. If the file does not exist, the application creates it with sample entries.
2. The menu lets you add, read, edit, and analyze log records.
3. Before processing a file, the application checks each non-empty line.
4. Invalid lines are reported with their exact line numbers and validation errors. Valid records can still be displayed and analyzed.
5. Operations that rewrite the main file, such as editing, are stopped when invalid lines exist to avoid accidentally discarding malformed data.
6. Error export writes valid `ERROR` records to `ERROR.log`.

## 🎮 How to Use

1. Run the program.
2. Select an operation from the menu.
3. Follow the prompts. Dates, times, and log types are validated before a new record is written.
4. For the two-file option, provide the paths to both `.log` files.

Menu options:

| Option | Action |
|---|---|
| `1` | Add a new log |
| `2` | Read the main log file |
| `3` | Read two log files |
| `4` | Edit a log entry by line number |
| `5` | Count log types on a selected date |
| `6` | Find the date with the most errors |
| `7` | Export errors to `ERROR.log` |
| `0` | Exit |

## ⚠️ Validation and Error Handling

The application checks:

- Invalid or impossible calendar dates.
- Incorrect date and time formats.
- Invalid log types.
- Missing log fields and empty lines.
- Missing files, directory paths, and permission errors.
- File encoding and other operating-system errors.
- Invalid menu choices and numeric input.

When a file contains multiple malformed lines, all detected line errors are reported in one pass.

## ⚙️ Requirements

- Python 3
- No external packages required.

## ▶️ Run

From the project directory:

```bash
py main.py
```

### Git Bash on Windows

If interactive input does not work when running the program directly in Git Bash:

```bash
winpty py main.py
```

In PowerShell or Command Prompt:

```powershell
py main.py
```

---

<a id="persian"></a>

# 📋 تحلیل‌گر لاگ | Log Analyzer

یک ابزار مدیریت و تحلیل لاگ در محیط خط فرمان که با Python پیاده‌سازی شده است. این برنامه رکوردهای ساختاریافته را در فایل `.log` ذخیره می‌کند، قالب آن‌ها را اعتبارسنجی می‌کند و امکاناتی برای آمارگیری و گزارش خطاها ارائه می‌دهد.

## ✨ امکانات

- افزودن لاگ جدید به فایل اصلی `app.log`.
- خواندن و نمایش لاگ‌های یک یا دو فایل مجزا.
- ویرایش یک رکورد مشخص بر اساس شماره خط.
- شمارش لاگ‌های `ERROR`، `INFO`، `WARNING` و `DEBUG` در تاریخ انتخاب‌شده.
- شناسایی روز یا روزهایی که بیشترین تعداد لاگ `ERROR` را دارند.
- استخراج تمام رکوردهای معتبر `ERROR` در فایل `ERROR.log`.
- اعتبارسنجی تمام خطوط و گزارش خطاها همراه با شماره دقیق خط.
- مدیریت خطاهای رایج فایل، دسترسی، کدگذاری و ورودی.
- ایجاد فایل `app.log` همراه با رکوردهای نمونه در اولین اجرا.

## 🔄 قالب لاگ

هر رکورد لاگ از قالب زیر پیروی می‌کند:

```text
YYYY-MM-DD HH:MM:SS TYPE MESSAGE
```

نمونه:

```text
2026-12-03 12:00:00 INFO Application is running
2026-12-03 12:05:10 WARNING Disk space is getting low
2026-12-03 12:10:25 ERROR Database connection failed
2026-12-03 12:11:00 DEBUG Retrying database connection
```

انواع مجاز لاگ:

- `ERROR`
- `INFO`
- `WARNING`
- `DEBUG`

تاریخ باید دقیقاً با قالب `YYYY-MM-DD` و ساعت با قالب `HH:MM:SS` وارد شود. متن پیام می‌تواند شامل فاصله باشد.

## 🔍 نحوه عملکرد

۱. هنگام شروع، می‌توانید مسیر فایل اصلی لاگ را وارد کنید یا برای استفاده از `app.log` کلید Enter را بزنید. اگر فایل وجود نداشته باشد، برنامه آن را همراه با چند رکورد نمونه ایجاد می‌کند.

۲. از طریق منو می‌توانید رکوردها را اضافه، مشاهده، ویرایش و تحلیل کنید.

۳. پیش از پردازش فایل، تمام خطوط غیرخالی آن بررسی می‌شوند.

۴. خطوط نامعتبر همراه با شماره دقیق خط و دلیل خطا گزارش می‌شوند. رکوردهای معتبر همچنان قابل نمایش و تحلیل هستند.

۵. عملیات بازنویسی فایل اصلی، مانند ویرایش، در صورت وجود خطوط نامعتبر متوقف می‌شود تا اطلاعات معیوب به‌صورت ناخواسته حذف نشوند.

۶. خروجی خطاها شامل رکوردهای معتبر `ERROR` است و در فایل `ERROR.log` ذخیره می‌شود.

## 🎮 نحوه استفاده

۱. برنامه را اجرا کنید.

۲. یکی از عملیات موجود در منو را انتخاب کنید.

۳. اطلاعات درخواستی را وارد کنید. تاریخ، ساعت و نوع لاگ پیش از ذخیره اعتبارسنجی می‌شوند.

۴. برای قابلیت خواندن دو فایل، مسیر هر دو فایل `.log` را وارد کنید.

گزینه‌های منو:

| گزینه | عملکرد |
|---|---|
| `1` | افزودن لاگ جدید |
| `2` | خواندن فایل اصلی لاگ |
| `3` | خواندن دو فایل لاگ |
| `4` | ویرایش لاگ بر اساس شماره خط |
| `5` | شمارش انواع لاگ در تاریخ مشخص |
| `6` | شناسایی روز دارای بیشترین خطا |
| `7` | استخراج خطاها در `ERROR.log` |
| `0` | خروج |

## ⚠️ اعتبارسنجی و مدیریت خطا

برنامه موارد زیر را بررسی می‌کند:

- تاریخ نامعتبر یا غیرواقعی.
- قالب اشتباه تاریخ و ساعت.
- نوع لاگ غیرمجاز.
- فیلدهای ناقص و خطوط خالی.
- فایل پیدا نشده، مسیر پوشه و خطای دسترسی.
- خطاهای کدگذاری فایل و سایر خطاهای سیستم‌عامل.
- انتخاب نامعتبر منو و ورودی عددی نامعتبر.

در صورت وجود چند خط نامعتبر، تمام خطاهای شناسایی‌شده در یک مرحله گزارش می‌شوند.

## ⚙️ پیش‌نیازها

- Python 3
- بدون نیاز به نصب کتابخانه خارجی.

## ▶️ اجرا

در پوشه پروژه دستور زیر را اجرا کنید:

```bash
py main.py
```

### اجرای برنامه در Git Bash ویندوز

اگر ورودی تعاملی هنگام اجرای مستقیم برنامه در Git Bash کار نکرد:

```bash
winpty py main.py
```

در PowerShell یا Command Prompt:

```powershell
py main.py
```
