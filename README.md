# CloudVault — Fault-Tolerant Cloud Storage, Backup & Recovery System

**CloudVault** is a high-availability cloud storage, automated backup, and disaster recovery architecture engineered on **AWS** and backed by a **FastAPI** service layer. Designed to simulate production-grade infrastructure resilience, it integrates multi-tier VPC networking, load-balanced compute, versioned object storage, and automated snapshot recovery.

---

## Cloud Architecture & Resilience Design

1. **Network Isolation (`AWS VPC`):** Segregated public and private subnets with controlled security groups and NACLs to isolate web-facing endpoints from database instances.
2. **Elastic Compute & Load Balancing (`EC2`, `ALB`, `Auto Scaling`):** Traffic is distributed across multiple Linux EC2 instances via an Application Load Balancer, with Auto Scaling policies dynamically adjusting capacity under load.
3. **Zero-Data-Loss Storage & Recovery (`S3`, `EBS`, `RDS`):**
   - **Amazon S3 Versioning:** Protects uploaded artifacts against accidental overwrites or deletions with point-in-time object restoration.
   - **Automated EBS Snapshots:** Scheduled block-storage backups enable rapid volume recovery across Availability Zones.
   - **Amazon RDS (MySQL):** Stores structured file metadata, user activity logs, and recovery audit trails.

---

## Project File Structure

```text
CloudVault/
├── main.py                # FastAPI backend handling file uploads, metadata & recovery APIs
├── index.html             # Web client interface for storage management & backup operations
├── uploads/               # Local staging directory for incoming file transfers & artifacts
├── .gitignore             # Excludes environment secrets (.env) and Python bytecode
└── README.md              # Architecture & deployment documentation
```

---

## Key Features

- **Fault-Tolerant Storage Pipeline:** Seamless file upload and retrieval via FastAPI integrated with versioned cloud object storage.
- **Disaster Recovery & Rollback:** Supports point-in-time file restoration via S3 object versions and instance-level recovery via EBS snapshots.
- **High-Availability Scaling:** Eliminates single points of failure using Application Load Balancing and multi-instance EC2 Auto Scaling.
- **Metadata & Audit Tracking:** Persistent relational tracking of uploaded files, timestamps, and storage states via RDS MySQL.

---

## Tech Stack

- **Cloud & Infrastructure:** AWS (EC2, Custom VPC, S3 Versioning, EBS Snapshots, ALB, Auto Scaling, RDS MySQL), Linux
- **Backend:** Python, FastAPI, Uvicorn
- **Frontend:** HTML5, CSS3, JavaScript

---

## Quick Start

### 1. Configure Environment Variables
Create a `.env` file in the root directory with your AWS and database credentials:
```env
AWS_ACCESS_KEY_ID=your_access_key
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_REGION=ap-south-1
S3_BUCKET_NAME=your_bucket_name
DATABASE_URL=mysql+pymysql://user:password@rds-endpoint:3306/cloudvault
```

### 2. Run the Application Server
```bash
pip install fastapi uvicorn boto3 python-dotenv pymysql
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
Open `http://localhost:8000` (or `index.html`) in your browser to access the CloudVault portal.
