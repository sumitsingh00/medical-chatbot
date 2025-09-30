from setuptools import find_packages, setup

setup(
    name="medical_chatbot",
    version="0.1.0",
    author="sumit singh",
    author_email="sumit00134@gmail.com",
    packages=find_packages(),
    install_requires=[
        "langchain==0.3.26",
        "openai==0.27.8",
        "pinecone-client==2.2.1",
        "python-dotenv==1.0.0",
        "fastapi==0.95.2",
        "uvicorn==0.22.0",
        "pydantic==2.4.2",
        "requests==2.31.0",
        "aiohttp==3.8.6",
        "pytest==7.4.0"
    ]
)