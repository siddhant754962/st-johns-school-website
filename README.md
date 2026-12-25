# St. John's School Website

A responsive school website and content-management platform for **St. John's School, Barachakia**. The project combines a public-facing website, a Django administration panel, persistent cloud media storage, email-based administrator password recovery, and an AI-powered voice and text receptionist.

\<p align="center">   \<strong>Live Website:\</strong>\<br>   [https://st-johns-school-website.onrender.com/](https://st-johns-school-website.onrender.com/)   \<br>   \<strong>Source Code:\</strong>\<br>   [https://github.com/siddhant754962/st-johns-school-website](https://github.com/siddhant754962/st-johns-school-website) \</p>

---

## Table of Contents

1. Project at a Glance
2. Main Website
3. Django Admin Panel
4. Administrator Authentication and Password Recovery
5. AI Voice Receptionist and Text Chat
6. Technology Stack
7. Application Architecture
8. Database and Data Management
9. Media and Static File Management
10. Local Development Setup
11. Environment Variables
12. How to Use the Admin Panel
13. Deployment on Render
14. Git and Update Workflow
15. Security Notes
16. Troubleshooting
17. Current Status and Future Improvements
18. Developer

---

## 1. Project at a Glance

The St. John's School Website provides students, parents, guardians, teachers, and visitors with a central platform for school information and updates.

The system has four main areas:

| Area               | Description                                                  |
| ------------------ | ------------------------------------------------------------ |
| Public Website     | Responsive website for school information and announcements. |
| Django Admin Panel | Protected backend for managing website content.              |
| Infrastructure     | PostgreSQL, Cloudinary, and Render hosting.                  |
| AI Receptionist    | ElevenLabs-powered voice and text conversational experience. |

### Main Project Links

- Public Website: [https://st-johns-school-website.onrender.com/](https://st-johns-school-website.onrender.com/)
- Admin Login: [https://st-johns-school-website.onrender.com/admin/](https://st-johns-school-website.onrender.com/admin/)
- GitHub: [https://github.com/siddhant754962/st-johns-school-website](https://github.com/siddhant754962/st-johns-school-website)

---

## 2. Main Website

The public website presents school information through a responsive interface designed for desktop and mobile devices.

### 2.1 Homepage and School Identity

The homepage includes:

- School name and branding.
- Hero/banner section.
- "Building Bright Futures Through Quality Education."
- "Excellence in Education Since 2007."
- School introduction and information.
- Navigation to admissions, gallery, notices, and contact sections.

Separate desktop and mobile banner assets support responsive presentation.

### 2.2 Notices and Announcements

The notices section communicates important school updates.

Workflow:

1. Administrator logs into Django Admin.
2. Opens the Notices section.
3. Creates or edits a notice.
4. Uploads an image or PDF if required.
5. Saves the record.
6. The public website displays the available notice information.

### 2.3 Admissions

The admissions section allows visitors to submit admission enquiries.

- Visitors can access the admission enquiry page.
- The form collects applicant information.
- Enquiries are stored in the Django database.
- Authorized administrators can review submitted enquiries.

Submitting an enquiry does not automatically confirm admission.

### 2.4 Gallery

The gallery displays approved school photographs.

- Administrators manage gallery entries.
- Images are uploaded through Django Admin.
- Uploaded images are stored using Cloudinary.
- The public gallery displays saved images.

### 2.5 Contact and Footer

The website provides school communication information through its contact and footer sections, including available phone, email, and social media links.

### 2.6 Responsive Experience

The frontend uses HTML, CSS, and JavaScript to support different screen sizes.

The website is designed to provide a consistent experience on desktop and mobile devices.

---

## 3. Django Admin Panel

The Django administration panel is the content-management backend of the website.

**Admin URL:** [https://st-johns-school-website.onrender.com/admin/](https://st-johns-school-website.onrender.com/admin/)

### 3.1 Administrator Login

- Username and password authentication.
- Protected Django Admin access.
- Custom administrator login page.
- Forgot Password functionality.
- Django authentication and session management.

### 3.2 Content Management

| Application | Administrative Function                               |
| ----------- | ----------------------------------------------------- |
| Core        | Manage school notices and announcements.              |
| Gallery     | Manage school photographs and gallery entries.        |
| Admissions  | Review admission enquiries.                           |
| Contact     | Manage contact-related records.                       |
| Accounts    | View registered account and recovery-related records. |

The actual fields and permissions are defined in the Django models and admin configuration.

### 3.3 Publishing a Notice

1. Log in to `/admin/`.
2. Open the Notices section.
3. Add a new notice.
4. Enter the title and description.
5. Upload an image or PDF if required.
6. Save the record.
7. Verify the notice on the public website.

### 3.4 Updating Gallery Content

1. Open the Gallery section.
2. Add or edit a gallery record.
3. Upload the image.
4. Save the record.
5. Verify the public gallery.

### 3.5 Admin and Public Website Connection

The admin panel and public website are part of the same Django project and use the same production database.

Changes to managed content can appear on the public website wherever the corresponding data is displayed.

---

## 4. Administrator Authentication and Password Recovery

The project uses Django's built-in authentication system.

### 4.1 Password Recovery

The email-based password recovery system uses Django's password-reset views and custom templates.

Workflow:

1. Administrator opens the login page.
2. Selects **Forgot Password?**
3. Enters the registered email address.
4. Django checks for an eligible account.
5. A time-limited password-reset token is generated.
6. A reset email is sent.
7. Administrator opens the reset link.
8. Sets a new password.
9. Logs in using the updated credentials.

Custom templates are available under:

`templates/registration/`

### 4.2 Email Delivery Architecture

The project uses a custom Django email backend integrated with the Resend API.

| Component            | Technology                  |
| -------------------- | --------------------------- |
| Email Provider       | Resend                      |
| Custom Backend       | `accounts/email_backend.py` |
| Authentication       | `RESEND_API_KEY`            |
| Sender Configuration | `DEFAULT_FROM_EMAIL`        |

The custom backend allows Django's standard password-reset functionality to send emails through Resend.

**Production requirement:** Verify a sending domain in Resend and configure an approved sender address before relying on password recovery for arbitrary administrator email addresses.

### 4.3 Security Features

- Secure password-reset tokens.
- Time-limited reset links.
- Single-use password-reset tokens.
- Strong administrator passwords.
- Restricted administrator access.
- HTTPS in production.

The recovery process is email-based. Phone OTP recovery is not part of the configured workflow.

---

## 5. AI Voice Receptionist and Text Chat

The website includes an AI-powered virtual receptionist for **St. John's School, Chakia, Bihar**.

The receptionist allows parents, students, and visitors to communicate with the school through natural voice conversations and text chat.

The voice experience is powered directly by **ElevenLabs Conversational AI**, integrated into the Django website.

### 5.1 Project Overview

The AI receptionist uses ElevenLabs to provide conversational voice interaction.

It is designed to:

- Answer general school-related questions.
- Provide admission-related information.
- Answer questions about school location and contact details.
- Provide configured management and staff information.
- Communicate in Hindi and English.
- Support both voice and text interaction.
- Provide a conversational experience through the school website.

### 5.2 ElevenLabs Voice Agent

ElevenLabs powers the conversational voice experience.

Implemented capabilities include:

- Real-time voice conversations.
- Speech recognition.
- AI-generated spoken responses.
- Natural conversational interaction.
- Interruption support.
- Stop-speaking control.
- Combined voice and text experience.

The voice agent is configured through the ElevenLabs platform.

### 5.3 Text Chat

The receptionist also provides a text-based interaction interface.

Features include:

- Text-based questions and answers.
- Conversational interaction.
- Regenerating responses.
- School-focused information access.
- Responsive desktop and mobile interface.

### 5.4 School Knowledge and Agent Configuration

The ElevenLabs agent is configured with school-related information to answer common visitor questions.

The configured knowledge can include:

- School address and location.
- School contact numbers.
- Management and staff information.
- Admission-related information.
- School policies.
- Frequently asked questions.
- Other approved school information.

The quality and accuracy of answers depend on the information and instructions configured in the ElevenLabs agent.

When school information changes, update the corresponding agent configuration and knowledge sources.

### 5.5 School Management Information

| Designation | Name          |
| ----------- | ------------- |
| Director    | Rahul Kumar   |
| Principal   | Rajesh Sahani |
| Chairman    | Nagaina Rai   |

The receptionist can provide these details when asked.

### 5.6 Website Integration

The AI receptionist is integrated directly into the St. John's School Django website.

Integration includes:

- Website-based receptionist interface.
- ElevenLabs voice-agent connection.
- Text chat interface.
- Responsive desktop and mobile presentation.
- Voice interaction within the school website.

Django remains responsible for the main website, administration panel, and content management.

ElevenLabs handles the conversational voice-agent experience.

### 5.7 AI Technology Stack

| Technology                   | Purpose                                        |
| ---------------------------- | ---------------------------------------------- |
| ElevenLabs Conversational AI | AI voice agent and conversational interaction. |
| Django                       | Main website and integration point.            |
| Python                       | Main website backend programming language.     |
| HTML5                        | Website structure and receptionist interface.  |
| CSS3                         | Responsive interface styling.                  |
| JavaScript                   | Chat and voice interface interactions.         |

### 5.8 AI System Architecture

The following diagram represents the high-level integration architecture.

```text
          Parent / Visitor
                 |
                 v
       St. John's School Website
                 |
                 v
       AI Receptionist Interface
              /       \
             v         v
          Voice       Text
             |         |
             v         |
        ElevenLabs     |
       Conversational  |
           AI          |
             |         |
             +----+----+
                  |
                  v
        AI Conversational Response
                  |
                  v
       Website Voice / Chat Interface
                  |
                  v
           Parent / Visitor
```

### 5.9 ElevenLabs Configuration

The voice agent is configured using the ElevenLabs platform.

Typical configuration includes:

- ElevenLabs API credentials.
- Conversational AI agent configuration.
- Agent ID.
- Voice and language settings.
- Agent instructions.
- School-related knowledge sources.

Example environment variables:

```dotenv
ELEVENLABS_API_KEY=your_elevenlabs_api_key
ELEVENLABS_AGENT_ID=your_elevenlabs_agent_id
```

Use actual variable names required by the implementation. Never expose private credentials in frontend JavaScript, GitHub, or public documentation.

### 5.10 AI Testing Checklist

When modifying the receptionist, test:

- School-related questions.
- Admission questions.
- Location and contact information.
- Management-role information.
- Hindi conversations.
- English conversations.
- Text chat functionality.
- Voice conversations.
- AI spoken responses.
- Interruption functionality.
- Stop-speaking control.
- Response regeneration.
- Mobile interface.
- Microphone permissions.
- ElevenLabs service availability.

### 5.11 AI Objectives

1. Automate common school enquiries.
2. Make school information easily accessible.
3. Reduce repetitive questions handled manually by staff.
4. Provide voice and text communication.
5. Support Hindi and English conversations.
6. Demonstrate practical integration of conversational AI into a real-world school website.

### 5.12 Future AI Improvements

- Improved multilingual conversation handling.
- Better conversational context.
- Admission enquiry collection with user consent.
- More school knowledge sources.
- Analytics for common questions.
- Improved response accuracy.
- Monitoring and graceful fallback when the voice service is unavailable.

---

## 6. Technology Stack

| Technology                | Role                                                  |
| ------------------------- | ----------------------------------------------------- |
| Python 3.11               | Backend programming language.                         |
| Django 5.2                | Main web framework and admin panel.                   |
| PostgreSQL                | Production relational database.                       |
| SQLite                    | Local development database when configured.           |
| HTML5                     | Website structure.                                    |
| CSS3                      | Responsive website styling.                           |
| JavaScript                | Frontend interactions.                                |
| Pillow                    | Image processing.                                     |
| Cloudinary                | Persistent uploaded media storage.                    |
| django-cloudinary-storage | Django Cloudinary integration.                        |
| Resend                    | Password-reset email delivery.                        |
| python-dotenv             | Local environment variable management.                |
| Gunicorn                  | Production WSGI server.                               |
| WhiteNoise                | Static file serving.                                  |
| Render                    | Website and database hosting.                         |
| Git and GitHub            | Version control and source-code hosting.              |
| uv                        | Python dependency management.                         |
| ElevenLabs                | AI voice receptionist and conversational interaction. |

---

## 7. Application Architecture

The Django project is organized into separate applications.

```text
st-johns-school-website/
│
├── accounts/
│   ├── email_backend.py
│   ├── urls.py
│   ├── views.py
│   └── ...
│
├── admissions/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
│
├── contact/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── core/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── gallery/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── templates/
│   ├── admin/
│   │   └── login.html
│   └── registration/
│       ├── password_reset_form.html
│       ├── password_reset_done.html
│       ├── password_reset_confirm.html
│       ├── password_reset_complete.html
│       ├── password_reset_email.html
│       └── password_reset_subject.txt
│
├── static/
├── media/
├── manage.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

### 7.1 Django App Responsibilities

| Application | Responsibility                                                |
| ----------- | ------------------------------------------------------------- |
| config      | Project settings, root URLs, and WSGI configuration.          |
| core        | Main school website and notices.                              |
| admissions  | Admission enquiry functionality.                              |
| gallery     | Gallery records and images.                                   |
| contact     | Contact-related functionality.                                |
| accounts    | Administrator-related functionality and Resend email backend. |
| templates   | Shared HTML templates.                                        |
| static      | CSS, JavaScript, logos, and banners.                          |
| media       | Local development uploads; production media uses Cloudinary.  |

The ElevenLabs agent is configured separately through the ElevenLabs platform and connected to the website frontend.

---

## 8. Database and Data Management

### 8.1 Production Database

The deployed Django application uses PostgreSQL through Render.

Database credentials are configured using environment variables.

### 8.2 Local Database

SQLite can be used for local development depending on the database configuration.

### 8.3 Database Migrations

Run migrations after intentional model changes:

```bash
uv run python manage.py makemigrations
uv run python manage.py migrate
```

Only generate migrations when models have changed.

### 8.4 Existing Data Migration

During the migration from SQLite to PostgreSQL:

- Existing data was exported into a JSON fixture.
- Production database migrations were applied.
- 24 existing objects were imported.
- Database connectivity was verified.
- Administrator login was tested.

Avoid importing the same fixture repeatedly into production.

---

## 9. Media and Static File Management

### 9.1 Static Files

Static files include:

- CSS.
- JavaScript.
- Logos.
- Icons.
- Hero banners.
- Other website assets.

Django and WhiteNoise handle static file configuration and production delivery.

Run:

```bash
uv run python manage.py collectstatic --noinput
```

### 9.2 Uploaded Media

Cloudinary provides persistent storage for:

- Notice images.
- Notice PDF documents.
- Gallery photographs.
- Other uploaded media.

The project uses:

- `cloudinary`
- `django-cloudinary-storage`
- Cloudinary environment variables.
- Django storage configuration.

### 9.3 Upload Workflow

1. Administrator uploads a file through Django Admin.
2. Django sends the file to Cloudinary.
3. The model stores the resulting file reference.
4. The website displays the uploaded media using its stored URL.

---

## 10. Local Development Setup

### 10.1 Prerequisites

- Python 3.11.
- Git.
- uv.
- Visual Studio Code or another code editor.

### 10.2 Clone the Repository

```bash
git clone https://github.com/siddhant754962/st-johns-school-website.git

cd st-johns-school-website
```

### 10.3 Install Dependencies

```bash
uv sync
```

### 10.4 Configure Environment Variables

Create a `.env` file in the project root.

Example:

```dotenv
DJANGO_SECRET_KEY=your_local_secret_key
DEBUG=True

CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_cloudinary_api_key
CLOUDINARY_API_SECRET=your_cloudinary_api_secret

RESEND_API_KEY=your_resend_api_key

ELEVENLABS_API_KEY=your_elevenlabs_api_key
ELEVENLABS_AGENT_ID=your_elevenlabs_agent_id
```

Only include variables actually consumed by the Django project.

Never commit real credentials.

### 10.5 Apply Migrations

```bash
uv run python manage.py migrate
```

### 10.6 Create Administrator Account

For a new local database:

```bash
uv run python manage.py createsuperuser
```

### 10.7 Start Development Server

```bash
uv run python manage.py runserver
```

Open:

- Website: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

### 10.8 Run Django Checks

```bash
uv run python manage.py check
```

---

## 11. Environment Variables

| Variable              | Purpose                                                        |
| --------------------- | -------------------------------------------------------------- |
| DJANGO_SECRET_KEY     | Django signing key.                                            |
| DEBUG                 | Django debug configuration.                                    |
| DATABASE_URL          | PostgreSQL connection URL.                                     |
| ALLOWED_HOSTS         | Allowed application hosts.                                     |
| CSRF_TRUSTED_ORIGINS  | Trusted request origins.                                       |
| CLOUDINARY_CLOUD_NAME | Cloudinary cloud identifier.                                   |
| CLOUDINARY_API_KEY    | Cloudinary API key.                                            |
| CLOUDINARY_API_SECRET | Cloudinary API secret.                                         |
| RESEND_API_KEY        | Resend email API authentication.                               |
| DEFAULT_FROM_EMAIL    | Configured sender email address.                               |
| ELEVENLABS_API_KEY    | ElevenLabs API authentication, if required by the integration. |
| ELEVENLABS_AGENT_ID   | Configured ElevenLabs agent identifier.                        |

The exact variable names depend on the implementation in `config/settings.py` and the frontend integration.

---

## 12. How to Use the Admin Panel

### 12.1 Sign In

1. Visit `/admin/`.
2. Enter the administrator username.
3. Enter the password.
4. Select Log in.

### 12.2 Manage Notices

1. Open Notices.
2. Add or edit a record.
3. Enter notice details.
4. Upload an image or PDF.
5. Save and verify the public page.

### 12.3 Manage Gallery

1. Open Gallery.
2. Add or edit an entry.
3. Upload an image.
4. Save and verify the gallery.

### 12.4 Review Admissions

1. Open Admissions.
2. Select submitted enquiries.
3. Review applicant information.
4. Follow up using the school's normal process.

### 12.5 Recover Administrator Password

1. Open the admin login page.
2. Select Forgot Password.
3. Enter the registered email.
4. Submit the request.
5. Open the reset email.
6. Set a new password.

---

## 13. Deployment on Render

The Django website is deployed on Render with PostgreSQL and Cloudinary.

### 13.1 Production Components

| Component                | Service            |
| ------------------------ | ------------------ |
| Django Website           | Render Web Service |
| Production Database      | Render PostgreSQL  |
| Uploaded Media           | Cloudinary         |
| Static Files             | WhiteNoise         |
| WSGI Server              | Gunicorn           |
| Password Recovery Emails | Resend             |
| AI Voice Agent           | ElevenLabs         |

### 13.2 Build Command

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

Use the working deployment configuration for the actual Render service.

### 13.3 Start Command

```bash
gunicorn config.wsgi:application
```

### 13.4 Deployment Checklist

- Confirm GitHub repository and deployment branch.
- Configure environment variables.
- Set `DEBUG=False`.
- Configure allowed hosts.
- Configure CSRF trusted origins.
- Verify PostgreSQL connection.
- Apply database migrations.
- Verify Cloudinary configuration.
- Verify static file collection.
- Verify Resend email configuration.
- Verify the ElevenLabs integration.
- Test the live website.
- Test the admin panel.
- Test the receptionist on desktop and mobile.

---

## 14. Git and Update Workflow

Typical Git workflow:

```bash
git status

git add .

git commit -m "Describe the changes"

git push origin main
```

After pushing:

1. Open Render Dashboard.
2. Select the school website service.
3. Monitor the deployment.
4. Wait until the deployment becomes Live.
5. Test the updated website.

### Important Git Exclusions

Never commit:

- `.env`
- API keys.
- Passwords.
- Database credentials.
- Private database backups.
- Virtual environments.
- Sensitive personal information.

---

## 15. Security Notes

- Never commit `.env` files.
- Keep API keys and passwords private.
- Use HTTPS in production.
- Set `DEBUG=False` in production.
- Restrict administrator permissions.
- Use strong passwords.
- Never share password-reset links.
- Keep dependencies updated.
- Back up production data.
- Review uploaded files before publishing.
- Never expose private AI provider credentials in frontend code.
- Review logs before sharing them.

---

## 16. Troubleshooting

### 16.1 Website Not Loading

- Check Render service status.
- Review deployment logs.
- Verify environment variables.
- Check the Gunicorn start command.

### 16.2 Static Files Missing

- Check static file paths.
- Run `collectstatic`.
- Verify WhiteNoise configuration.
- Inspect browser network requests.

### 16.3 Images or PDFs Missing

- Check Cloudinary credentials.
- Verify the stored model file reference.
- Confirm the asset exists in Cloudinary.
- Check the browser network response.

### 16.4 Database Errors

- Verify `DATABASE_URL`.
- Check migration logs.
- Run `showmigrations`.
- Back up production data before database changes.

### 16.5 Password Recovery Email Not Received

- Verify `RESEND_API_KEY`.
- Check `DEFAULT_FROM_EMAIL`.
- Confirm the configured email backend.
- Review Resend logs.
- Check Spam and Promotions.
- Verify the sending domain for production delivery.

### 16.6 AI Receptionist Not Working

- Verify the ElevenLabs agent configuration.
- Check the configured Agent ID.
- Check browser microphone permissions.
- Verify network connectivity.
- Check the website's ElevenLabs integration.
- Review browser console errors.
- Confirm ElevenLabs service availability.

---

## 17. Current Status and Future Improvements

### Implemented Features

- Responsive public school website.
- Django application with separate apps.
- Django Admin content-management foundation.
- PostgreSQL production database.
- Existing data migration from SQLite.
- Cloudinary media integration.
- Notice image and PDF uploads.
- Gallery image management.
- Render deployment.
- Custom administrator login page.
- Email-based password recovery.
- Custom Resend email backend.
- ElevenLabs AI voice receptionist.
- Website-integrated voice interaction.
- Text chat interface.
- Hindi and English conversational support.
- Responsive AI receptionist interface.

### Future Improvements

- More customized Django admin dashboard.
- Role-based administrator permissions.
- Improved admission enquiry tracking.
- Automated database backups.
- Additional website performance improvements.
- Expanded school information for the ElevenLabs agent.
- Improved AI conversation analytics.
- Better AI receptionist monitoring.
- More advanced conversational capabilities.

---

## 18. Developer

**Developed by: Siddhant Kumar Patel**

- GitHub: [https://github.com/siddhant754962](https://github.com/siddhant754962)
- LinkedIn: [https://www.linkedin.com/in/siddhnat-kumar-patel-699b8a251/](https://www.linkedin.com/in/siddhnat-kumar-patel-699b8a251/)

---

This project demonstrates full-stack Django development, responsive frontend implementation, database management, cloud media storage, administrator authentication, email-based password recovery, production deployment, and practical integration of ElevenLabs Conversational AI into a real-world school website.
