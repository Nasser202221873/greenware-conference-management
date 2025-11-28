"""
GreenWave Conference Management System - Core Models
This module contains all the core business logic classes for the conference management system.
"""

from datetime import datetime
from typing import List, Dict, Optional
import pickle
import os


class Workshop:
    """Represents a workshop session with capacity management."""

    def __init__(self, workshop_id: str, name: str, time: str, capacity: int, exhibition_id: str):
        """
        Initialize a Workshop.

        Args:
            workshop_id: Unique identifier for the workshop
            name: Name of the workshop
            time: Time slot for the workshop
            capacity: Maximum number of attendees
            exhibition_id: ID of the exhibition this workshop belongs to
        """
        self.workshop_id = workshop_id
        self.name = name
        self.time = time
        self.capacity = capacity
        self.exhibition_id = exhibition_id
        self.current_attendance = 0
        self.attendees = []

    def is_available(self) -> bool:
        """Check if the workshop has available seats."""
        return self.current_attendance < self.capacity

    def add_attendee(self, attendee_id: str) -> bool:
        """
        Add an attendee to the workshop.

        Args:
            attendee_id: ID of the attendee to add

        Returns:
            True if successfully added, False if capacity reached
        """
        if self.is_available() and attendee_id not in self.attendees:
            self.attendees.append(attendee_id)
            self.current_attendance += 1
            return True
        return False

    def remove_attendee(self, attendee_id: str) -> bool:
        """
        Remove an attendee from the workshop.

        Args:
            attendee_id: ID of the attendee to remove

        Returns:
            True if successfully removed, False otherwise
        """
        if attendee_id in self.attendees:
            self.attendees.remove(attendee_id)
            self.current_attendance -= 1
            return True
        return False

    def get_availability_info(self) -> str:
        """Get formatted availability information."""
        return f"{self.current_attendance}/{self.capacity} seats filled"

    def __str__(self) -> str:
        return f"{self.name} - {self.time} ({self.get_availability_info()})"


class Exhibition:
    """Represents an exhibition with associated workshops."""

    def __init__(self, exhibition_id: str, name: str, description: str):
        """
        Initialize an Exhibition.

        Args:
            exhibition_id: Unique identifier for the exhibition
            name: Name of the exhibition
            description: Description of the exhibition
        """
        self.exhibition_id = exhibition_id
        self.name = name
        self.description = description
        self.workshops: List[Workshop] = []

    def add_workshop(self, workshop: Workshop) -> None:
        """Add a workshop to this exhibition."""
        self.workshops.append(workshop)

    def get_workshops(self) -> List[Workshop]:
        """Get all workshops for this exhibition."""
        return self.workshops

    def get_available_workshops(self) -> List[Workshop]:
        """Get all workshops that have available capacity."""
        return [w for w in self.workshops if w.is_available()]

    def __str__(self) -> str:
        return f"{self.name}: {self.description}"


