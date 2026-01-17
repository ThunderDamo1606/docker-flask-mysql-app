# 🚀 Dockerized Flask + MySQL Multi-Container Application

## 📌 Project Overview

This project demonstrates a **multi-container application** using Docker Compose where:

* One container runs a **Flask backend**
* Another container runs a **MySQL database**
* Both containers communicate using Docker networking
* Secrets are managed using **environment variables**
* Database data is persisted using **Docker volumes**

---

## 📁 Project Structure

```bash
docker-multi-app/
│
├── backend/
│   ├── app.py
│   └── requirements.txt
│
├── docker-compose.yml
├── Dockerfile
├── .env
├── .gitignore
└── README.md
```

---

## 🛠 Technologies Used

* Python
* Flask
* MySQL
* Docker
* Docker Compose

---

## ⚙️ Environment Variables

Create a `.env` file (This file is **ignored by Git**):

```env
DB_HOST=db
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=testdb
```

---

## 🐳 Docker Compose Configuration

* **backend** → Flask application container
* **db** → MySQL database container
* Uses **volume** for data persistence
* Uses **env_file** to load secrets

---

## ▶️ How to Run the Project

### 1️⃣ Go to project directory

```bash
cd docker-multi-app
```

---

### 2️⃣ Start containers

```bash
docker-compose up --build
```

---

### 3️⃣ Access application

Open browser:

```text
http://localhost:5000
```

Output:

```text
Flask connected to MySQL database!
```

---

## 🧪 Useful Docker Commands

Check running containers:

```bash
docker ps
```

Stop all containers:

```bash
docker-compose down
```

View logs:

```bash
docker-compose logs
```

---

## 🔐 Security Best Practices

✔ No passwords hardcoded
✔ Secrets stored in `.env` file
✔ `.env` added to `.gitignore`
✔ Uses environment variables

---

## 🎯 Learning Outcomes

* Multi-container architecture
* Docker Compose usage
* Container networking
* Persistent volumes
* Secure secret handling

---

## 👨‍💻 Author

**Damodar Sadavarte**
*Software Developer | Data Analyst | AI & ML Engineer*

---

## ✅ Status

Project successfully implemented and tested ✔
