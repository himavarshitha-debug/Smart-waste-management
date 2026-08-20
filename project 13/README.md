# ♻️ Smart Waste Management System

## 📌 Project Description

The **Smart Waste Management System** is a simple Python-based project designed to monitor waste bins and identify when garbage collection is required.

The system stores information about waste bins such as their ID, location, waste type, and current fill level. When a bin reaches **90% or more**, the system generates a collection alert.

This project demonstrates how programming can be used to improve waste collection and management.

## 🎯 Objectives

* Monitor waste-bin fill levels.
* Identify bins that are almost full.
* Generate collection alerts.
* Maintain basic bin information.
* Record waste collection.
* Reset the bin level after collection.

## ⚙️ Features

1. Add a new waste bin.
2. View all registered bins.
3. Update the fill level.
4. Check collection alerts.
5. Record waste collection.
6. Reset the bin after collection.
7. Validate fill level between 0% and 100%.

## 📊 Bin Status

| Fill Level | Status              |
| ---------- | ------------------- |
| 0% – 69%   | NORMAL              |
| 70% – 89%  | ALMOST FULL         |
| 90% – 100% | COLLECTION REQUIRED |

## 🛠️ Technologies Used

* Python 3
* Basic Python programming
* Conditional statements
* Loops
* Functions
* Dictionaries
* Lists

## 📁 Project Files

```text
Smart-Waste-Management/
│
├── smart_waste_management.py
├── README.md
├── testbench.txt
└── output.txt
```

## ▶️ How to Run

1. Install Python 3.
2. Save the program as:

```text
smart_waste_management.py
```

3. Open Command Prompt or Terminal.
4. Navigate to the project folder.
5. Run:

```text
python smart_waste_management.py
```

## 💡 Example

If a bin has a fill level of 95%, the system displays:

```text
ALERT!
Bin ID : B101
Location : Main Road
Fill Level : 95 %
Collection is required.
```

After collection, the fill level becomes:

```text
0%
```

## 🔮 Future Scope

The project can be improved by connecting it to **IoT sensors** that automatically measure the amount of waste inside each bin. GPS can be added to track bin locations, and a mobile or web application can be developed to send alerts to waste-collection workers.

AI can also be used to predict which bins will become full based on previous waste-generation patterns.

## 👨‍💻 Conclusion

The Smart Waste Management System provides a simple way to monitor waste bins and identify bins that need collection. It demonstrates how software can support efficient waste management and can be further developed into a real-world IoT-based smart-city application.
