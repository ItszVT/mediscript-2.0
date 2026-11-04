# MediScript

MediScript is a prescription-reading and medicine-discovery web app for patients and pharmacies. Upload a prescription image, review OCR-based medicine matches, search a bundled medicine catalogue, and view medicine information, pharmacy links, trends, and inventory insights.

> **Medical notice:** MediScript provides informational, OCR-assisted suggestions—not a diagnosis or prescription advice. Always confirm a medicine, dose, and treatment decision with a qualified clinician or pharmacist.

## Highlights

- Prescription image OCR using OCR.space Engine 3
- Patient portal for medicine search, matched medicine details, analytics, and health news
- Chemist portal for inventory, stock checks, demand trends, restock requests, and industry news
- Medicine-name matching for Indian brands and generic medicines
- Optional RxNorm and openFDA enrichment
- SQLite for zero-setup local/demo use, with PostgreSQL support for persistent deployments
- Server-rendered FastAPI application with JWT-based sessions

## Preview

### Landing page

![MediScript landing page](docs/images/landing-hero.png)

### Patient and pharmacy portals

![MediScript portal selection](docs/images/landing-portals.png)

### Patient dashboard

![MediScript patient dashboard](docs/images/user-dashboard.png)

### Patient prescription scanning

![MediScript patient prescription scan with a redacted prescription](docs/images/user-upload-redacted.png)

### Chemist prescription and stock matching

![MediScript chemist dispense workflow with a redacted prescription](docs/images/chemist-dispense-redacted.png)

### Chemist inventory

![MediScript chemist inventory](docs/images/chemist-inventory.png)

### Chemist demand and restock

![MediScript chemist demand](docs/images/chemist-demand.png)

### Chemist news and recalls

![MediScript chemist news and recalls](docs/images/chemist-news-recalls.png)

## Tech stack

- Python, FastAPI, SQLAlchemy, Pydantic
- Jinja2, vanilla JavaScript, CSS
- OpenCV, pandas, RapidFuzz
- OCR.space, RxNorm, openFDA
- Pytest

## Quick start

### 1. Clone and enter the project

```bash
git clone https://github.com/ItszVT/MediScript.2.0.git
cd MediScript.2.0
```

### 2. Create a virtual environment

macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`, then set a long random `SECRET_KEY` and your OCR.space API key. Never commit this file.

```env
SECRET_KEY=use-a-long-random-secret-here
OCRSPACE_KEYS=your-ocr-space-key
COOKIE_SECURE=false
MAX_UPLOAD_BYTES=5242880
```

Use `COOKIE_SECURE=false` only for local HTTP development. Keep it enabled in HTTPS deployments.

### 5. Start the app

```bash
uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Testing

```bash
pytest tests/test_app.py -q
```

## Configuration

| Variable | Purpose | Default |
| --- | --- | --- |
| `SECRET_KEY` | JWT signing key; required | None |
| `COOKIE_SECURE` | Restricts authentication cookies to HTTPS | `true` |
| `MAX_UPLOAD_BYTES` | Maximum accepted image upload size | `5242880` |
| `DATABASE_URL` | SQLite or PostgreSQL connection URL | `sqlite:///./mediscript.db` |
| `OCRSPACE_KEYS` | Comma-separated OCR.space API keys | OCR.space demo key |
| `MEDICINE_CSV` | Optional alternate medicine dataset | None |
| `DRUG_NER_MODEL` | Optional installed spaCy/Med7 model | Empty |

## Account roles

| Role | What it can do |
| --- | --- |
| User | Upload a prescription, search medicines, view suggestions and personal activity. |
| Chemist | Manage its inventory, match a prescription against stock, and review demand, restock, news, and recall information. |

All public registrations create regular user accounts. Chemist access is granted manually only after a pharmacy has been verified.

From an administrator-controlled deployment shell, with the production `DATABASE_URL` set:

```bash
python scripts/promote_chemist.py verified-pharmacy@example.com
```

Never expose that script through a web route or use it for an unverified email address.

## Deployment

The included [`render.yaml`](render.yaml) can deploy MediScript to Render. It creates a web service, generates a `SECRET_KEY`, and prompts for `OCRSPACE_KEYS`.

For a persistent deployment, configure a managed PostgreSQL database and set `DATABASE_URL` to its connection string. The free Render tier uses ephemeral storage, so SQLite data is reset when the service sleeps or redeploys.

See [DEPLOY.md](DEPLOY.md) for step-by-step deployment notes.

## Security and privacy

- The README uses fake account names and redacted prescription screenshots; do not publish real patient, provider, or contact information.
- Use a unique, high-entropy `SECRET_KEY` in every environment.
- Keep `COOKIE_SECURE=true` in production and enforce HTTPS at the hosting layer.
- Prescription images are sent to OCR.space for text extraction. Obtain explicit user consent and publish a privacy notice before production use.
- Uploads are restricted to PNG, JPEG, and WebP images and limited by `MAX_UPLOAD_BYTES`.
- Do not commit `.env`, database credentials, or OCR API keys.
- Do not use real prescriptions, patient names, provider names, account names, or pharmacy contact details in public screenshots, demos, test fixtures, or documentation.

## Project layout

```text
app/
  api/          Route handlers
  core/         Configuration, database, authentication, upload controls
  models/       SQLAlchemy models
  services/     OCR, matching, medicine data, and external API clients
  templates/    Server-rendered pages
  static/       Browser assets
data/           Bundled medicine datasets
scripts/        Admin and data-maintenance scripts
tests/          Integration tests
```

## License

No license file is currently included. Add one before distributing or accepting outside contributions.

