## Backend Deployment (Vercel)

This backend is a FastAPI app deployed as a Vercel Python serverless function.

### Required Environment Variables

Set these in Vercel Project Settings -> Environment Variables:

- `MONGO_URI` (or `DATABASE_URL`): MongoDB connection string
- `SECRET_KEY`: JWT signing key used by auth

### Files Used by Vercel

- `vercel.json`: routes all requests to the Python function entrypoint
- `api/index.py`: exposes `app` for Vercel runtime
- `requirements.txt`: dependency installation for Vercel build

### Deploy Notes

1. Set the Vercel project root directory to `backend`.
2. Ensure environment variables are configured before the first production request.
3. Redeploy after any dependency or env var update.

### Local Run

```bash
uvicorn api.main:app --reload
```
