
# Student Gig & Skill Marketplace (IT 109)

FastAPI + PostgreSQL (Supabase) + Upstash Redis + Supabase Storage + Google OAuth +
Xendit test mode + PSGC + Google SMTP, with a Nuxt 3 frontend.

* Phase 1 (done): `backend/` and `database/`
* Phase 2 (done): `frontend/`
* Phase 3 (next): five diagrams, PDF documentation, pitch deck

## 1. Folder structure

```text
student-gig-marketplace/
├── database/
│   └── schema.sql
├── backend/
│   ├── requirements.txt
│   ├── .env.example
│   ├── .env
│   └── app/
│       ├── main.py
│       ├── config.py
│       ├── db.py
│       ├── cache.py
│       ├── ratelimit.py
│       ├── security.py
│       ├── validators.py
│       ├── schemas.py
│       ├── routers/
│       │   ├── auth.py
│       │   ├── profiles.py
│       │   ├── gigs.py
│       │   ├── bids.py
│       │   ├── contracts.py
│       │   ├── webhooks.py
│       │   └── admin.py
│       └── services/
│           ├── email_service.py
│           ├── storage_service.py
│           ├── xendit_service.py
│           ├── escrow.py
│           └── bidcounts.py
└── frontend/
    ├── pages/
    ├── components/
    ├── composables/
    └── README.md
```

## 2. Technologies used

| Technology | Purpose |
|---|---|
| FastAPI | Backend REST API |
| PostgreSQL (Supabase) | Database |
| Supabase Storage | Portfolio file storage |
| Upstash Redis | Caching and rate limiting |
| Nuxt 3 / Vue | Frontend |
| Google OAuth 2.0 | User authentication |
| Google reCAPTCHA v2 | Bot protection |
| Xendit | Hosted checkout and test payments |
| PSGC API | Philippine address information |
| Google SMTP | Email notifications |

## 3. Setup instructions

### 3.1 Supabase

1. Use your existing Supabase project or create a project if setting up a new environment.
2. Open Supabase Dashboard → SQL Editor.
3. Run `database/schema.sql`.
4. Configure the following backend environment variables:

```env
DATABASE_URL=
SUPABASE_URL=
SUPABASE_SERVICE_ROLE_KEY=
```

Keep all secret values in `backend/.env`. Never commit this file.

### 3.2 Upstash Redis (optional)

1. Create a Redis database in Upstash.
2. Copy the REST URL and token.
3. Add them to `backend/.env`.

Leave these settings blank if using the in-memory cache fallback.

### 3.3 Google OAuth and reCAPTCHA

In Google Cloud Console:

1. Create an OAuth 2.0 Client ID for a Web application.
2. Configure the authorized redirect URI to match your backend configuration.
3. Create a reCAPTCHA v2 checkbox key pair for development.

Configure the corresponding credentials in `backend/.env`.

### 3.4 Xendit test-mode payments

GigSync uses Xendit hosted invoices for client escrow prepayments.

1. Log in to your Xendit Dashboard.
2. Enable Test Mode.
3. Generate a test-mode Secret API Key with the required Money-in permissions.
4. Add the key to `backend/.env`:

```env
XENDIT_SECRET_KEY=
XENDIT_WEBHOOK_TOKEN=
```

5. Keep Xendit in Test Mode during development.
6. The backend creates a hosted invoice using:

```text
POST /contracts/{contract_id}/pay
```

7. The client completes payment on the Xendit hosted checkout page.
8. GigSync verifies the invoice directly through the Xendit API using:

```text
POST /contracts/{contract_id}/sync-payment
```

9. Once payment is verified, the payment status becomes `paid` and the contract status becomes `funded`.

**Webhook configuration:**

The backend also supports:

```text
POST /webhooks/xendit
```

It verifies incoming callbacks using the `x-callback-token` header.

A public HTTPS webhook URL and the Xendit webhook verification token must be configured before webhook notifications can be tested. Direct API synchronization is available as an alternative during local development.

**Important:** Test Mode simulates payments. It does not transfer real money.

### 3.5 Gmail SMTP

1. Enable 2-Step Verification on your Google account.
2. Generate a Google App Password.
3. Configure the SMTP settings in `backend/.env`.

Never share or commit your App Password.

### 3.6 Install and run the backend

