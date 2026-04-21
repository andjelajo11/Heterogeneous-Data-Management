# 🧠 PolyInf – Heterogeneous Data Management Tool

## 🧾 Overview

**PolyInf** is an interactive, GUI-oriented, event-driven software tool designed for working with **heterogeneous data storage systems**. It enables unified access, management, and manipulation of data across multiple database paradigms, including relational and NoSQL systems.



---

## 🏗️ Architecture & Design

PolyInf is built as a **component-based system** with a focus on flexibility, scalability, and extensibility.

### Key Concepts

* 🧩 Component-Oriented Architecture
* 🔄 Event-Driven Programming
* 🖥️ GUI-Based Interaction
* 🔗 Integration of Multiple Data Sources

### Architectural Pattern

* **MVC (Model–View–Controller)**

### Design Patterns Used

* **Singleton**
* **Composite**
* **State**
* **Observer**
* **Factory Method / Abstract Factory**
* **Command**

These ensure maintainability, modularity, and clean separation of concerns.

---

## 🧠 Core Functionalities

### 🗄️ Heterogeneous Data Management

* Unified interface for working with:

  * Relational databases (SQL)
  * NoSQL databases (MongoDB)
* Abstracted data access layer

### 🔍 Data Operations

* Querying and retrieving data from different sources
* Data visualization through GUI components
* Basic data manipulation and transformation

### 🔌 Extensibility

* Modular components allow:

  * Easy addition of new data sources
  * Extension of existing functionalities

### 👥 User Interaction

* GUI-driven workflows
* Event-based user actions
* Interactive data exploration

---

## 🖥️ GUI Structure

The application includes:

* Title Bar
* Menu Bar
* Toolbar
* Workspace Area
* Data Visualization Area
* Status Bar

---

## ⚙️ Technology Stack

* **Language:** Python
* **GUI Framework:** PySide (Qt)
* **Relational DB:** MySQL (`mysql.connector`)
* **NoSQL DB:** MongoDB (`pymongo`)
* **Modeling Tool:** Astah (UML diagrams)

---

## 🔄 Development Methodology

### 🚀 Agile Approach

* Team collaboration
* Iterative development
* Continuous integration

### 🧪 Model-Driven Development

System design was defined using UML diagrams:

* Requirements Diagrams
* Use Case Diagrams
* Class Diagrams
* Sequence Diagrams
* State Diagrams
* Activity Diagrams

---

## 🧩 System Components

* **Core (Integrative Component)**

  * Manages communication between components

* **Database Components**

  * MySQL handler
  * MongoDB handler

* **GUI Component**

  * User interface and interaction logic

* **Controller Layer**

  * Handles business logic and events

* **Model Layer**

  * Represents structured and unstructured data

---

## ▶️ Getting Started

### Prerequisites

* Python 3.x
* MySQL Server
* MongoDB

### Installation

```bash
git clone https://github.com/your-username/polyinf.git
cd polyinf
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

---

## 📁 Project Structure (Conceptual)

```bash
polyinf/
│
├── core/              # Core system logic
├── components/        # Modular components
├── gui/               # PySide UI
├── controllers/       # Business logic
├── models/            # Data models
├── database/          # DB connectors (MySQL, MongoDB)
└── docs/              # UML and documentation
```

---

## 🎯 Project Goal

PolyInf aims to provide a **unified framework for interacting with heterogeneous data systems**, simplifying the complexity of working with different database technologies within a single application.

---

## 👩‍💻 Authors

Developed as a **team project** as part of a Software Engineering / Data Systems course.

---

## 📌 Future Improvements

* Support for additional databases (e.g., PostgreSQL, Redis)
* Advanced query builder
* Data analytics and visualization features
* User authentication and role management
* Cloud database integration
