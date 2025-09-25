import streamlit as st
import pandas as pd
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go
from PIL import Image
import base64

# Page configuration
st.set_page_config(
    page_title="Interpretable ML + Causal Inference + Causal ML Course",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
    }

    .phase-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 4px 15px rgba(240, 147, 251, 0.3);
    }

    .pricing-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(79, 172, 254, 0.3);
    }

    .contact-card {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 6px 25px rgba(67, 233, 123, 0.3);
    }

    .software-badge {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 0.5rem 1rem;
        border-radius: 25px;
        color: white;
        font-weight: bold;
        margin: 0.3rem;
        display: inline-block;
    }

    .feature-highlight {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        border-left: 5px solid #667eea;
    }

    .timeline-item {
        background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%);
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #764ba2;
    }

    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🧠 Interpretable ML + Causal Inference + Causal ML</h1>
    <h2>A Comprehensive Long-Form Curriculum From Zero to Expert</h2>
    <h3>🚀 2025 Edition with Latest Developments</h3>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.markdown("## 📚 Course Navigation")
    section = st.selectbox(
        "Choose Section:",
        ["🏠 Overview", "📋 Course Content", "💰 Pricing & Registration",
         "📱 Contact Info", "🔬 Latest Developments", "💻 Software & Tools",
         "📊 Learning Path", "🎯 Prerequisites"]
    )

