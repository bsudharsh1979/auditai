# 🛡️ AuditAI - Enterprise Risk Intelligence Platform

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://auditai.streamlit.app)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

AuditAI is an AI-powered enterprise risk assessment platform that leverages NVIDIA's advanced language models to provide comprehensive risk analysis, compliance management, and competitive intelligence for organizations of all sizes.

## Features

- **Top Risk Identification**: Automatically identify and assess the top 10 business and operational risks for any company
- **Risk Register Generation**: Create comprehensive risk registers with detailed categorization and treatment plans
- **Social Media Risk Analysis**: Analyze potential social media and reputation risks with monitoring recommendations
- **Competitor Benchmarking**: Compare risk management practices with industry competitors and identify best practices
- **AI-Powered Insights**: Powered by NVIDIA's Llama 3.3 Nemotron model for advanced risk analysis

## Live Demo

Access the live application at: [Your Streamlit URL will appear here after deployment]

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/auditai.git
cd auditai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Usage

1. **Enter Company Information**: 
   - Input the company name in the sidebar
   - Select the industry sector
   - Choose company size

2. **Select Analysis Types**:
   - Top Risks
   - Risk Register
   - Social Media Risks
   - Competitor Benchmarking

3. **Generate Analysis**: Click the "Generate Analysis" button for each selected analysis type

4. **Review Results**: Navigate through tabs to view different risk analyses

5. **Export Data**: Download risk registers as CSV files for further processing

## Technology Stack

- **Frontend**: Streamlit
- **AI Model**: NVIDIA Llama 3.3 Nemotron (via NVIDIA NIM)
- **Language**: Python 3.8+
- **Key Libraries**: OpenAI Python client, Pandas

## API Configuration

The application uses NVIDIA's NIM API for AI-powered insights. The API is pre-configured for demo purposes.

For production use, you should:
1. Obtain your own NVIDIA API key from [NVIDIA AI](https://www.nvidia.com/en-us/ai/)
2. Store the API key securely using environment variables
3. Update the configuration in `app.py`

## Security Considerations

- Never commit API keys to version control
- Use environment variables for sensitive configuration
- Implement rate limiting for production deployments
- Add authentication for enterprise use

## Deployment on Streamlit Cloud

1. Fork this repository
2. Connect your GitHub account to Streamlit Cloud
3. Deploy the app from your forked repository
4. Add your NVIDIA API key in Streamlit Cloud secrets

## Features Roadmap

- [ ] PDF report generation
- [ ] Historical risk tracking
- [ ] Integration with compliance frameworks (SOC2, ISO 27001)
- [ ] Real-time social media monitoring
- [ ] Custom risk scoring algorithms
- [ ] Multi-language support
- [ ] API endpoints for integration

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- NVIDIA for providing the NIM API and Llama 3.3 Nemotron model
- Streamlit for the web application framework
- The open-source community for continuous support

## Support

For issues, questions, or suggestions, please open an issue in the GitHub repository.

## Disclaimer

This tool provides AI-generated risk assessments for informational purposes only. Always consult with qualified risk management professionals for critical business decisions.

---

**Built with** ❤️ **using NVIDIA NIM and Streamlit**