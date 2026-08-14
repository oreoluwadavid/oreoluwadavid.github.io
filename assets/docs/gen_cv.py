from fpdf import FPDF

pdf = FPDF(format="A4")
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
W = 210 - 30  # margins 15 each side

def H(txt, size=15, top=4):
    pdf.set_font("Helvetica", "B", size); pdf.set_text_color(20,20,20)
    pdf.ln(top); pdf.cell(0, 7, txt); pdf.ln(8)
def P(txt, size=10, style=""):
    pdf.set_font("Helvetica", style, size); pdf.set_text_color(40,40,40)
    pdf.set_x(15); pdf.multi_cell(180, 5, txt)
def B(label, body):
    pdf.set_font("Helvetica","B",10); pdf.set_text_color(20,20,20)
    pdf.set_x(15); pdf.multi_cell(180,5,label)
    pdf.set_font("Helvetica","",10); pdf.set_text_color(40,40,40)
    pdf.set_x(15); pdf.multi_cell(180,5,body)

# Header
pdf.set_font("Helvetica","B",18); pdf.set_text_color(10,10,10)
pdf.cell(0,9,"KARUNWI OREOLUWA DAVID")
pdf.ln(10)
pdf.set_font("Helvetica","",10); pdf.set_text_color(90,90,90)
pdf.cell(0,5,"Machine Learning & Applied Data Science  |  Geospatial ML  |  AI Systems")
pdf.ln(5)
pdf.cell(0,5,"karunwioreoluwadavid@gmail.com  |  08110506528  |  github.com/oreoluwadavid")
pdf.ln(8)

H("SUMMARY")
P("Machine learning engineer and BSc Meteorology graduate (FUTA) with hands-on experience across graph neural networks, multi-agent LLM systems, and geospatial/climate ML. Builds end-to-end pipelines -- from data acquisition through evaluation and reporting -- spanning anomaly detection at scale, agentic quantitative analysis, and satellite-driven climate research. Comfortable across resource-constrained infrastructure and full ML stacks (PyTorch, TensorFlow, XGBoost).")

H("TECHNICAL SKILLS")
B("Languages:", "Python, R")
B("ML / Deep Learning:", "PyTorch, TensorFlow, scikit-learn, XGBoost, Graph Neural Networks (GCN, GAT, GraphSAGE), Reinforcement Learning, Time Series Forecasting")
B("Agentic AI / LLM Systems:", "LangGraph, RAG (ChromaDB), local GGUF inference (llama.cpp), multi-agent orchestration, Rasa")
B("Geospatial / Climate:", "Google Earth Engine, Copernicus/ERA5, MetPy, xarray, Sentinel-1/2, remote sensing, TorchGeo")
B("Data & MLOps:", "pandas, numpy, Google BigQuery, Weights & Biases, Optuna, Git, data pipelines, ETL, statistical analysis")
B("Systems & Infra:", "Docker, Linux VM administration, low-resource/edge deployment, cloud (DigitalOcean, Oracle Cloud)")

H("FLAGSHIP PROJECTS")
B("Unsupervised Illicit-Transaction Detection on the Bitcoin Network (Graph Neural Networks, PyTorch, BigQuery)",
  "Built and compared graph-autoencoder architectures (GCN, GAT, GraphSAGE, DOMINANT) for unsupervised anomaly detection across a 1.4M-node Bitcoin transaction graph. Designed a mean dual-evaluation (mDE) metric; benchmarked against One-Class SVM / Isolation Forest; produced a forensic report with 290+ visualizations.")
B("UQA -- Multi-Agent Quantitative Market Analysis Framework (LangGraph, RAG, Local LLM)",
  "Designed a 4-agent LangGraph orchestration system (fundamental, technical, visual-pattern, strategy-validation) with a ChromaDB RAG knowledge base, backtrader backtesting, and local GGUF inference via llama.cpp (test coverage across core modules).")
B("Satellite Precipitation & Urban Thermal Comfort Studies (Google Earth Engine, ERA5, Remote Sensing)",
  "Satellite precipitation intercomparison for Akure (GPM/CHIRPS/CMORPH/PERSIANN via KGE + bias correction). Adaptive thermal-comfort trends (PMV, THI) across Lagos (+0.25 C/decade) and Abuja (+0.29 C/decade) from ERA5.")
B("nasaharvest-skills -- Public Geospatial/Meteorological AI Skills Library (Open Source, 45+ Skills)",
  "Public, hardware-agnostic repository of 45+ agent-compatible skills grounded in NASA Harvest, Earth Engine, Copernicus/ERA5, TorchGeo, and geospatial foundation models (Prithvi, Clay).")

H("ADDITIONAL PROJECTS")
P("Rice Crop Detection & Frog Species Detection (remote sensing/ML)  -  Horoscope Rasa Chatbot (NLU/dialogue)  -  TensorFlow Serving Deployment (REST image classifier)  -  Drought Prediction Pipeline (SPEI: XGBoost, LSTM, CNN ensembling).")

H("EXPERIENCE & INVOLVEMENT")
P("Active competitor on Kaggle and Zindi, including the GeoAI Aquaculture Pond Identification Challenge (13-document reference library + local evaluation harness replicating the official scoring formula).")
P("Certified affiliate member, Data Science Nigeria (DSN); affiliate member, NVIDIA Developer Program.")

H("EDUCATION")
B("BSc, Meteorology", "Federal University of Technology, Akure (FUTA)  |  2018-2024")

pdf.output("/root/portfolio_work/portfolio_site/oreoluwadavid.github.io/assets/docs/CV.pdf")
print("CV.pdf written")