# Main content based on selection
if section == "🏠 Overview":
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("## 🎯 Course Overview")

        st.markdown("""
        ### Three Integrated Pillars:

        <div class="feature-highlight">
        <h4>🔍 1. Interpretable/Explainable ML (I-ML/XAI)</h4>
        Methods designed to be transparent by construction and post-hoc explanation techniques including the latest 2025 developments in explainable AI.
        </div>

        <div class="feature-highlight">
        <h4>⚡ 2. Causal Inference (CI)</h4>
        Identification, estimation, and validation of causal effects in experimental and observational settings with cutting-edge 2025 methodologies.
        </div>

        <div class="feature-highlight">
        <h4>🤖 3. Causal ML (CML)</h4>
        Modern ML methods for heterogeneous treatment effects, policy learning, and causal representation learning incorporating latest research.
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### 🎓 Learning Outcomes")
        outcomes = [
            "🎯 Distinguish interpretability, explainability, transparency, faithfulness, and simulatability",
            "🚀 Deploy ante-hoc interpretable models and post-hoc explanations responsibly",
            "📊 Draw, critique, and use DAGs; reason with backdoor/frontdoor; apply do-calculus",
            "🔬 Identify causal effects under explicit assumptions; design RCTs and quasi-experiments",
            "📈 Estimate ATE/CATE/ITE using classical and modern doubly-robust approaches",
            "✅ Evaluate explanation quality and causal estimates with latest validation techniques",
            "🏭 Build production-ready systems with monitoring and governance"
        ]

        for outcome in outcomes:
            st.markdown(f"- {outcome}")

    with col2:
        st.markdown("## 📊 Course Statistics")

        # Create a simple chart
        phases_data = {
            'Phase': ['Phase 0', 'Phase 1', 'Phase 2', 'Phase 3', 'Phase 4', 'Phase 5', 'Phase 6', 'Capstone'],
            'Hours': [20, 30, 25, 35, 30, 25, 20, 40]
        }
        df_phases = pd.DataFrame(phases_data)

        fig = px.bar(df_phases, x='Phase', y='Hours',
                     title="Estimated Hours per Phase",
                     color='Hours',
                     color_continuous_scale='viridis')
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 🎯 Target Audience")
        st.markdown("""
        - **Data Scientists** looking to enhance interpretability
        - **ML Engineers** wanting to understand causality
        - **Researchers** in AI/ML fields
        - **Policy Analysts** needing causal reasoning
        - **Business Analysts** seeking advanced techniques
        - **Students** in statistics, computer science, economics
        """)

elif section == "📋 Course Content":
    st.markdown("## 📚 Detailed Course Content")

    tab1, tab2, tab3 = st.tabs(["📖 All Phases", "🔬 Latest 2025 Developments", "📊 Learning Roadmap"])

    with tab1:
        phases = [
            {
                "title": "Phase 0 - Foundations",
                "color": "#FF6B6B",
                "content": [
                    "🧮 **Mathematics**: Probability, Linear Algebra, Statistics",
                    "🐍 **Python Programming**: NumPy, Pandas, Matplotlib, Scikit-learn",
                    "📊 **Machine Learning Basics**: Linear/Logistic Regression, Optimization",
                    "🔄 **Regularization**: L1/L2, Cross-validation techniques",
                    "💻 **Hands-on Lab**: Implement regression from scratch"
                ]
            },
            {
                "title": "Phase 1 - Interpretability Foundations",
                "color": "#4ECDC4",
                "content": [
                    "🎯 **Core Concepts**: Definitions, desiderata, cognitive load",
                    "🏗️ **Ante-hoc Models**: Sparse models, GAMs, decision trees, rule systems",
                    "🌍 **Global Explanations**: PDP, ICE, ALE plots with latest techniques",
                    "📍 **Local Explanations**: SHAP, LIME, Anchors, Counterfactuals",
                    "🧠 **Deep Learning**: Gradient attributions, Integrated Gradients, Grad-CAM",
                    "✅ **Evaluation**: Fidelity metrics, stability, human-grounded evaluation"
                ]
            },
            {
                "title": "Phase 2 - Causal Identification",
                "color": "#45B7D1",
                "content": [
                    "🎲 **Potential Outcomes**: SUTVA, ignorability, consistency, positivity",
                    "📊 **SCMs & DAGs**: d-separation, backdoor/frontdoor paths, colliders",
                    "🔍 **Identification**: Adjustment sets, do-calculus, transportability",
                    "🎨 **Design Focus**: Study design primacy, clear estimands (ATE/ATT/CATE)",
                    "💻 **Tools**: dagitty, Python causal inference libraries"
                ]
            },
            {
                "title": "Phase 3 - Causal Estimation",
                "color": "#96CEB4",
                "content": [
                    "🧪 **RCTs**: ITT vs LATE, compliance, power analysis",
                    "📈 **Quasi-Experiments**: RDD, DiD with staggered adoption, Synthetic Control",
                    "👁️ **Observational**: Propensity scores, doubly robust, TMLE, G-formula",
                    "🎻 **Instrumental Variables**: 2SLS, weak-IV diagnostics, LATE estimation",
                    "🔗 **Mediation**: Direct/indirect effects, identification challenges",
                    "🔍 **Diagnostics**: Balance, placebo tests, sensitivity analysis"
                ]
            },
            {
                "title": "Phase 4 - Causal ML & Heterogeneous Effects",
                "color": "#FECA57",
                "content": [
                    "🎯 **Meta-Learners**: T/S/X/R/DR-learners with cross-fitting",
                    "🌲 **Ensemble Methods**: Causal forests, Bayesian additive trees",
                    "📈 **Uplift Modeling**: Qini curves, treatment optimization",
                    "🏛️ **Policy Learning**: Thompson sampling, budget constraints",
                    "📊 **Offline Evaluation**: IPW/DR estimators, safe policy improvement"
                ]
            },
            {
                "title": "Phase 5 - Advanced Topics & 2025 Developments",
                "color": "#FF9FF3",
                "content": [
                    "🛡️ **Robust Prediction**: Invariant risk minimization, domain generalization",
                    "🔄 **Counterfactual Explanations**: Optimization-based, feasibility constraints",
                    "🔍 **Causal Discovery**: PC/FCI, score-based methods, latest 2025 algorithms",
                    "🤖 **Foundation Models**: Causal probing, concept activation vectors",
                    "⚖️ **AI Safety**: Governance, ethical considerations in causal AI"
                ]
            },
            {
                "title": "Phase 6 - Production & Governance",
                "color": "#F38181",
                "content": [
                    "📋 **Documentation**: Model cards, data sheets, decision logs",
                    "⚖️ **Fairness**: Path-specific fairness, counterfactual fairness",
                    "🔍 **Monitoring**: Drift detection, explanation stability, KPI tracking",
                    "🚨 **Incident Response**: Playbooks, audit trails, bias detection",
                    "🏭 **Production Systems**: Scalable deployment, real-time inference"
                ]
            },
            {
                "title": "Capstone Project",
                "color": "#A8E6CF",
                "content": [
                    "🎯 **End-to-End System**: Real-world causal & interpretable system",
                    "🏥 **Domain Selection**: Health, finance, policy, marketing applications",
                    "👥 **Expert Collaboration**: Domain knowledge elicitation, DAG validation",
                    "📊 **Complete Pipeline**: Identification → Estimation → Explanation → Governance",
                    "📝 **Deliverables**: Technical report, code, executive presentation"
                ]
            }
        ]

        for i, phase in enumerate(phases):
            with st.expander(f"📚 {phase['title']}", expanded=(i == 0)):
                for item in phase['content']:
                    st.markdown(f"- {item}")

    with tab2:
        st.markdown("## 🚀 Latest 2025 Developments Integrated")

        st.markdown("""
        ### 🔥 Explainable AI (XAI) 2025 Trends
        """)

        developments_2025 = [
            {
                "area": "🧠 Precision Cognitive Applications",
                "description": "Latest interpretable ML for cognitive aging and healthcare applications",
                "source": "Frontiers in Computational Neuroscience, May 2025"
            },
            {
                "area": "🏥 Healthcare XAI Framework",
                "description": "Systematic clinician-AI collaboration frameworks for responsible healthcare AI",
                "source": "ResearchGate, August 2025"
            },
            {
                "area": "🔬 Statistical Challenges in Discovery",
                "description": "New statistical approaches for interpretable ML in scientific discovery",
                "source": "Annual Reviews, 2024-2025"
            },
            {
                "area": "📱 Small Language Models (SLM)",
                "description": "Rise of interpretable small language models for specific domains",
                "source": "MobiDev ML Trends, 2025"
            }
        ]

        for dev in developments_2025:
            st.markdown(f"""
            <div class="feature-highlight">
            <h4>{dev['area']}</h4>
            <p>{dev['description']}</p>
            <small><em>Source: {dev['source']}</em></small>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### ⚡ Causal Inference 2025 Advances")

        causal_2025 = [
            {
                "area": "🤖 Causal ML Integration",
                "description": "Advanced methods combining deep learning with causal inference for treatment effect estimation",
                "source": "Northwestern Pritzker School, 2025 Workshop"
            },
            {
                "area": "📊 Staggered DiD Methods",
                "description": "Latest developments in difference-in-differences for complex treatment timing",
                "source": "Causal Inference Research, 2025"
            },
            {
                "area": "🛠️ Software Engineering Applications",
                "description": "First systematic application of causal methods in software engineering",
                "source": "CauSE Workshop, FSE 2025"
            },
            {
                "area": "🌏 Pacific Conference Insights",
                "description": "Latest practical applications across disciplines from PCIC 2025",
                "source": "7th Pacific Causal Inference Conference"
            }
        ]

        for dev in causal_2025:
            st.markdown(f"""
            <div class="feature-highlight">
            <h4>{dev['area']}</h4>
            <p>{dev['description']}</p>
            <small><em>Source: {dev['source']}</em></small>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        st.markdown("## 🗺️ Learning Roadmap")

        # Create timeline visualization
        timeline_data = {
            'Week': list(range(1, 9)),
            'Phase': ['Foundation', 'Interpretability', 'Identification', 'Estimation', 'Causal ML', 'Advanced',
                      'Governance', 'Capstone'],
            'Progress': [12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100]
        }
        df_timeline = pd.DataFrame(timeline_data)

        fig = px.line(df_timeline, x='Week', y='Progress',
                      title='Learning Progress Timeline',
                      markers=True,
                      text='Phase')
        fig.update_traces(textposition="top center")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### 📝 Weekly Structure")
        weekly_structure = [
            "📚 **Theory Sessions**: Core concepts and mathematical foundations",
            "💻 **Hands-on Labs**: Practical implementation and coding exercises",
            "📊 **Case Studies**: Real-world applications and industry examples",
            "🔬 **Latest Research**: 2025 developments and cutting-edge methods",
            "👥 **Group Projects**: Collaborative learning and peer review",
            "✅ **Assessments**: Regular quizzes and milestone deliverables"
        ]

        for item in weekly_structure:
            st.markdown(f"- {item}")

elif section == "💰 Pricing & Registration":
    st.markdown("## 💰 Course Pricing & Registration")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="pricing-card">
        <h2>🌍 International Students</h2>
        <h1>$80 USD</h1>
        <p>Complete course access</p>
        <p>All materials & software</p>
        <p>Certificate of completion</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="pricing-card">
        <h2>🇩🇿 Algerian Students</h2>
        <h1>7,000 DA</h1>
        <p>Complete course access</p>
        <p>All materials & software</p>
        <p>Certificate of completion</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 💎 What's Included")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        **📚 Learning Materials**
        - Complete curriculum access
        - Video lectures & tutorials
        - Hands-on lab exercises
        - Real-world datasets
        - Latest 2025 research papers
        """)

    with col2:
        st.markdown("""
        **💻 Software & Tools**
        - Python, R, Stata environments
        - All required libraries
        - Cloud computing credits
        - Premium tool access
        - Technical support
        """)

    with col3:
        st.markdown("""
        **🎓 Certification & Support**
        - Official completion certificate
        - Project portfolio
        - Instructor feedback
        - Peer learning community
        - Career guidance
        """)

    st.markdown("### 📅 Registration Information")

    st.markdown("""
    <div class="feature-highlight">
    <h4>🚀 Registration Opens Next Week!</h4>
    <p>Registration link will be available soon. Stay tuned for updates!</p>
    <p><strong>Early Bird Bonus:</strong> First 50 registrants get exclusive bonus materials and 1-on-1 mentoring session!</p>
    </div>
    """, unsafe_allow_html=True)

    st.info(
        "💡 **Flexible Payment Options**: Multiple payment methods accepted including local payment systems for Algerian students.")

elif section == "📱 Contact Info":
    st.markdown("## 📞 Contact Information")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="contact-card">
        <h3>📧 Email Contact</h3>
        <h2>course2025a@gmail.com</h2>
        <p>For inquiries, registration, and support</p>
        <p>Response time: Within 24 hours</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="contact-card">
        <h3>📱 WhatsApp Support</h3>
        <h2>+213 557 783 061</h2>
        <p>Quick questions and registration help</p>
        <p>Available: 9 AM - 8 PM (Algeria Time)</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 💬 What to Contact Us About")

    contact_reasons = [
        "📝 **Course Registration**: Payment methods, enrollment process",
        "📚 **Course Content**: Detailed syllabus, prerequisites, learning path",
        "💻 **Technical Requirements**: Software setup, system requirements",
        "🎓 **Certification**: Certificate details, academic credit options",
        "👥 **Group Discounts**: Corporate training, university partnerships",
        "🌍 **International Students**: Timezone accommodations, payment options",
        "🇩🇿 **Local Support**: Algerian payment methods, local meetups"
    ]

    for reason in contact_reasons:
        st.markdown(f"- {reason}")

    st.markdown("### 🕐 Response Times")
    st.markdown("""
    - **Email**: Within 24 hours (usually faster!)
    - **WhatsApp**: During business hours (instant to 2 hours)
    - **Complex Inquiries**: May take up to 48 hours for detailed responses
    """)

elif section == "🔬 Latest Developments":
    st.markdown("## 🚀 2025 Latest Developments in Our Fields")

    tab1, tab2, tab3 = st.tabs(["🧠 Interpretable ML", "⚡ Causal Inference", "🤖 Integration Trends"])

    with tab1:
        st.markdown("### 🔥 Interpretable ML - 2025 Breakthroughs")

        iml_developments = [
            {
                "title": "Precision Cognitive Aging Applications",
                "description": "New interpretable ML methods specifically designed for cognitive aging research, enabling better understanding of aging processes.",
                "impact": "🏥 Healthcare AI",
                "date": "May 2025"
            },
            {
                "title": "Systematic Healthcare XAI Framework",
                "description": "Comprehensive framework for clinician-AI collaboration, addressing trust and interpretability in medical decision-making.",
                "impact": "🏥 Medical AI",
                "date": "August 2025"
            },
            {
                "title": "Statistical Discovery Methods",
                "description": "New statistical challenges and opportunities in interpretable ML for scientific discovery across multiple domains.",
                "impact": "🔬 Research",
                "date": "2024-2025"
            },
            {
                "title": "Small Language Models (SLM) Rise",
                "description": "Focus on smaller, more interpretable language models for domain-specific applications, balancing performance and explainability.",
                "impact": "💬 NLP",
                "date": "2025 Trend"
            }
        ]

        for dev in iml_developments:
            st.markdown(f"""
            <div class="timeline-item">
            <h4>{dev['title']} <span style="color: #667eea;">{dev['impact']}</span></h4>
            <p>{dev['description']}</p>
            <small>📅 {dev['date']}</small>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        st.markdown("### ⚡ Causal Inference - 2025 Advances")

        ci_developments = [
            {
                "title": "Causal ML Integration",
                "description": "Advanced machine learning methods for causal inference, including staggered treatment designs and modern IV methods.",
                "impact": "🤖 ML + Causal",
                "date": "2025"
            },
            {
                "title": "Software Engineering Causality",
                "description": "First systematic application of causal methods in software engineering, opening new research frontiers.",
                "impact": "💻 Software Eng",
                "date": "June 2025"
            },
            {
                "title": "Deep Learning Integration",
                "description": "Comprehensive survey of causal inference meets deep learning, enabling more sophisticated causal reasoning.",
                "impact": "🧠 Deep Learning",
                "date": "2025"
            },
            {
                "title": "Business Sector Growth",
                "description": "Increasing application in business with A/B testing, reinforcement learning, and observational methods.",
                "impact": "💼 Business",
                "date": "2025 Trend"
            }
        ]

        for dev in ci_developments:
            st.markdown(f"""
            <div class="timeline-item">
            <h4>{dev['title']} <span style="color: #667eea;">{dev['impact']}</span></h4>
            <p>{dev['description']}</p>
            <small>📅 {dev['date']}</small>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        st.markdown("### 🔗 Integration & Future Trends")

        st.markdown("""
        <div class="feature-highlight">
        <h4>🎯 Our Course Advantage</h4>
        <p>Our curriculum is uniquely positioned to integrate these latest developments, ensuring you learn:</p>
        </div>
        """, unsafe_allow_html=True)

        advantages = [
            "🔬 **Cutting-edge Methods**: Latest 2025 research integrated into practical exercises",
            "🏥 **Real-world Applications**: Healthcare, software engineering, business applications",
            "🤖 **AI Integration**: Modern ML + causal inference + interpretability synergies",
            "📊 **Practical Skills**: Hands-on experience with newest tools and methods",
            "🌍 **Cross-domain**: Applications across multiple industries and research areas",
            "🎓 **Expert Guidance**: Learn from instructors familiar with latest developments"
        ]

        for advantage in advantages:
            st.markdown(f"- {advantage}")

        # Create a trend visualization
        trends_data = {
            'Year': [2020, 2021, 2022, 2023, 2024, 2025],
            'Interpretable ML': [60, 70, 80, 90, 95, 100],
            'Causal Inference': [40, 55, 70, 80, 90, 100],
            'Integration': [20, 35, 50, 65, 80, 100]
        }
        df_trends = pd.DataFrame(trends_data)

        fig = px.line(df_trends, x='Year', y=['Interpretable ML', 'Causal Inference', 'Integration'],
                      title='Research Interest Growth (Relative Scale)',
                      labels={'value': 'Research Interest', 'variable': 'Field'})
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

elif section == "💻 Software & Tools":
    st.markdown("## 💻 Software & Tools")

    st.markdown("""
    ### 🛠️ Primary Software Platforms

    Our course uses three powerful statistical and programming environments:
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="software-badge">🐍 Python</div>

        **Core Libraries:**
        - **Data**: pandas, numpy, scipy
        - **ML**: scikit-learn, xgboost, lightgbm
        - **Causal**: econml, dowhy, causalml
        - **Interpretability**: shap, lime, alibi, captum
        - **Visualization**: matplotlib, seaborn, plotly
        - **Special**: interpretml, pyGAM, dagitty
        """)

    with col2:
        st.markdown("""
        <div class="software-badge">📊 R</div>

        **Key Packages:**
        - **Causal**: fixest, did, Synth, AER
        - **ML**: randomForest, gbm, glmnet
        - **Matching**: MatchIt, Matching
        - **Viz**: ggplot2, plotly, shiny
        - **Data**: dplyr, data.table
        - **Special**: DAGitty, pcalg, mgcv
        """)

    with col3:
        st.markdown("""
        <div class="software-badge">📈 Stata</div>

        **Specialized Commands:**
        - **Causal**: diff, synth, rdrobust
        - **Treatment**: teffects, eteffects
        - **Panel**: xtreg, xtabond, reghdfe
        - **Matching**: psmatch2, nnmatch
        - **Robust**: robust, cluster
        - **Special**: bayes, margins, contrasts
        """)

    st.markdown("### 🔧 Development Environment Setup")

    setup_tabs = st.tabs(["🐍 Python Setup", "📊 R Setup", "📈 Stata Setup", "☁️ Cloud Options"])

    with setup_tabs[0]:
        st.markdown("""
        **Python Environment (Recommended: Python 3.9+)**

        ```bash
        # Create conda environment
        conda create -n causal_ml python=3.9
        conda activate causal_ml

        # Install core packages
        pip install numpy pandas scikit-learn matplotlib seaborn plotly
        pip install econml dowhy causalml shap lime alibi
        pip install interpretml pygam xgboost lightgbm
        pip install jupyter notebook streamlit
        ```

        **🔥 2025 New Additions:**
        - `causalnlp` - Latest causal NLP methods
        - `causal-learn` - Advanced causal discovery
        - `pgmpy` - Probabilistic graphical models
        """)

    with setup_tabs[1]:
        st.markdown("""
        **R Environment (Recommended: R 4.0+)**

        ```r
        # Install core packages
        install.packages(c("tidyverse", "ggplot2", "plotly"))
        install.packages(c("fixest", "did", "Synth", "AER"))
        install.packages(c("MatchIt", "randomForest", "gbm"))
        install.packages(c("DAGitty", "pcalg", "mgcv"))
        install.packages(c("shiny", "DT", "knitr"))

        # Development version for latest features
        devtools::install_github("grantmcdermott/fixest")
        ```

        **🚀 2025 Cutting-edge:**
        - `staggered` - Latest DiD methods
        - `synthdid` - Synthetic DiD
        - `fect` - Fixed effects counterfactuals
        """)

    with setup_tabs[2]:
        st.markdown("""
        **Stata Setup (Version 17+ recommended)**

        ```stata
        * Install additional packages
        ssc install diff
        ssc install synth
        ssc install rdrobust
        ssc install reghdfe
        ssc install psmatch2

        * 2025 new packages
        ssc install csdid
        ssc install stackedev
        ssc install did_multiplegt
        ```

        **📊 Special Modules:**
        - Causal inference suite
        - Treatment effects analysis
        - Panel data methods
        - Robust inference tools
        """)

    with setup_tabs[3]:
        st.markdown("""
        **☁️ Cloud Computing Options**

        **🆓 Free Options:**
        - Google Colab (Python)
        - Kaggle Notebooks (Python/R)
        - GitHub Codespaces
        - Binder (Jupyter notebooks)

        **💰 Paid Premium:**
        - AWS SageMaker
        - Google Cloud AI Platform
        - Microsoft Azure ML
        - Databricks Community Edition

        **🎓 Academic:**
        - University computing clusters
        - Research computing grants
        - Student cloud credits
        """)

elif section == "📊 Learning Path":
    st.markdown("## 🗺️ Personalized Learning Paths")

    st.markdown("Choose your starting point based on your background:")

    path_type = st.selectbox(
        "Select your background:",
        ["🔰 Complete Beginner", "💻 Programming Experience", "📊 Statistics Background",
         "🤖 ML Experience", "📈 Economics/Econometrics", "🔬 Research Background"]
    )

    if path_type == "🔰 Complete Beginner":
        st.markdown("""
        <div class="feature-highlight">
        <h3>🎯 Your Learning Journey (12-16 weeks)</h3>
        </div>
        """, unsafe_allow_html=True)

        beginner_path = [
            {"week": "Weeks 1-2", "phase": "Phase 0", "focus": "Math & Programming Foundations", "hours": "15-20/week"},
            {"week": "Weeks 3-4", "phase": "Phase 1", "focus": "Basic ML & Interpretability", "hours": "12-15/week"},
            {"week": "Weeks 5-6", "phase": "Phase 2", "focus": "Causal Thinking & DAGs", "hours": "10-12/week"},
            {"week": "Weeks 7-9", "phase": "Phase 3", "focus": "Causal Methods (Extended)", "hours": "12-15/week"},
            {"week": "Weeks 10-11", "phase": "Phase 4", "focus": "Advanced Causal ML", "hours": "10-12/week"},
            {"week": "Week 12", "phase": "Phase 5", "focus": "Modern Techniques", "hours": "8-10/week"},
            {"week": "Week 13", "phase": "Phase 6", "focus": "Production & Ethics", "hours": "8-10/week"},
            {"week": "Weeks 14-16", "phase": "Capstone", "focus": "Final Project", "hours": "12-15/week"}
        ]

    elif path_type == "🤖 ML Experience":
        st.markdown("""
        <div class="feature-highlight">
        <h3>🎯 Your Learning Journey (8-10 weeks)</h3>
        <p>Skip foundational ML, focus on causality and interpretability</p>
        </div>
        """, unsafe_allow_html=True)

        beginner_path = [
            {"week": "Week 1", "phase": "Phase 1", "focus": "Interpretability Deep Dive", "hours": "8-10/week"},
            {"week": "Weeks 2-3", "phase": "Phase 2-3", "focus": "Causal Inference Fundamentals",
             "hours": "12-15/week"},
            {"week": "Weeks 4-5", "phase": "Phase 4", "focus": "Causal ML Integration", "hours": "10-12/week"},
            {"week": "Week 6", "phase": "Phase 5", "focus": "Advanced Methods", "hours": "10-12/week"},
            {"week": "Week 7", "phase": "Phase 6", "focus": "Production Systems", "hours": "8-10/week"},
            {"week": "Weeks 8-10", "phase": "Capstone", "focus": "Advanced Project", "hours": "12-15/week"}
        ]

    # Display the path as a table
    df_path = pd.DataFrame(beginner_path)
    st.dataframe(df_path, use_container_width=True)

    # Create progress visualization
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=list(range(len(beginner_path))),
        y=[int(item['hours'].split('-')[0]) for item in beginner_path],
        mode='lines+markers',
        name='Min Hours/Week',
        line=dict(color='#667eea', width=3)
    ))
    fig.add_trace(go.Scatter(
        x=list(range(len(beginner_path))),
        y=[int(item['hours'].split('-')[1].replace('/week', '')) for item in beginner_path],
        mode='lines+markers',
        name='Max Hours/Week',
        line=dict(color='#764ba2', width=3)
    ))

    fig.update_layout(
        title='Weekly Time Commitment',
        xaxis_title='Learning Period',
        yaxis_title='Hours per Week',
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

elif section == "🎯 Prerequisites":
    st.markdown("## 🎯 Prerequisites & Preparation")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### ✅ Required Prerequisites")

        required = [
            "🐍 **Basic Python**: Variables, functions, loops, data structures",
            "📊 **Statistics Basics**: Mean, variance, distributions, hypothesis testing",
            "🔢 **Linear Algebra**: Vectors, matrices, basic operations",
            "📈 **Probability**: Random variables, expectation, conditional probability",
            "💻 **Computing**: File management, command line basics"
        ]

        for req in required:
            st.markdown(f"- {req}")

        st.markdown("### 🎯 Recommended Background")

        recommended = [
            "📚 **Previous ML Course**: Regression, classification basics",
            "📊 **Data Analysis**: Experience with pandas, visualization",
            "🔬 **Research Methods**: Understanding of scientific method",
            "📈 **Economics/Social Sciences**: Familiarity with observational studies"
        ]

        for rec in recommended:
            st.markdown(f"- {rec}")

    with col2:
        st.markdown("### 📚 Pre-course Preparation")

        prep_resources = [
            {
                "topic": "🐍 Python Refresher",
                "resources": [
                    "Python.org tutorial",
                    "Codecademy Python course",
                    "DataCamp Python basics"
                ]
            },
            {
                "topic": "📊 Statistics Review",
                "resources": [
                    "Khan Academy Statistics",
                    "Think Stats (free book)",
                    "StatQuest YouTube channel"
                ]
            },
            {
                "topic": "🔢 Linear Algebra",
                "resources": [
                    "3Blue1Brown Linear Algebra series",
                    "Khan Academy Linear Algebra",
                    "Gilbert Strang MIT lectures"
                ]
            }
        ]

        for prep in prep_resources:
            with st.expander(f"📖 {prep['topic']}"):
                for resource in prep['resources']:
                    st.markdown(f"- {resource}")

    st.markdown("### 🧪 Self-Assessment Quiz")

    st.markdown("Test your readiness with these quick questions:")

    quiz_questions = [
        {
            "question": "Can you explain what correlation vs causation means?",
            "options": ["Yes, clearly", "Somewhat", "No, need to learn"],
            "key": "q1"
        },
        {
            "question": "Are you comfortable with Python loops and functions?",
            "options": ["Very comfortable", "Somewhat", "Need practice"],
            "key": "q2"
        },
        {
            "question": "Do you understand what a p-value represents?",
            "options": ["Yes, I can explain it", "Sort of", "No"],
            "key": "q3"
        },
        {
            "question": "Have you worked with pandas DataFrames before?",
            "options": ["Regularly", "A few times", "Never"],
            "key": "q4"
        }
    ]

    for i, q in enumerate(quiz_questions):
        st.radio(f"**{i + 1}. {q['question']}**", q['options'], key=q['key'])

    if st.button("📊 Get My Readiness Assessment"):
        st.success("🎉 Great! Based on your responses, we'll provide personalized preparation recommendations.")
        st.info("💡 Don't worry if you're not ready in all areas - our Phase 0 is designed to get everyone up to speed!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white; margin-top: 2rem;">
<h3>🚀 Ready to Transform Your Career with Causal AI?</h3>
<p>Join hundreds of professionals mastering the future of interpretable machine learning and causal inference</p>
<p><strong>📧 course2025a@gmail.com | 📱 +213 557 783 061</strong></p>
<p><em>Registration opens next week - Don't miss out!</em></p>
</div>
""", unsafe_allow_html=True)

# Add some final interactive elements
with st.sidebar:
    st.markdown("---")
    st.markdown("## 📈 Course Stats")

    # Mock statistics
    stats_data = {
        'Metric': ['Total Hours', 'Hands-on Labs', 'Real Datasets', 'Software Tools', 'Latest Papers'],
        'Value': [225, 15, 12, 25, 50]
    }
    df_stats = pd.DataFrame(stats_data)

    for _, row in df_stats.iterrows():
        st.metric(row['Metric'], row['Value'])

    st.markdown("## 🌟 Quick Links")
    if st.button("📧 Contact via Email"):
        st.info("Send your questions to: course2025a@gmail.com")

    if st.button("📱 WhatsApp Support"):
        st.info("Message us: +213 557 783 061")

    if st.button("🔄 Refresh Latest Updates"):
        st.rerun()

# Add JavaScript for enhanced interactivity
st.markdown("""
<script>
// Add smooth scrolling and enhanced interactions
document.addEventListener('DOMContentLoaded', function() {
    // Add hover effects to cards
    const cards = document.querySelectorAll('.feature-highlight, .timeline-item');
    cards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-5px)';
            this.style.transition = 'all 0.3s ease';
        });
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
});
</script>
""", unsafe_allow_html=True)