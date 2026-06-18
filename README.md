# 🚀 Static Website Hosting Automation using Boto3

## 📌 Project Overview

This project demonstrates how to automate Static Website Hosting on Amazon S3 using Python and the AWS Boto3 SDK.

Instead of manually creating and configuring an S3 bucket through the AWS Console, the entire process is automated using Python scripts. The script creates an S3 bucket, enables static website hosting, uploads website files, and configures public access.

---

## 🎯 Purpose

* Automate static website deployment on AWS
* Reduce manual AWS Console operations
* Learn Infrastructure as Code (IaC) concepts
* Use AWS SDK for Python (Boto3)

---

## 🧰 AWS Services Used

* Amazon S3
* AWS IAM
* Python Boto3 SDK

---

## ⚙️ Workflow

```text
Developer
    │
    ▼
Python Script
    │
    ▼
Boto3 SDK
    │
    ▼
Amazon S3
    │
    ▼
Static Website Hosting
    │
    ▼
Website URL Generated
```

---

## ✨ Features

* Automated S3 Bucket Creation
* Static Website Hosting Configuration
* Automated Website File Upload
* Public Access Configuration
* Website Deployment using Python
* Infrastructure Provisioning through Code

---

## 📂 Project Structure

```text
Static-Website-Automation/
│
├── website/
│   ├── index.html
│   └── style.css
│
├── deploy_website.py
├── README.md
└── architecture.png
```

---

## 🔧 Prerequisites

* Python 3.x
* AWS Account
* IAM User with Programmatic Access
* AWS CLI Installed
* AWS Access Key & Secret Key

---

## 📥 Installation

Install Boto3:

```bash
pip install boto3
```

Configure AWS Credentials:

```bash
aws configure
```

Provide:

```text
AWS Access Key ID
AWS Secret Access Key
Default Region Name
Output Format
```

---

## ▶️ Run the Project

Execute the automation script:

```bash
python deploy_website.py
```

---

## 🏗️ Architecture Diagram

```text
Developer
    │
    ▼
Python Script
    │
    ▼
Boto3 SDK
    │
    ▼
Amazon S3 Bucket
    │
    ▼
Static Website Hosting
    │
    ▼
Public Website URL
```

---

## 📸 Output

### S3 Bucket Created Successfully

```text
Bucket Created Successfully!
```

### Static Website Hosting Enabled

```text
Website Hosting Enabled!
```

### Website Files Uploaded

```text
index.html Uploaded Successfully!
```

### Website Deployed Successfully

```text
[Static Website Available at:
[http://bucket-name.s3-website-ap-south-1.amazonaws.com](https://utkarsha-static-website-2026.s3.ap-south-1.amazonaws.com/index.html)
](https://utkarsha-static-website-2026.s3.ap-south-1.amazonaws.com/index.html)
```

---

## 🎓 Learning Outcomes

* Amazon S3 Fundamentals
* Static Website Hosting on AWS
* Python Automation with Boto3
* AWS IAM Authentication
* Infrastructure as Code (IaC)
* Cloud Resource Provisioning

---

## 👨‍💻 Author

Utkarsha Bhokare

BCS Student | AWS Cloud Enthusiast | Future Data Scientist
