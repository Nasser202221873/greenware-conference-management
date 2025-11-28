# GreenWave Conference Management System

A comprehensive conference management system built with Python and Tkinter for the GreenWave Conference 2026 at Zayed University.

## Overview

The GreenWave Conference is a flagship sustainability event featuring three main exhibitions, each hosting multiple workshops. This system streamlines pass purchasing, workshop reservations, and attendance management for both attendees and administrators.

## Features

### For Attendees
- **Account Management**
  - Create account with username and password
  - Secure login system
  - Update profile information (name, email, password)
  - View registration details

- **Pass Purchasing**
  - **Exhibition Pass (AED 300)**: Access to one selected exhibition and its workshops
  - **All-Access Pass (AED 500)**: Access to all exhibitions with priority seating and additional benefits
  - Secure payment processing
  - View purchased passes with complete details
  - Purchase history tracking

- **Workshop Reservations**
  - Browse available workshops by exhibition
  - Real-time capacity monitoring
  - Reserve workshops within pass access scope
  - View and cancel reservations
  - Automatic capacity validation

### For Administrators
- **Sales Dashboard**
  - Daily ticket sales statistics
  - Total revenue tracking
  - Pass type breakdown

- **Workshop Monitoring**
  - Real-time attendance tracking
  - Capacity utilization across all workshops
  - Exhibition-wise workshop statistics

- **System Statistics**
  - Total registered attendees
  - Active reservations
  - Revenue analytics

## Conference Details

**Event**: GreenWave Conference 2026
**Dates**: April 15-18, 2026
**Location**: Zayed University - AUH Campus
**Hours**: 9:00 AM - 6:00 PM daily

### Exhibitions

1. **Climate Tech Innovations**
   - Intro to Climate Data Tools (10:30-11:30 AM)
   - Renewable Energy Systems (12:30-1:30 PM)
   - Smart Agriculture Solutions (2:30-3:30 PM)

2. **Green Policy & Governance**
   - Policy Simulation Lab (09:30-10:30 AM)
   - Sustainability Reporting 101 (12:00-1:00 PM)
   - Corporate Environmental Strategy (2:00-3:00 PM)

3. **Community Action & Impact**
   - Building Low-Carbon Communities (12:30-1:30 PM)
   - Waste Reduction Projects (2:00-3:00 PM)
   - Circular Economy in Practice (3:30-4:30 PM)

## System Architecture

### Object-Oriented Design

The system follows proper OOP principles with the following class hierarchy:

#### Core Classes

**Workshop**
- Manages workshop sessions with capacity control
- Tracks attendees and availability
- Methods: `is_available()`, `add_attendee()`, `remove_attendee()`

**Exhibition**
- Represents conference exhibitions
- Manages associated workshops
- Methods: `add_workshop()`, `get_available_workshops()`

**Pass (Base Class)**
- Abstract base class for conference passes
- Subclasses: `ExhibitionPass`, `AllAccessPass`
- Methods: `get_access_scope()`, `can_access_exhibition()`

**Reservation**
- Manages workshop reservations
- Tracks reservation status
- Methods: `cancel()`, `is_active()`

**Attendee**
- Manages user accounts and profiles
- Handles passes and reservations
- Methods: `add_pass()`, `add_reservation()`, `update_profile()`, `can_reserve_workshop()`

**ConferenceSystem**
- Main controller class
- Manages all system operations
- Handles data persistence with Pickle
- Methods: `register_attendee()`, `login_attendee()`, `purchase_pass()`, `create_reservation()`, etc.

### GUI Classes

**AttendeeInterface**
- Login and registration
- Profile management
- Dashboard with tabbed interface

**TicketPurchaseInterface**
- Visual pass comparison
- Exhibition selection
- Payment processing

**WorkshopReservationInterface**
- Exhibition-based workshop browsing
- Real-time availability display
- Reservation management

**AdminDashboard**
- Sales analytics
- Workshop attendance monitoring
- System statistics

**MainApplication**
- Main application controller
- Menu system
- Window management

## Installation

### Requirements
- Python 3.8 or higher
- tkinter (usually included with Python)


2. Navigate to the project directory:
   ```bash
   cd "Tkinter app"
   ```

3. Run the application:
   ```bash
   python gui_app.py
   ```

