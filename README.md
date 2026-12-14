# 🛡️ SecureGate — Smart Society & Apartment Security Platform

**SecureGate** is a multi-tenant residential security and community operations platform connecting **Society Managers**, **Security Guards**, **Residents**, and **Platform Super Admins** in real time.

It combines a Node.js/Express + Prisma/PostgreSQL + Socket.io backend, a React/Vite web portal (Landing Page, Manager Portal, and Super Admin Portal), and two cross-platform React Native (Expo) mobile apps for **Guards** and **Residents** (Android & iOS).

---

## 📋 Table of Contents

- [System Architecture](#-system-architecture)
- [How It Works (End-to-End Flows)](#-how-it-works-end-to-end-flows)
- [What It Can Do (Features by Role)](#-what-it-can-do-features-by-role)
- [Backend API Modules](#-backend-api-modules)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started (Local Development)](#-getting-started-local-development)
- [Testing & Verification](#-testing--verification)
- [Security & Multi-Tenancy](#-security--multi-tenancy)
- [Deployment](#-deployment)
- [Additional Documentation](#-additional-documentation)

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    R["Resident App (Expo iOS/Android)"] -->|REST + WebSockets| API["api-server (Express + Socket.io)"]
    G["Guard App (Expo iOS/Android)"] -->|REST + WebSockets + Offline Sync| API
    M["Manager & Super Admin Web (React + Vite)"] -->|REST + WebSockets| API

    API --> PG[("PostgreSQL (Prisma ORM)")]
    API --> RD[("Redis (Cache, Queues, Socket Adapter)")]
    API --> SB["Supabase Storage / Local Uploads"]
    API --> NOTIF["FCM / Expo Push / SMTP / Twilio / Razorpay"]
```

### Applications in This Repository

| App / Package | Path | Purpose |
|---|---|---|
| **API Server** | `apartment-security/apps/api-server` | Core REST API (`/api/v1`), Socket.io real-time server, Bull queues, cron jobs, Prisma ORM |
| **Manager Web & Landing** | `manager` | Public landing page, demo trial booking (Razorpay ₹1 activation), Manager Portal, and embedded Super Admin Portal |
| **Resident Mobile App** | `apartment-security/apps/resident-app` | Expo React Native app (iOS & Android) for residents |
| **Guard Mobile App** | `apartment-security/apps/guard-app` | Expo React Native app (iOS & Android) for gate guards |
| **Super Admin Web (Standalone)** | `apartment-security/apps/super-admin` | Standalone Super Admin portal |
| **Shared Packages** | `apartment-security/packages/*` | `shared-auth`, `shared-types`, `ui-kit` |

---

## 🔄 How It Works (End-to-End Flows)

1. **Society Onboarding & Provisioning**
   - A society submits a demo/trial request from the landing page (with document upload and ₹1 Razorpay verification) or is provisioned directly by a **Super Admin**.
   - Once approved, the society appears immediately in the public society selector (`/api/v1/auth/societies`) and manager credentials are issued.

2. **Pre-Approved Visitor Entry & Exit (QR / OTP)**
   - A **Resident** creates a digital visitor pass (`ONE_TIME`, `DELIVERY`, `CONTRACTOR`, etc.) in the Resident App, generating an **HMAC-signed QR code** and a **6-digit OTP**.
   - At the gate, the **Guard** scans the QR or enters the OTP in the Guard App.
   - **Scan 1 (Entry):** Validates pass signature, expiry, gate permissions, and property ownership; logs entry; assigns visitor parking if needed; notifies the resident and Manager Dashboard in real time.
   - **Scan 2 (Exit):** Marks `exitAt`, computes stay duration, releases parking, expires one-time passes, and notifies the resident and Manager Dashboard.

3. **Walk-In Visitor Approval**
   - For unexpected visitors, the Guard logs a walk-in request with optional gate photo.
   - The Resident receives a real-time alert/ringing notification to **Approve** or **Deny**; the Manager Dashboard tracks pending approvals live.

4. **Real-Time Alerts, SOS & Offline Resilience**
   - SOS/panic alerts, vehicle alerts, and overstay alerts broadcast to property-scoped Socket.io rooms (`property:<propertyId>`) and push channels.
   - When a gate loses connectivity, the Guard App queues entries locally and syncs them via `/api/v1/offline/sync` with duplicate and property validation.

---

## ✨ What It Can Do (Features by Role)

### 🏢 Manager Portal (`manager/`)
- **Live Operations Dashboard:** Real-time guard post status, active visitors inside, pending walk-in approvals, open alerts, and WebSocket-driven live activity feed.
- **Guard & Workforce Management:** Guard roster, badge numbers, shift scheduling, leave approvals, salary/attendance tracking, and guard profile drill-downs.
- **Resident Directory:** Tower/unit master directory, owner/tenant management, family members, vehicles, pets, and soft-delete family offboarding.
- **Expected Visitors & Timeline:** Searchable entry/exit logs, pass verification view, and chronological audit timeline.
- **Parking & Vehicles:** Resident vehicle registry and dynamic visitor parking slot allocation.
- **Emergency Alerts & Escalation:** Priority alerts (`P1`–`P3`), acknowledgment lifecycle, and configurable escalation chains.
- **Community & Operations:** Notice board/broadcasts, community chat moderation & polls, complaint ticketing, maintenance billing/invoices, society fund ledger, events, and amenity bookings.
- **Reports & Compliance:** Monthly PDF compliance reports, audit logs, and configurable society settings & manager permissions.

### 🛡️ Guard App (`apartment-security/apps/guard-app`)
- QR code scanner & 6-digit OTP verification (entry and exit scans).
- Manual walk-in visitor logging with gate photo capture.
- Active shift management & shift handover notes.
- Real-time resident chat, SOS/vehicle alerts, and voice attachments.
- Offline queue & batch sync when network connectivity returns.

### 🏠 Resident App (`apartment-security/apps/resident-app`)
- Digital visitor passes (QR + OTP) with instant sharing and revocation.
- Real-time walk-in approval/denial and entry/exit push notifications.
- Domestic worker (maid, cook, driver, etc.) schedule & attendance management.
- Society community chat, polls, direct messaging, and incident/complaint reporting.
- Amenity bookings, society events, maintenance invoice payments (Razorpay), and emergency SOS.

### 👑 Super Admin Portal (`manager/src/super-admin` & `apartment-security/apps/super-admin`)
- Multi-society provisioning, status management (`ACTIVE`, `PENDING`, `SUSPENDED`), and subscription plans.
- Demo request review with uploaded verification document inspection and 1-click approval.
- Platform-wide manager management, audit logs, and settings.

---

## 🔌 Backend API Modules

All routes are mounted under `/api/v1` in `apartment-security/apps/api-server/src/app.ts`:

| Category | Modules |
|---|---|
| **Identity & Admin** | `auth`, `managerAccounts`, `superAdmin`, `demoRequests`, `settings` |
| **Gate & Access** | `passes`, `entries`, `walkin`, `offline`, `vehicles` |
| **People & Operations** | `guards`, `residents`, `domesticWorkers`, `guards` (shifts/leaves) |
| **Safety & Monitoring** | `alerts`, `incidents`, `escalation`, `realtime` (Socket.io), `timeline`, `reports` |
| **Community & Billing** | `community`, `broadcasts`, `complaints`, `amenities`, `events`, `maintenance`, `funds` |

---

## 🧰 Tech Stack

- **Backend:** Node.js, Express 5, TypeScript, Prisma ORM 7 (`@prisma/adapter-pg`), PostgreSQL, Redis (`ioredis`), Bull queues, Socket.io 4, Zod, JWT (`jsonwebtoken`), `bcryptjs`, `helmet`, `express-rate-limit`, `winston`, `pdfkit`, `qrcode`, `nodemailer`, `twilio`, `firebase-admin`, `expo-server-sdk`, `razorpay`.
- **Web Frontends:** React 19, TypeScript, Vite 8, `@iconify/react`, `socket.io-client`, `jspdf`, `qrcode.react`.
- **Mobile Apps:** React Native 0.86, Expo SDK 57, React Navigation 7, `expo-camera`, `expo-notifications`, `expo-secure-store`, `axios`, `socket.io-client`, `react-native-razorpay`.

---

## 📁 Project Structure

```text
society security/
├── package.json                          # Root helper scripts (dev, dev:manager, build, start)
├── README.md                             # Project documentation (this file)
├── backend.md                            # Backend architecture & notes
├── security.md                           # Security audit checklist
├── readme1.md                            # Detailed Manager Portal feature guide
├── manager/                              # Main Web Portal (Landing + Manager + Super Admin)
│   ├── src/                              # React components & pages
│   ├── public/                           # Static assets & images
│   └── vercel.json                       # Vercel SPA rewrite rules
└── apartment-security/                   # Monorepo workspace
    ├── Dockerfile                        # Production container build for api-server
    ├── .env.example                      # Backend environment template
    ├── apps/
    │   ├── api-server/                   # Express + Prisma + Socket.io backend
    │   │   ├── prisma/schema.prisma      # PostgreSQL data model
    │   │   └── src/modules/              # Domain controllers, routes & schemas
    │   ├── guard-app/                    # Expo Guard mobile app
    │   ├── resident-app/                 # Expo Resident mobile app
    │   ├── super-admin/                  # Standalone Super Admin web app
    │   ├── committee-portal/             # Legacy committee portal package
    │   └── manager-dashboard/            # Legacy manager dashboard package
    └── packages/
        ├── shared-auth/
        ├── shared-types/
        └── ui-kit/
```

---

## 🚀 Getting Started (Local Development)

### Prerequisites
- **Node.js** >= 18
- **PostgreSQL** database (e.g. Supabase or local Postgres)
- **Redis** (optional in dev; required for multi-instance Socket.io & Bull queues in production)

### 1. Configure Environment Variables

Copy `apartment-security/.env.example` to `apartment-security/apps/api-server/.env` and fill in at minimum:

```env
NODE_ENV=development
PORT=5000
DATABASE_URL=postgresql://user:password@localhost:5432/society_security?schema=public
JWT_SECRET=<at-least-32-chars-random-hex>
JWT_REFRESH_SECRET=<different-at-least-32-chars-random-hex>
QR_HMAC_SECRET=<different-at-least-32-chars-random-hex>
```

Optional integrations (for full production features): `REDIS_URL`, `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `FIREBASE_*`, `SMTP_USER`, `SMTP_PASS`, `TWILIO_*`, `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `ALLOWED_ORIGINS`.

For the Manager web app (`manager/.env`), optionally set:
```env
VITE_API_BASE_URL=http://localhost:5000/api/v1
```

### 2. Install Dependencies & Prepare Database

```bash
# Install root/backend/manager dependencies
npm run install:all

# Generate Prisma client & sync schema
cd apartment-security/apps/api-server
npm run prisma:generate
npm run sync:db
```

### 3. Run Apps Locally

```bash
# 1. Start API Server (port 5000)
npm run dev

# 2. Start Manager Web Portal (in a new terminal)
npm run dev:manager

# 3. Start Guard App (Expo)
cd apartment-security/apps/guard-app
npx expo start

# 4. Start Resident App (Expo)
cd apartment-security/apps/resident-app
npx expo start
```

---

## 🧪 Testing & Verification

| Target | Command |
|---|---|
| **API TypeScript & Build** | `cd apartment-security/apps/api-server && npm run build` |
| **API Unit Tests** | `cd apartment-security/apps/api-server && npx jest --coverage=false` |
| **Manager Web Build** | `cd manager && npm run build` |
| **Super Admin Web Build** | `cd apartment-security/apps/super-admin && npm run build` |
| **Resident App Typecheck** | `cd apartment-security/apps/resident-app && npx tsc --noEmit` |
| **Guard App Typecheck** | `cd apartment-security/apps/guard-app && npx tsc --noEmit` |

---

## 🔐 Security & Multi-Tenancy

- **Strict Property Isolation:** All tenant-scoped queries (`entries`, `walkins`, `alerts`, `broadcasts`, `events`, `funds`, `guards`, `residents`, `offline`, `reports`) filter by the authenticated user's `propertyId`.
- **Single Active Manager Session:** `ManagerPortalLock` ensures one active manager portal session per property, verified live on each request with idle timeout heartbeats.
- **Cryptographic QR Passes:** Visitor QR payloads are signed and verified using HMAC (`QR_HMAC_SECRET`).
- **HTTP Hardening:** `helmet`, `compression`, `express-rate-limit` (global & auth endpoints), Zod schema validation (`env.ts` + request validators), allowlisted CORS (`corsOrigin.util.ts`), and sanitized production error responses.

---

## ☁️ Deployment

- **Backend (`api-server`):** Deploy via `apartment-security/Dockerfile` (or Node build `npm run build && npm start`) on Render / Railway / Cloud Run with `NODE_ENV=production` and required secrets configured.
- **Frontend (`manager`):** Deploy directly to Vercel (`manager/vercel.json` handles SPA rewrites) with `VITE_API_BASE_URL` pointing to your live API `/api/v1`.
- **Mobile (`guard-app` & `resident-app`):** Build Android APK/AAB and iOS IPA binaries using Expo EAS (`eas.json` included in both apps).

---

## 📚 Additional Documentation

- [Manager Portal Feature Guide](readme1.md)
- [Backend Notes](backend.md)
- [Security Audit Checklist](security.md)
