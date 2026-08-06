# Flask Inventory Management System

A RESTful API built with Flask for managing inventory items, integrated with the OpenFoodFacts API to fetch product details automatically. Includes a CLI administration tool and unit tests.

---

## Features

- **Flask REST API**: Full CRUD capabilities for inventory management.
- **External Integration**: OpenFoodFacts API lookup by barcode.
- **CLI Interface**: Interactive terminal interface for managing stock.
- **Automated Testing**: Test suite built with `pytest` and `unittest.mock`.

---

## Installation & Setup

1. **Clone Repository & Setup Virtual Environment**:
   ```bash
   git clone https://github.com/0xJBS/Inventory_system.git
   cd inventory_system
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