class Pass:
    """Base class for conference passes."""

    def __init__(self, pass_id: str, pass_type: str, holder_name: str, issue_date: str, price: float):
        """
        Initialize a Pass.

        Args:
            pass_id: Unique identifier for the pass
            pass_type: Type of pass (Exhibition or All-Access)
            holder_name: Name of the pass holder
            issue_date: Date the pass was issued
            price: Price of the pass
        """
        self.pass_id = pass_id
        self.pass_type = pass_type
        self.holder_name = holder_name
        self.issue_date = issue_date
        self.price = price
        self.valid_from = "15-18 April 2026"
        self.valid_hours = "9:00 AM - 6:00 PM daily"

    def get_access_scope(self) -> List[str]:
        """Get the access scope for this pass. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement get_access_scope()")

    def get_pass_details(self) -> Dict:
        """Get detailed information about the pass."""
        return {
            "pass_id": self.pass_id,
            "pass_type": self.pass_type,
            "holder_name": self.holder_name,
            "issue_date": self.issue_date,
            "price": self.price,
            "validity": self.valid_from,
            "hours": self.valid_hours,
            "access_scope": self.get_access_scope()
        }

    def __str__(self) -> str:
        return f"{self.pass_type} Pass - {self.pass_id} ({self.holder_name})"


class ExhibitionPass(Pass):
    """Pass that grants access to one selected exhibition and its workshops."""

    def __init__(self, pass_id: str, holder_name: str, issue_date: str, selected_exhibition_id: str):
        """
        Initialize an Exhibition Pass.

        Args:
            pass_id: Unique identifier for the pass
            holder_name: Name of the pass holder
            issue_date: Date the pass was issued
            selected_exhibition_id: ID of the exhibition this pass grants access to
        """
        super().__init__(pass_id, "Exhibition", holder_name, issue_date, 300.0)
        self.selected_exhibition_id = selected_exhibition_id

    def get_access_scope(self) -> List[str]:
        """Get the exhibitions this pass grants access to."""
        return [self.selected_exhibition_id]

    def can_access_exhibition(self, exhibition_id: str) -> bool:
        """Check if this pass allows access to a specific exhibition."""
        return exhibition_id == self.selected_exhibition_id


class AllAccessPass(Pass):
    """Pass that grants access to all exhibitions with priority seating."""

    def __init__(self, pass_id: str, holder_name: str, issue_date: str):
        """
        Initialize an All-Access Pass.

        Args:
            pass_id: Unique identifier for the pass
            holder_name: Name of the pass holder
            issue_date: Date the pass was issued
        """
        super().__init__(pass_id, "All-Access", holder_name, issue_date, 500.0)
        self.priority_seating = True
        self.benefits = [
            "session recordings",
            "digital materials",
            "networking lounge",
            "certificate of participation"
        ]

    def get_access_scope(self) -> List[str]:
        """All-Access passes grant access to all exhibitions."""
        return ["All Exhibitions"]

    def can_access_exhibition(self, exhibition_id: str) -> bool:
        """All-Access passes can access any exhibition."""
        return True

    def has_priority_seating(self) -> bool:
        """Check if this pass includes priority seating."""
        return self.priority_seating


class Reservation:
    """Represents a workshop reservation."""

    def __init__(self, reservation_id: str, attendee_id: str, workshop_id: str, reservation_date: str):
        """
        Initialize a Reservation.

        Args:
            reservation_id: Unique identifier for the reservation
            attendee_id: ID of the attendee making the reservation
            workshop_id: ID of the workshop being reserved
            reservation_date: Date the reservation was made
        """
        self.reservation_id = reservation_id
        self.attendee_id = attendee_id
        self.workshop_id = workshop_id
        self.reservation_date = reservation_date
        self.status = "confirmed"

    def cancel(self) -> None:
        """Cancel this reservation."""
        self.status = "cancelled"

    def is_active(self) -> bool:
        """Check if the reservation is active."""
        return self.status == "confirmed"

    def __str__(self) -> str:
        return f"Reservation {self.reservation_id} - Workshop {self.workshop_id} ({self.status})"


class Attendee:
    """Represents a conference attendee with account and profile management."""

    def __init__(self, attendee_id: str, username: str, password: str, name: str, email: str):
        """
        Initialize an Attendee.

        Args:
            attendee_id: Unique identifier for the attendee
            username: Username for login
            password: Password for login
            name: Full name of the attendee
            email: Email address
        """
        self.attendee_id = attendee_id
        self.username = username
        self.password = password
        self.name = name
        self.email = email
        self.passes: List[Pass] = []
        self.reservations: List[str] = []  # List of reservation IDs
        self.purchase_history: List[Dict] = []
        self.registration_date = datetime.now().strftime("%d/%m/%Y")

    def add_pass(self, pass_obj: Pass) -> None:
        """Add a pass to this attendee's account."""
        self.passes.append(pass_obj)
        self.purchase_history.append({
            "date": datetime.now().strftime("%d/%m/%Y"),
            "item": f"{pass_obj.pass_type} Pass",
            "pass_id": pass_obj.pass_id,
            "amount": pass_obj.price
        })

    def add_reservation(self, reservation_id: str) -> None:
        """Add a reservation to this attendee's account."""
        self.reservations.append(reservation_id)

    def remove_reservation(self, reservation_id: str) -> bool:
        """Remove a reservation from this attendee's account."""
        if reservation_id in self.reservations:
            self.reservations.remove(reservation_id)
            return True
        return False

    def get_active_passes(self) -> List[Pass]:
        """Get all active passes for this attendee."""
        return self.passes

    def can_reserve_workshop(self, exhibition_id: str) -> bool:
        """
        Check if attendee can reserve a workshop in the given exhibition.

        Args:
            exhibition_id: ID of the exhibition

        Returns:
            True if attendee has a valid pass for the exhibition
        """
        for pass_obj in self.passes:
            if pass_obj.can_access_exhibition(exhibition_id):
                return True
        return False

    def update_profile(self, name: str = None, email: str = None, password: str = None) -> None:
        """
        Update attendee profile information.

        Args:
            name: New name (optional)
            email: New email (optional)
            password: New password (optional)
        """
        if name:
            self.name = name
        if email:
            self.email = email
        if password:
            self.password = password

    def __str__(self) -> str:
        return f"Attendee: {self.name} ({self.username})"