Open PowerShell in the `backend` directory.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` if setting up a fresh environment, then configure the required values.

Run the backend:

```powershell
python -m uvicorn app.main:app --reload --port 8001
```

Open the API documentation:

```text
http://localhost:8001/docs
```

### 3.7 Run the frontend

Open another terminal in the `frontend` directory.

Install dependencies:

```powershell
npm install
```

Configure the frontend `.env` using the provided `.env.example`:

```env
NUXT_PUBLIC_API_BASE=http://localhost:8001
NUXT_PUBLIC_RECAPTCHA_SITE_KEY=
```

Run the frontend:

```powershell
npm run dev
```

Open:

```text
http://localhost:3000
```

## 4. Transaction workflow

| Step | Actor | Endpoint | Result |
|---|---|---|---|
| 1 | Client | `POST /gigs` | Gig created as `pending_approval` |
| 2 | Admin | `POST /admin/gigs/{id}/approve` | Gig becomes `approved` |
| 3 | Freelancer | `POST /gigs/{id}/bids` | Bid created as `pending` |
| 4 | Client | `POST /bids/{id}/accept` | Contract created as `pending_payment` |
| 5 | Client | `POST /contracts/{id}/pay` | Xendit hosted invoice created |
| 6 | Client | Xendit hosted checkout | Client completes payment |
| 7 | GigSync | `POST /contracts/{id}/sync-payment` | Xendit invoice verified; contract becomes `funded` |
| 8 | Xendit | `POST /webhooks/xendit` | Verified callback can update payment and contract |
| 9 | Freelancer | `POST /contracts/{id}/submit` | Work submitted; contract becomes `submitted` |
| 10 | Client | `POST /contracts/{id}/approve` | Contract becomes `approved`; payout created |
| 11 | Admin | `PUT /admin/payouts/{id}` | Manual payout recorded; contract becomes `paid_out` |

## 5. Contract and escrow statuses

| Status | Description |
|---|---|
| `pending_payment` | Waiting for client payment |
| `funded` | Payment verified and escrow funded |
| `submitted` | Freelancer submitted the work |
| `approved` | Client approved the submitted work |
| `paid_out` | Admin recorded the freelancer payout |
| `cancelled` | Contract cancelled |

## 6. Main API endpoints

### Authentication and profiles

- Google OAuth login and callback
- `GET /profiles/me`
- `PUT /profiles/me`
- `GET /profiles/{id}`
- `POST /portfolio`
- `PUT /portfolio`
- `DELETE /portfolio`
- `GET /psgc/...`

### Gigs and bids

- `POST /gigs`
- `GET /gigs`
- `GET /gigs/{id}`
- `PUT /gigs/{id}`
- `DELETE /gigs/{id}`
- `GET /gigs/mine`
- `GET /gigs/{id}/bids`
- `POST /gigs/{id}/bids`
- `GET /bids/mine`
- `PUT /bids/{id}`
- `DELETE /bids/{id}`
- `POST /bids/{id}/accept`

### Contracts and payments

- `GET /contracts`
- `GET /contracts/{id}`
- `POST /contracts/{id}/pay`
- `POST /contracts/{id}/sync-payment`
- `POST /contracts/{id}/cancel`
- `POST /contracts/{id}/submit`
- `POST /contracts/{id}/approve`
- `GET /contracts/{id}/thread`
- `POST /contracts/{id}/thread`

### Webhooks

- `POST /webhooks/xendit`

### Administration

- `GET /admin/users`
- `PATCH /admin/users/{id}`
- `GET /admin/gigs`
- `POST /admin/gigs/{id}/approve`
- `GET /admin/payouts`
- `PUT /admin/payouts/{id}`

### Dashboards

- `GET /dashboard/client`
- `GET /dashboard/freelancer`
- `GET /dashboard/admin`
- `GET /payouts/mine`

## 7. Requirement checklist

| Requirement | Implementation |
|---|---|
| Google OAuth 2.0 | `routers/auth.py` |
| Role-based access control | `security.py` and router dependencies |
| Rate limiting | `ratelimit.py` and route dependencies |
| SQL injection prevention | Parameterized database queries |
| XSS prevention | `validators.py` and security headers |
| Regular expression validation | `validators.py` and `schemas.py` |
| CAPTCHA | Google reCAPTCHA v2 |
| Caching and invalidation | `cache.py` and `services/bidcounts.py` |
| Object storage | Supabase Storage |
| Hosted payments | Xendit test-mode invoices |
| Payment verification | Xendit API and `sync-payment` |
| Webhook verification | Xendit callback token |
| Escrow management | `services/escrow.py` |
| Manual freelancer payouts | `routers/admin.py` |
| Philippine address information | PSGC integration |
| Email notifications | `services/email_service.py` |
| Environment secrets | `.env` and `config.py` |

## 8. Testing completed

The following integration test has been completed:

- Backend successfully starts.
- Frontend successfully connects to the backend.
- Supabase database connection works.
- Portfolio file upload to Supabase Storage works.
- Xendit test-mode hosted checkout works.
- Test payment was successfully accepted by Xendit.
- GigSync successfully verified the payment through the Xendit API.
- Payment record was updated to `paid`.
- Contract status was updated to `funded`.

**Webhook testing:** Still pending public HTTPS endpoint and webhook verification-token configuration.

## 9. Security reminders

- Never commit `.env` files.
- Never expose Supabase service-role keys.
- Never expose Xendit secret API keys.
- Use Xendit Test Mode for development.
- Validate webhook callbacks before processing payment events.
- Keep frontend public environment variables free of secrets.
- Use HTTPS when deploying the application.
- Rotate any credentials that may have been exposed.

## 10. Next development phase

Phase 3 deliverables:

1. System architecture diagram.
2. Use case diagram.
3. Entity Relationship Diagram (ERD).
4. Data Flow Diagram (DFD).
5. System workflow diagram.
6. Complete project documentation in PDF format.
7. Project pitch deck.
