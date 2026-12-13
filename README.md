## Automated Warehouse Simulation

This repository contains a console-based simulation of an automated warehouse where a robotic unit collects requested components from storage shelves and delivers them to the pickup counter.

## Current Features

* 1D coordinate-based warehouse layout with a central pickup counter
* Multiple storage shelves (`Regal`) with defined positions, component types, and finite stock quantities
* Interactive console input for creating custom orders with input validation
* Order items (`PolozkaObjednavky`) tracking requested quantities, collected quantities, and fulfillment status
* Automated warehouse robot (`Robot`) calculating movement distances between shelves and the pickup counter
* Partial order fulfillment across multiple shelves when a single shelf does not have enough stock
* Detailed step-by-step console logging of robot movements, item pickups, and box deliveries
* Final summary report showing order completion status and remaining stock on all shelves
* Continuous simulation loop allowing the user to submit multiple consecutive orders while preserving the current warehouse inventory

## Project Structure

* `Roboticky_Sklad.py` – Main program containing all classes (`Regal`, `PolozkaObjednavky`, `Robot`), interactive order input logic, and the simulation loop
* `Test.py` – Basic testing of important methods using `assert` statements

## Technologies

* Python 3

## Installation

No external libraries are required to run this project. Make sure you have Python 3 installed on your system.

## Running the simulation

Navigate to the project directory in the terminal and run the simulation using the following command:

```bash
python Roboticky_Sklad.py
```

To create an order, follow the on-screen prompts to enter the desired quantities for each component and choose whether to create another order after completion.

To run the basic tests, navigate to the project directory in the terminal and use the following command:

```bash
python Test.py
```

## Status of the project

The project implements a functional object-oriented simulation of an automated warehouse order-picking process using pure Python without external libraries, including basic tests.