class ConferenceSystem:
    """Main system class that manages all conference data and operations."""

    def __init__(self):
        """Initialize the Conference System."""
        self.attendees: Dict[str, Attendee] = {}
        self.exhibitions: Dict[str, Exhibition] = {}
        self.workshops: Dict[str, Workshop] = {}
        self.reservations: Dict[str, Reservation] = {}
        self.passes: Dict[str, Pass] = {}
        self._initialize_exhibitions()
        self.load_data()  # Auto-load from pickle on startup

    def _initialize_exhibitions(self) -> None:
        """Initialize the three exhibitions with their workshops."""
        # Exhibition 1: Climate Tech Innovations
        ex1 = Exhibition("EX1", "Climate Tech Innovations", "Explore innovations in climate tech, policy, and community action")
        ex1.add_workshop(Workshop("WS1", "Intro to Climate Data Tools", "10:30-11:30 AM", 30, "EX1"))
        ex1.add_workshop(Workshop("WS2", "Renewable Energy Systems", "12:30-1:30 PM", 25, "EX1"))
        ex1.add_workshop(Workshop("WS3", "Smart Agriculture Solutions", "2:30-3:30 PM", 20, "EX1"))
        self.exhibitions["EX1"] = ex1

        # Exhibition 2: Green Policy & Governance
        ex2 = Exhibition("EX2", "Green Policy & Governance", "Sustainable reporting and corporate environmental strategy")
        ex2.add_workshop(Workshop("WS4", "Policy Simulation Lab", "09:30-10:30 AM", 15, "EX2"))
        ex2.add_workshop(Workshop("WS5", "Sustainability Reporting 101", "12:00-1:00 PM", 20, "EX2"))
        ex2.add_workshop(Workshop("WS6", "Corporate Environmental Strategy", "2:00-3:00 PM", 25, "EX2"))
        self.exhibitions["EX2"] = ex2

        # Exhibition 3: Community Action & Impact
        ex3 = Exhibition("EX3", "Community Action & Impact", "Building low-carbon communities and circular economy practices")
        ex3.add_workshop(Workshop("WS7", "Building Low-Carbon Communities", "12:30-1:30 PM", 30, "EX3"))
        ex3.add_workshop(Workshop("WS8", "Waste Reduction Projects", "2:00-3:00 PM", 20, "EX3"))
        ex3.add_workshop(Workshop("WS9", "Circular Economy in Practice", "3:30-4:30 PM", 25, "EX3"))
        self.exhibitions["EX3"] = ex3

        # Add all workshops to the workshops dictionary
        for exhibition in self.exhibitions.values():
            for workshop in exhibition.workshops:
                self.workshops[workshop.workshop_id] = workshop

    # Attendee Management
    def register_attendee(self, username: str, password: str, name: str, email: str) -> Optional[Attendee]:
        """
        Register a new attendee.

        Args:
            username: Desired username
            password: Account password
            name: Full name
            email: Email address

        Returns:
            Attendee object if successful, None if username already exists
        """
        if username in [a.username for a in self.attendees.values()]:
            return None

        attendee_id = f"ATT{len(self.attendees) + 1:04d}"
        attendee = Attendee(attendee_id, username, password, name, email)
        self.attendees[attendee_id] = attendee
        self.save_data()  # Auto-save to pickle
        return attendee

    def login_attendee(self, username: str, password: str) -> Optional[Attendee]:
        """
        Authenticate an attendee.

        Args:
            username: Username
            password: Password

        Returns:
            Attendee object if credentials are valid, None otherwise
        """
        for attendee in self.attendees.values():
            if attendee.username == username and attendee.password == password:
                return attendee
        return None

    # Pass Management
    def purchase_pass(self, attendee: Attendee, pass_type: str, exhibition_id: str = None) -> Optional[Pass]:
        """
        Purchase a pass for an attendee.

        Args:
            attendee: Attendee purchasing the pass
            pass_type: Type of pass ("Exhibition" or "All-Access")
            exhibition_id: Required for Exhibition passes

        Returns:
            Pass object if successful, None otherwise
        """
        pass_id = f"GW-{pass_type[:3].upper()}-{len(self.passes) + 1:05d}"
        issue_date = datetime.now().strftime("%d / %B / %Y")

        if pass_type == "Exhibition":
            if not exhibition_id or exhibition_id not in self.exhibitions:
                return None
            pass_obj = ExhibitionPass(pass_id, attendee.name, issue_date, exhibition_id)
        elif pass_type == "All-Access":
            pass_obj = AllAccessPass(pass_id, attendee.name, issue_date)
        else:
            return None

        self.passes[pass_id] = pass_obj
        attendee.add_pass(pass_obj)
        self.save_data()  # Auto-save to pickle
        return pass_obj

    # Workshop Reservation Management
    def create_reservation(self, attendee: Attendee, workshop_id: str) -> Optional[Reservation]:
        """
        Create a workshop reservation for an attendee.

        Args:
            attendee: Attendee making the reservation
            workshop_id: ID of the workshop to reserve

        Returns:
            Reservation object if successful, None otherwise
        """
        if workshop_id not in self.workshops:
            return None

        workshop = self.workshops[workshop_id]

        # Check if attendee has appropriate pass
        if not attendee.can_reserve_workshop(workshop.exhibition_id):
            return None

        # Check workshop capacity
        if not workshop.is_available():
            return None

        # Create reservation
        reservation_id = f"RES{len(self.reservations) + 1:05d}"
        reservation_date = datetime.now().strftime("%d/%m/%Y")
        reservation = Reservation(reservation_id, attendee.attendee_id, workshop_id, reservation_date)

        # Add attendee to workshop
        if workshop.add_attendee(attendee.attendee_id):
            self.reservations[reservation_id] = reservation
            attendee.add_reservation(reservation_id)
            self.save_data()  # Auto-save to pickle
            return reservation

        return None

    def cancel_reservation(self, attendee: Attendee, reservation_id: str) -> bool:
        """
        Cancel a workshop reservation.

        Args:
            attendee: Attendee canceling the reservation
            reservation_id: ID of the reservation to cancel

        Returns:
            True if successful, False otherwise
        """
        if reservation_id not in self.reservations:
            return False

        reservation = self.reservations[reservation_id]

        if reservation.attendee_id != attendee.attendee_id:
            return False

        workshop = self.workshops[reservation.workshop_id]
        workshop.remove_attendee(attendee.attendee_id)
        reservation.cancel()
        attendee.remove_reservation(reservation_id)
        self.save_data()  # Auto-save to pickle
        return True

    def update_attendee_profile(self, attendee: Attendee, name: str = None,
                                email: str = None, password: str = None) -> bool:
        """
        Update attendee profile and save to pickle.

        Args:
            attendee: Attendee to update
            name: New name (optional)
            email: New email (optional)
            password: New password (optional)

        Returns:
            True if successful
        """
        attendee.update_profile(name, email, password)
        self.save_data()  # Auto-save to pickle
        return True

    def get_attendee_reservations(self, attendee: Attendee) -> List[Dict]:
        """
        Get all reservations for an attendee with workshop details.

        Args:
            attendee: Attendee to get reservations for

        Returns:
            List of dictionaries containing reservation and workshop information
        """
        result = []
        for res_id in attendee.reservations:
            if res_id in self.reservations:
                reservation = self.reservations[res_id]
                if reservation.is_active():
                    workshop = self.workshops[reservation.workshop_id]
                    result.append({
                        "reservation_id": res_id,
                        "workshop_name": workshop.name,
                        "workshop_time": workshop.time,
                        "exhibition": self.exhibitions[workshop.exhibition_id].name,
                        "reservation_date": reservation.reservation_date
                    })
        return result

    # Admin Functions
    def get_daily_sales(self) -> Dict[str, int]:
        """Get ticket sales statistics per day."""
        sales = {}
        for pass_obj in self.passes.values():
            date = pass_obj.issue_date
            if date not in sales:
                sales[date] = 0
            sales[date] += 1
        return sales

    def get_workshop_attendance(self) -> List[Dict]:
        """Get attendance statistics for all workshops."""
        result = []
        for workshop in self.workshops.values():
            result.append({
                "workshop_name": workshop.name,
                "exhibition": self.exhibitions[workshop.exhibition_id].name,
                "capacity": workshop.capacity,
                "current_attendance": workshop.current_attendance,
                "availability": workshop.get_availability_info()
            })
        return result

    def upgrade_pass(self, attendee: Attendee, pass_id: str) -> bool:
        """
        Upgrade an Exhibition pass to All-Access pass.

        Args:
            attendee: Attendee requesting the upgrade
            pass_id: ID of the pass to upgrade

        Returns:
            True if successful, False otherwise
        """
        # Find the pass in attendee's passes
        for i, pass_obj in enumerate(attendee.passes):
            if pass_obj.pass_id == pass_id and pass_obj.pass_type == "Exhibition":
                # Create new All-Access pass
                new_pass_id = f"GW-ALL-{len(self.passes) + 1:05d}"
                issue_date = datetime.now().strftime("%d / %B / %Y")
                new_pass = AllAccessPass(new_pass_id, attendee.name, issue_date)

                # Replace the old pass
                attendee.passes[i] = new_pass
                self.passes[new_pass_id] = new_pass

                # Add to purchase history
                attendee.purchase_history.append({
                    "date": datetime.now().strftime("%d/%m/%Y"),
                    "item": f"Upgrade to All-Access Pass",
                    "pass_id": new_pass_id,
                    "amount": 200.0  # Difference between 500 and 300
                })

                self.save_data()  # Auto-save to pickle
                return True
        return False

    # Data Persistence
    def save_data(self, filename: str = "conference_data.pkl") -> bool:
        """
        Save all system data to a pickle file.

        Args:
            filename: Name of the file to save to

        Returns:
            True if successful, False otherwise
        """
        try:
            data = {
                "attendees": self.attendees,
                "exhibitions": self.exhibitions,
                "workshops": self.workshops,
                "reservations": self.reservations,
                "passes": self.passes
            }
            with open(filename, 'wb') as f:
                pickle.dump(data, f)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False

    def load_data(self, filename: str = "conference_data.pkl") -> bool:
        """
        Load system data from a pickle file.

        Args:
            filename: Name of the file to load from

        Returns:
            True if successful, False otherwise
        """
        try:
            if os.path.exists(filename):
                with open(filename, 'rb') as f:
                    data = pickle.load(f)
                self.attendees = data.get("attendees", {})
                self.exhibitions = data.get("exhibitions", {})
                self.workshops = data.get("workshops", {})
                self.reservations = data.get("reservations", {})
                self.passes = data.get("passes", {})
                return True
            return False
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
