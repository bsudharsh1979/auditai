# Deployment Guide for AuditAI

## Deploying to Streamlit Cloud (Recommended)

### Prerequisites
1. GitHub account
2. Streamlit Cloud account (free at https://streamlit.io/cloud)

### Step-by-Step Deployment

#### 1. Prepare Your Repository

1. Create a new GitHub repository (make it public)
2. Push your code to GitHub:
```bash
git init
git add .
git commit -m "Initial commit - AuditAI Risk Assessment Platform"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/auditai.git
git push -u origin main
```

#### 2. Configure Streamlit Cloud

1. Go to [Streamlit Cloud](https://share.streamlit.io/)
2. Click "New app"
3. Connect your GitHub account if not already connected
4. Select your repository: `YOUR_USERNAME/auditai`
5. Select branch: `main`
6. Main file path: `app.py`

#### 3. Add Secrets (Important!)

Before deploying, add your NVIDIA API key as a secret:

1. Click on "Advanced settings"
2. In the "Secrets" section, add:
```toml
NVIDIA_API_KEY = "your_actual_nvidia_api_key_here"
```

3. Click "Deploy!"

#### 4. Access Your App

Your app will be available at:
`https://YOUR_APP_NAME.streamlit.app`

The deployment process takes 2-3 minutes. You'll see the build logs in real-time.

## Local Development

### Running Locally

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create a `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

3. Edit `.env` and add your NVIDIA API key

4. Run the app:
```bash
streamlit run app.py
```

5. Open browser at `http://localhost:8501`

### Local Development Tips

- Use `streamlit run app.py --server.runOnSave true` for auto-reload
- Check logs with `streamlit run app.py --logger.level=debug`
- Clear cache with `streamlit cache clear`

## Environment Variables

The app uses these environment variables:

| Variable | Description | Required | Default |
|----------|-------------|----------|---------|
| NVIDIA_API_KEY | Your NVIDIA NIM API key | Yes | None |
| NVIDIA_BASE_URL | NVIDIA API endpoint | No | https://integrate.api.nvidia.com/v1 |
| MODEL_NAME | AI model to use | No | nvidia/llama-3.3-nemotron-super-49b-v1.5 |
| MODEL_TEMPERATURE | Model temperature (0-1) | No | 0.6 |
| MODEL_TOP_P | Model top_p parameter | No | 0.95 |

## Troubleshooting

### Common Issues

1. **"API key not found" error**
   - Ensure you've added the NVIDIA_API_KEY in Streamlit Cloud secrets
   - For local development, check your `.env` file

2. **"Module not found" error**
   - Make sure all dependencies are in `requirements.txt`
   - Use exact version numbers for stability

3. **App crashes or shows errors**
   - Check the Streamlit Cloud logs
   - Verify Python version compatibility (3.8+)

4. **Slow response times**
   - NVIDIA NIM API calls can take 10-30 seconds
   - Consider implementing caching for repeated queries

### Performance Optimization

1. Enable Streamlit caching:
   - Already implemented with `@st.cache_resource`
   - Caches the API client connection

2. Use session state:
   - Results are stored in `st.session_state`
   - Prevents re-generating same analysis

3. Optimize prompts:
   - Shorter, focused prompts generate faster
   - Reduce `max_tokens` if possible

## Security Best Practices

1. **Never commit API keys**
   - Use `.gitignore` to exclude `.env` files
   - Use Streamlit secrets or environment variables

2. **Rate limiting**
   - Consider implementing rate limiting for production
   - Monitor API usage to avoid exceeding quotas

3. **Input validation**
   - Sanitize company names before API calls
   - Limit input lengths to prevent abuse

4. **HTTPS only**
   - Streamlit Cloud provides HTTPS by default
   - For custom deployments, always use SSL

## Monitoring

### Streamlit Cloud Analytics

Streamlit Cloud provides built-in analytics:
- User sessions
- App performance
- Error tracking

Access via: Streamlit Cloud Dashboard → Your App → Analytics

### Custom Monitoring

For production deployments, consider adding:
- Error logging service (e.g., Sentry)
- API usage tracking
- User analytics (e.g., Google Analytics)

## Scaling Considerations

### For High Traffic

1. **Implement caching**
   - Cache common company analyses
   - Use Redis for persistent caching

2. **Queue system**
   - For heavy loads, implement async processing
   - Use Celery or similar for job queues

3. **Multiple API keys**
   - Rotate between multiple NVIDIA API keys
   - Implement load balancing

### Enterprise Deployment

For enterprise use:
1. Deploy on cloud platforms (AWS, GCP, Azure)
2. Use containerization (Docker)
3. Implement authentication (OAuth, SAML)
4. Add audit logging
5. Set up backup and disaster recovery

## Support

For deployment issues:
- Streamlit Cloud: https://docs.streamlit.io/
- NVIDIA NIM: https://docs.nvidia.com/nim/
- GitHub Issues: Create an issue in the repository

## Next Steps

After successful deployment:
1. Test all features thoroughly
2. Share the app URL with stakeholders
3. Gather feedback for improvements
4. Monitor usage and performance
5. Plan regular updates and maintenance