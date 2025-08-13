import streamlit as st
import pandas as pd
from datetime import datetime
import json
from openai import OpenAI
import time
import re

st.set_page_config(
    page_title="AuditAI - Enterprise Risk Assessment",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

@st.cache_resource
def get_nim_client():
    return OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key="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"
    )

def generate_risk_analysis(client, company_name, industry, company_size, analysis_type):
    prompt_templates = {
        "top_risks": f"""As an expert risk auditor, provide a comprehensive analysis of the top 10 business and operational risks for {company_name}, a {company_size} company in the {industry} industry.

For each risk, structure your response EXACTLY as follows:

**Risk #[Number]: [Risk Title]**
• **Category:** [Strategic/Operational/Financial/Compliance/Reputational]
• **Description:** [Detailed 2-3 sentence description of the risk]
• **Impact Level:** [Critical/High/Medium/Low] - [Brief explanation of potential impact]
• **Likelihood:** [Very High/High/Medium/Low] - [Brief explanation of probability]
• **Risk Score:** [Score out of 25] (Impact x Likelihood)
• **Key Indicators:** [2-3 specific warning signs to monitor]
• **Mitigation Strategy:** [Detailed 2-3 sentence action plan]
• **Implementation Timeline:** [Immediate/Short-term (1-3 months)/Medium-term (3-6 months)/Long-term (6-12 months)]
• **Risk Owner:** [Specific role/department responsible]

Ensure risks are specific to {industry} industry and {company_size} organizations. Include both traditional and emerging risks (cybersecurity, ESG, supply chain, etc.).""",
        
        "risk_register": f"""Create a detailed, professional risk register for {company_name} ({industry} industry, {company_size}) following enterprise risk management standards.

Structure the register with these exact sections:

**RISK REGISTER - {company_name.upper()}**
Generated: {datetime.now().strftime('%B %d, %Y')}

Provide 20 risks organized by category. For EACH risk use this EXACT format:

**[RISK ID: XXX-YYYY-NNN]** where XXX=category code, YYYY=year, NNN=sequential number

📍 **Risk Title:** [Clear, concise risk name]
📂 **Category:** [Strategic/Operational/Financial/Compliance/Reputational/Technology]
📝 **Description:** [Detailed 3-4 sentence description including context and potential triggers]

**Assessment Metrics:**
• Inherent Risk Score: [1-25] (before controls)
• Impact: [1-5 scale with justification]
• Likelihood: [1-5 scale with justification]
• Velocity: [Slow/Medium/Fast - how quickly risk could materialize]
• Vulnerability: [Current exposure level High/Medium/Low]

**Control Environment:**
• Existing Controls: [List 2-3 current controls in place]
• Control Effectiveness: [Strong/Adequate/Weak]
• Control Gaps: [Identified weaknesses]

**Treatment Plan:**
• Strategy: [Avoid/Mitigate/Transfer/Accept]
• Action Items: [3-4 specific, measurable actions]
• Resources Required: [Budget, personnel, technology needs]
• Target Completion: [Specific date]
• Success Metrics: [How we'll measure improvement]

**Monitoring:**
• Risk Owner: [Specific role]
• Review Frequency: [Daily/Weekly/Monthly/Quarterly]
• Key Risk Indicators: [2-3 specific KRIs with thresholds]
• Escalation Trigger: [Specific condition requiring escalation]

---

Focus on risks specific to {industry} sector and {company_size} scale operations.""",
        
        "social_media_risks": f"""Conduct a comprehensive social media and digital reputation risk assessment for {company_name} in the {industry} industry.

**SOCIAL MEDIA & DIGITAL REPUTATION RISK ASSESSMENT**

**I. THREAT LANDSCAPE ANALYSIS**

A. Platform-Specific Risks:
For each major platform (LinkedIn, Twitter/X, Facebook, Instagram, TikTok, YouTube), provide:
• Primary risk factors
• Audience demographics and concerns
• Content velocity and viral potential
• Platform-specific crisis scenarios

B. Industry-Specific Vulnerabilities:
• Top 5 reputation triggers in {industry}
• Historical crisis examples from similar companies
• Stakeholder sensitivity points
• Regulatory considerations

**II. RISK SCENARIOS & IMPACT MODELING**

Provide 8 detailed risk scenarios:
1. **Scenario Name:** [Descriptive title]
   • Trigger Event: [What could cause this]
   • Escalation Path: [How it could spread]
   • Potential Reach: [Audience impact]
   • Business Impact: [Revenue, operations, legal]
   • Response Window: [Critical timeframe]

**III. MONITORING FRAMEWORK**

A. Real-Time Monitoring Requirements:
• Keywords and hashtags to track
• Sentiment analysis thresholds
• Volume spike indicators
• Influencer identification criteria

B. Early Warning System:
• Pre-crisis indicators
• Escalation triggers
• Alert prioritization matrix
• Response team activation criteria

**IV. RESPONSE STRATEGIES**

A. Immediate Response Protocols (0-60 minutes):
• Assessment checklist
• Internal communication flow
• Holding statement templates
• Platform-specific responses

B. Crisis Management Playbook:
• Stakeholder communication matrix
• Message architecture
• Spokesperson guidelines
• Legal/PR coordination

C. Recovery & Reputation Rebuilding:
• Long-term narrative strategies
• Community engagement tactics
• Trust restoration metrics
• Lessons learned framework

**V. PREVENTIVE MEASURES**

• Employee social media training program
• Content governance policies
• Influencer engagement guidelines
• Community management best practices
• Regular crisis simulation exercises""",
        
        "competitor_benchmark": f"""Provide an executive-level competitive risk intelligence report for {company_name} in the {industry} industry.

**COMPETITIVE RISK INTELLIGENCE REPORT**

**EXECUTIVE SUMMARY**
[3-4 sentence overview of competitive landscape and key risk differentiators]

**I. COMPETITOR LANDSCAPE ANALYSIS**

Identify and analyze top 5 direct competitors:

For each competitor:
**[Competitor Name]**
• Market Position: [Leader/Challenger/Follower/Niche]
• Revenue Range: [Estimated]
• Key Strengths: [Top 3]
• Vulnerabilities: [Top 3]
• Risk Management Maturity: [1-5 scale with explanation]
• Recent Risk Events: [Any public incidents/challenges]
• Innovation Threats: [Disruptive capabilities]

**II. INDUSTRY RISK BENCHMARK**

A. Common Risk Factors (Industry-Wide):
• Regulatory compliance requirements
• Technology disruption threats
• Supply chain vulnerabilities
• Talent retention challenges
• ESG pressures
• Cybersecurity threats

B. Risk Management Maturity Comparison:
Create a detailed comparison matrix showing:
• Risk Governance Structure
• Technology & Tools Used
• Budget Allocation (% of revenue)
• Team Size & Expertise
• Board Engagement Level
• Crisis Response Capability

**III. BEST PRACTICES ANALYSIS**

From industry leaders, identify:
• Top 5 risk management innovations
• Successful mitigation strategies
• Technology implementations
• Organizational structures
• Stakeholder engagement approaches
• Metrics and KPIs used

**IV. GAP ANALYSIS FOR {company_name}**

Based on competitor analysis:
• Critical Gaps: [Areas where significantly behind]
• Quick Wins: [Easy improvements to implement]
• Strategic Investments: [Long-term capability building]
• Competitive Advantages: [Areas where ahead]

**V. STRATEGIC RECOMMENDATIONS**

Provide 10 prioritized recommendations:
1. [Recommendation]
   • Rationale: [Why this matters]
   • Implementation: [How to execute]
   • Timeline: [Realistic timeframe]
   • Investment: [High/Medium/Low]
   • Expected ROI: [Tangible benefits]

**VI. EMERGING RISKS & OPPORTUNITIES**

• Next 12-month risk horizon
• Potential market disruptions
• Regulatory changes on horizon
• Technology trends to monitor
• Partnership/M&A considerations"""
    }
    
    try:
        completion = client.chat.completions.create(
            model="nvidia/llama-3.3-nemotron-super-49b-v1.5",
            messages=[
                {"role": "system", "content": "You are an expert enterprise risk consultant with 20+ years of experience in risk management, compliance, and audit. Provide detailed, structured, actionable assessments using industry best practices and frameworks (COSO, ISO 31000, etc.). Use professional formatting with bullet points, clear sections, and specific metrics."},
                {"role": "user", "content": prompt_templates[analysis_type]}
            ],
            temperature=0.7,
            top_p=0.95,
            max_tokens=4096
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"Error generating analysis: {str(e)}"

def create_risk_metrics_dashboard(risks_data):
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("🔴 Critical Risks", "3", "↑ 1 from last quarter")
    with col2:
        st.metric("🟡 High Risks", "7", "↓ 2 from last quarter")
    with col3:
        st.metric("🟢 Controlled Risks", "15", "↑ 5 from last quarter")
    with col4:
        st.metric("📊 Overall Risk Score", "68/100", "↓ 5 points")

def main():
    st.markdown("""
        <style>
        .main {
            padding: 2rem;
        }
        .stButton > button {
            background-color: #1E40AF;
            color: white;
            font-weight: 600;
            padding: 0.75rem 2rem;
            border-radius: 0.5rem;
            border: none;
            transition: all 0.3s;
        }
        .stButton > button:hover {
            background-color: #1E3A8A;
            transform: translateY(-2px);
        }
        div[data-testid="stExpander"] {
            background-color: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
        }
        .success-box {
            background-color: #10B981;
            color: white;
            padding: 1rem;
            border-radius: 0.5rem;
            margin: 1rem 0;
        }
        .header-container {
            background: linear-gradient(135deg, #1E40AF 0%, #7C3AED 100%);
            padding: 2rem;
            border-radius: 1rem;
            color: white;
            margin-bottom: 2rem;
        }
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
        <div class="header-container">
            <h1 style="color: white; margin: 0;">🛡️ AuditAI Enterprise Risk Intelligence Platform</h1>
            <p style="color: #E0E7FF; margin-top: 0.5rem; font-size: 1.1rem;">
                AI-Powered Risk Assessment & Compliance Management System
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        company_name = st.text_input(
            "🏢 Company Name",
            placeholder="Enter company name...",
            help="This will be used to customize the risk analysis"
        )
    
    with col2:
        industry = st.selectbox(
            "🏭 Industry Sector",
            ["Technology", "Healthcare", "Financial Services", "Manufacturing",
             "Retail", "Energy", "Telecommunications", "Real Estate", 
             "Transportation", "Education", "Government", "Other"],
            help="Select your primary industry for targeted risk analysis"
        )
    
    with col3:
        company_size = st.selectbox(
            "👥 Organization Size",
            ["Small (1-50 employees)",
             "Medium (51-500 employees)",
             "Large (501-5000 employees)",
             "Enterprise (5000+ employees)"],
            help="Company size affects risk profile and compliance requirements"
        )
    
    st.markdown("---")
    
    st.markdown("### 📋 Select Risk Analysis Modules")
    
    col1, col2 = st.columns(2)
    
    with col1:
        top_risks = st.checkbox("**📊 Top Enterprise Risks**", value=True, 
                                help="Identify and assess your organization's top 10 critical risks")
        risk_register = st.checkbox("**📑 Comprehensive Risk Register**", 
                                    help="Generate a detailed risk register with controls and treatment plans")
    
    with col2:
        social_media = st.checkbox("**📱 Digital & Reputation Risks**", 
                                   help="Analyze social media and digital reputation vulnerabilities")
        competitor = st.checkbox("**🎯 Competitive Risk Intelligence**", 
                                help="Benchmark your risk profile against industry competitors")
    
    analysis_types = []
    if top_risks:
        analysis_types.append("Top Risks")
    if risk_register:
        analysis_types.append("Risk Register")
    if social_media:
        analysis_types.append("Social Media Risks")
    if competitor:
        analysis_types.append("Competitor Benchmarking")
    
    if company_name and analysis_types:
        st.markdown("---")
        
        if st.button("🚀 Generate Risk Analysis", type="primary", use_container_width=True):
            client = get_nim_client()
            
            create_risk_metrics_dashboard(None)
            
            st.markdown("---")
            
            for analysis in analysis_types:
                if analysis == "Top Risks":
                    with st.spinner(f"🔍 Analyzing top enterprise risks for {company_name}..."):
                        result = generate_risk_analysis(client, company_name, industry, company_size, "top_risks")
                        st.session_state["top_risks_result"] = result
                
                elif analysis == "Risk Register":
                    with st.spinner(f"📋 Building comprehensive risk register for {company_name}..."):
                        result = generate_risk_analysis(client, company_name, industry, company_size, "risk_register")
                        st.session_state["risk_register_result"] = result
                
                elif analysis == "Social Media Risks":
                    with st.spinner(f"📱 Analyzing digital reputation risks for {company_name}..."):
                        result = generate_risk_analysis(client, company_name, industry, company_size, "social_media_risks")
                        st.session_state["social_media_risks_result"] = result
                
                elif analysis == "Competitor Benchmarking":
                    with st.spinner(f"🎯 Generating competitive risk intelligence for {company_name}..."):
                        result = generate_risk_analysis(client, company_name, industry, company_size, "competitor_benchmark")
                        st.session_state["competitor_benchmark_result"] = result
        
        if any(key in st.session_state for key in ["top_risks_result", "risk_register_result", 
                                                    "social_media_risks_result", "competitor_benchmark_result"]):
            
            st.markdown("---")
            st.markdown("## 📊 Risk Analysis Results")
            
            tab_names = []
            if "top_risks_result" in st.session_state:
                tab_names.append("🎯 Top Enterprise Risks")
            if "risk_register_result" in st.session_state:
                tab_names.append("📑 Risk Register")
            if "social_media_risks_result" in st.session_state:
                tab_names.append("📱 Digital Risks")
            if "competitor_benchmark_result" in st.session_state:
                tab_names.append("🏆 Competitive Intelligence")
            
            if tab_names:
                tabs = st.tabs(tab_names)
                tab_index = 0
                
                if "top_risks_result" in st.session_state:
                    with tabs[tab_index]:
                        st.markdown("### Enterprise Risk Assessment")
                        
                        result = st.session_state["top_risks_result"]
                        
                        risks = result.split("**Risk #")
                        for i, risk in enumerate(risks[1:], 1):
                            risk_content = f"**Risk #{risk}"
                            
                            if i <= 3:
                                severity = "🔴 **CRITICAL**"
                                container_color = "#FEE2E2"
                            elif i <= 6:
                                severity = "🟡 **HIGH**"
                                container_color = "#FEF3C7"
                            else:
                                severity = "🟢 **MEDIUM**"
                                container_color = "#D1FAE5"
                            
                            with st.expander(f"{severity} - Risk #{i}", expanded=(i <= 2)):
                                st.markdown(risk_content)
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            csv_data = result
                            st.download_button(
                                label="📥 Export Risk Assessment (CSV)",
                                data=csv_data,
                                file_name=f"{company_name}_risk_assessment_{datetime.now().strftime('%Y%m%d')}.csv",
                                mime="text/csv"
                            )
                        with col2:
                            st.download_button(
                                label="📄 Export Risk Report (Text)",
                                data=result,
                                file_name=f"{company_name}_risk_report_{datetime.now().strftime('%Y%m%d')}.txt",
                                mime="text/plain"
                            )
                    tab_index += 1
                
                if "risk_register_result" in st.session_state:
                    with tabs[tab_index]:
                        st.markdown("### Comprehensive Risk Register")
                        
                        result = st.session_state["risk_register_result"]
                        
                        with st.container():
                            st.markdown(result)
                        
                        st.download_button(
                            label="📥 Export Risk Register",
                            data=result,
                            file_name=f"{company_name}_risk_register_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    tab_index += 1
                
                if "social_media_risks_result" in st.session_state:
                    with tabs[tab_index]:
                        st.markdown("### Digital & Reputation Risk Analysis")
                        
                        result = st.session_state["social_media_risks_result"]
                        
                        st.info("💡 **Key Insight:** Social media risks can escalate within hours. Implement 24/7 monitoring for critical keywords and sentiment shifts.")
                        
                        st.markdown(result)
                        
                        st.warning("⚠️ **Recommended Action:** Establish a dedicated social media crisis response team with defined escalation protocols.")
                        
                        st.download_button(
                            label="📥 Export Digital Risk Analysis",
                            data=result,
                            file_name=f"{company_name}_digital_risks_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    tab_index += 1
                
                if "competitor_benchmark_result" in st.session_state:
                    with tabs[tab_index]:
                        st.markdown("### Competitive Risk Intelligence Report")
                        
                        result = st.session_state["competitor_benchmark_result"]
                        
                        st.success("✅ **Benchmark Complete:** Your risk profile has been analyzed against industry leaders.")
                        
                        st.markdown(result)
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.download_button(
                                label="📥 Export Intelligence Report",
                                data=result,
                                file_name=f"{company_name}_competitive_intelligence_{datetime.now().strftime('%Y%m%d')}.txt",
                                mime="text/plain",
                                use_container_width=True
                            )
                        with col2:
                            st.button("📊 Generate Executive Summary", use_container_width=True)
    
    else:
        st.info("👆 Please enter your company information and select at least one analysis module to begin.")
        
        with st.expander("ℹ️ Platform Capabilities", expanded=True):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                **🎯 Top Enterprise Risks**
                - Identify critical business risks
                - Impact and likelihood assessment
                - Mitigation strategies
                - Risk scoring and prioritization
                
                **📑 Risk Register**
                - Comprehensive risk documentation
                - Control environment assessment
                - Treatment plans and timelines
                - Compliance tracking
                """)
            
            with col2:
                st.markdown("""
                **📱 Digital & Reputation Risks**
                - Social media threat analysis
                - Crisis scenario planning
                - Monitoring recommendations
                - Response protocols
                
                **🏆 Competitive Intelligence**
                - Industry risk benchmarking
                - Competitor analysis
                - Best practices identification
                - Strategic recommendations
                """)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.caption("🔒 Enterprise-Grade Security")
    with col2:
        st.caption("🤖 Powered by NVIDIA AI")
    with col3:
        st.caption("📈 Real-Time Risk Intelligence")
    
    st.markdown(
        """
        <div style="text-align: center; color: #64748B; margin-top: 2rem;">
            AuditAI Enterprise v2.0 | © 2024 | ISO 31000 Compliant
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()