PROJECTS = [
    {
        'name': 'Technical Drawing Extraction System – Northeast Precast',
        'problem': 'Developed a system that allows civil engineers to upload Shop Ticket PDFs and automatically extract critical information from technical drawings and documents. The platform processes uploaded PDFs, detects important drawing sections (Form View and Section View) using a YOLOv11 computer vision model, and extracts structured data such as project names, control numbers, and weights.\n\nServed as Product Owner, collaborating closely with engineers from Northeast Precast to understand requirements and deliver a production-ready solution.',
        'tech_stack': 'Python • YOLOv11 • ONNX • C# • Blazor • SQLite • PdfPig',
        'contribution': 'Trained a YOLOv11 object detection model to detect Form View and Section View regions in construction drawings.\n\nConverted the trained model to ONNX and integrated it into a C# backend system for inference.\n\nBuilt a pipeline that converts PDF pages into images and extracts bounding box coordinates for detected drawing regions.\n\nImplemented text extraction from PDFs to capture structured fields from engineering documents.\n\nDeveloped a Blazor web interface allowing engineers to upload PDFs, preview extracted drawings, and download results.\n\nStored extracted data in a SQLite database and enabled export to CSV or JSON formats.',
        'github': 'https://github.com/foggja89-eng/technical_drawing_analysis',
        'tags': ['Computer Vision', 'YOLOv11', 'C#']
    },
    {
        'name': 'MarketMind – Startup Market Analyzer',
        'problem': 'Built a distributed analytics platform that analyzes 1M+ startup records to identify patterns in sector growth, funding trends, and business risk. The system helps users discover promising startup sectors based on budget and risk tolerance, and evaluate new startup ideas against historical market performance using real market data. The platform uses a MongoDB sharded cluster running across 10 Docker containers to process large datasets efficiently and power an interactive dashboard for exploring insights.',
        'tech_stack': 'Python • Pandas • MongoDB Sharded Cluster • Streamlit • Docker • PyTest • Pydantic • UV Package Manager',
        'contribution': 'Designed and deployed a 10-node MongoDB sharded cluster using Docker to support distributed storage and parallel query processing.\n\nBuilt a three-stage data pipeline to ingest, clean, and aggregate over 1 million startup records using Python and Pandas.\n\nImplemented data validation using Pydantic schemas to ensure data quality and consistency during processing.\n\nDeveloped aggregation pipelines to compute sector-level metrics such as growth rates, funding trends, and risk scores.\n\nCreated an interactive Streamlit dashboard allowing users to explore startup opportunities and evaluate their ideas using historical data insights.\n\nOptimized database performance using shard keys, indexing strategies, and query co-location to support fast sector-based analytics.',
        'github': 'https://github.com/Anveshnaaa/MarketMind',
        'tags': ['Big Data', 'Distributed Systems', 'MongoDB']
    },
    {
        'name': 'Pill Pilot – AI Medicine Inventory System',
        'problem': 'Developed an AI-powered inventory management platform for pharmacy distributors that analyzes medicine demand patterns and recommends store-to-store stock transfers to prevent shortages and reduce expiration waste. The system processes 18K+ inventory records across 50 pharmacy locations, forecasting demand and identifying stock imbalances to optimize distribution decisions.',
        'tech_stack': 'Python • Flask • Pandas • NumPy • Scikit-learn • HTML • CSS • JavaScript • Plotly',
        'contribution': 'Built machine learning models for demand forecasting and stockout risk prediction using historical pharmacy inventory data.\n\nDeveloped an intelligent transfer recommendation engine that suggests optimal stock movements between stores based on demand, urgency, and geographic factors.\n\nImplemented analytics for expiry tracking, demand forecasting, and inventory risk analysis to reduce shortages and excess stock.\n\nCreated a responsive interactive dashboard displaying inventory insights, forecasts, and transfer suggestions.\n\nOptimized data processing pipelines and query performance using NumPy and Pandas for large inventory datasets.\n\nDesigned a scalable architecture capable of supporting 50–1000 pharmacy locations.',
        'github': 'https://github.com/Anveshnaaa/pill-pilot',
        'tags': ['Machine Learning', 'Data Systems', 'Flask']
    },
    {
        'name': 'AWS Movie Data Pipeline – Automated Data Processing & Visualization',
        'problem': 'Built a serverless AWS data pipeline that automatically collects, processes, and visualizes movie datasets using external APIs. The system retrieves movie information from The Movie Database (TMDb) API, processes the data using AWS Lambda functions, and stores processed datasets and visualizations in Amazon S3.',
        'tech_stack': 'AWS Lambda • Amazon S3 • Docker • Boto3 • Python • Pandas • Matplotlib • Seaborn',
        'contribution': 'Developed AWS Lambda functions to fetch movie data from the TMDb API, process it, and store structured datasets in S3.\n\nDesigned automated pipelines that clean, validate, and transform raw movie data into structured CSV datasets.\n\nCreated Lambda-based visualization generation producing charts such as budget vs revenue, genre popularity, and production house trends.\n\nPackaged data processing libraries (Pandas, Matplotlib, Seaborn) as custom Lambda layers using Docker.\n\nImplemented CloudWatch monitoring and logging to track execution and debug pipeline performance.\n\nConfigured IAM roles and S3 permissions to securely manage data ingestion and visualization storage.',
        'github': 'https://github.com/Anveshnaaa/aws-ci-cd-pipeline',
        'tags': ['Cloud', 'Data Engineering', 'AWS']
    },
    {
        'name': 'ReAura – AI Fashion Sustainability Tracker',
        'problem': 'Developed a sustainability-focused web application that analyzes clothing usage patterns to generate personalized sustainability and rewear scores. The system uses an AI model to analyze clothing images and metadata, helping users understand the environmental impact of their wardrobe and encouraging sustainable fashion habits.',
        'tech_stack': 'React • Flask • MongoDB • Python • Machine Learning • Chart.js',
        'contribution': 'Built an AI-powered analysis pipeline to evaluate clothing usage patterns and generate personal sustainability metrics.\n\nDesigned a React-based frontend allowing users to upload clothing items and view sustainability insights.\n\nDeveloped Flask-based machine learning microservices to process clothing data and generate recommendations.\n\nImplemented interactive visualizations using Chart.js to display sustainability scores and wardrobe analytics.\n\nDesigned and integrated a MongoDB database to store clothing metadata and user activity.\n\nCreated a scalable architecture supporting image-based analysis and sustainability tracking.',
        'github': 'https://github.com/yourusername/reaura',
        'tags': ['Full Stack', 'AI', 'React']
    }
]

SKILLS = {
    'Languages': ['Python', 'C++', 'Java', 'JavaScript', 'TypeScript', 'SQL', 'R'],
    'Frameworks & Libraries': ['Flask', 'React', 'Node.js', 'Express', 'Pandas', 'NumPy', 'PyTorch'],
    'Cloud & DevOps': ['AWS (EC2, S3, Lambda)', 'Docker', 'Git', 'Linux', 'CI/CD'],
    'Data & ML': ['Machine Learning', 'Computer Vision', 'Data Analysis', 'Statistical Modeling', 'PostgreSQL', 'MongoDB']
}

BLOG_POSTS = [
    {
        'title': 'Building Scalable ML Systems',
        'date': 'March 2026',
        'excerpt': 'Lessons learned from deploying machine learning models in production...',
        'slug': 'scalable-ml-systems'
    },
    {
        'title': 'Full Stack Development Best Practices',
        'date': 'February 2026',
        'excerpt': 'My approach to building maintainable full-stack applications...',
        'slug': 'fullstack-best-practices'
    }
]
