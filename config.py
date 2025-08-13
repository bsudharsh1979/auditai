import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # NVIDIA API Configuration
    NVIDIA_API_KEY = os.getenv('NVIDIA_API_KEY', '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')
    NVIDIA_BASE_URL = os.getenv('NVIDIA_BASE_URL', 'https://integrate.api.nvidia.com/v1')
    
    # Model Configuration
    MODEL_NAME = os.getenv('MODEL_NAME', 'nvidia/llama-3.3-nemotron-super-49b-v1.5')
    MODEL_TEMPERATURE = float(os.getenv('MODEL_TEMPERATURE', '0.6'))
    MODEL_TOP_P = float(os.getenv('MODEL_TOP_P', '0.95'))
    MODEL_MAX_TOKENS = int(os.getenv('MODEL_MAX_TOKENS', '4000'))
    
    # Application Settings
    APP_NAME = "AuditAI - Enterprise Risk Assessment"
    APP_VERSION = "1.0.0"
    APP_ICON = "🛡️"
    
    # Risk Categories
    RISK_CATEGORIES = [
        "Strategic",
        "Operational", 
        "Financial",
        "Compliance",
        "Reputational",
        "Cybersecurity",
        "Environmental",
        "Supply Chain"
    ]
    
    # Industries
    INDUSTRIES = [
        "Technology",
        "Healthcare",
        "Financial Services",
        "Manufacturing",
        "Retail",
        "Energy",
        "Telecommunications",
        "Real Estate",
        "Transportation",
        "Education",
        "Government",
        "Other"
    ]
    
    # Company Sizes
    COMPANY_SIZES = [
        "Small (1-50 employees)",
        "Medium (51-500 employees)",
        "Large (501-5000 employees)",
        "Enterprise (5000+ employees)"
    ]