"""
GreenWave Conference Management System - GUI Application
This module contains all the Tkinter GUI interfaces for the conference management system.
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from typing import Optional
from models import ConferenceSystem, Attendee, Pass
from datetime import datetime


class AttendeeInterface:
    """GUI interface for attendee login, registration, and profile management."""

    def __init__(self, parent: tk.Tk, system: ConferenceSystem, on_login_success):
        """
        Initialize the Attendee Interface.

        Args:
            parent: Parent tkinter window
            system: ConferenceSystem instance
            on_login_success: Callback function when login is successful
        """
        self.parent = parent
        self.system = system
        self.on_login_success = on_login_success
        self.current_attendee: Optional[Attendee] = None

        self.frame = tk.Frame(parent, bg="#E8F5E9")
        self.frame.pack(fill=tk.BOTH, expand=True)

        self._create_login_interface()

    def _create_login_interface(self):
        """Create the login and registration interface."""
        # Clear frame
        for widget in self.frame.winfo_children():
            widget.destroy()

        # Title
        title_frame = tk.Frame(self.frame, bg="#2E7D32", height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)

        tk.Label(
            title_frame,
            text="GREENWAVE CONFERENCE 2026",
            font=("Arial", 20, "bold"),
            bg="#2E7D32",
            fg="white"
        ).pack(pady=20)

        # Main content
        content_frame = tk.Frame(self.frame, bg="#E8F5E9")
        content_frame.pack(expand=True, fill=tk.BOTH, padx=50, pady=30)

        # Login Section
        login_frame = tk.LabelFrame(
            content_frame,
            text="Login",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2E7D32",
            padx=20,
            pady=20
        )
        login_frame.grid(row=0, column=0, padx=20, pady=10, sticky="nsew")

        tk.Label(login_frame, text="Username:", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=5)
        self.login_username = tk.Entry(login_frame, font=("Arial", 11), width=25)
        self.login_username.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(login_frame, text="Password:", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.login_password = tk.Entry(login_frame, font=("Arial", 11), width=25, show="*")
        self.login_password.grid(row=1, column=1, pady=5, padx=10)

        tk.Button(
            login_frame,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="#2E7D32",
            fg="white",
            width=20,
            command=self._handle_login
        ).grid(row=2, column=0, columnspan=2, pady=15)

        # Registration Section
        register_frame = tk.LabelFrame(
            content_frame,
            text="Create Account",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#2E7D32",
            padx=20,
            pady=20
        )
        register_frame.grid(row=0, column=1, padx=20, pady=10, sticky="nsew")

        tk.Label(register_frame, text="Full Name:", font=("Arial", 11), bg="white").grid(row=0, column=0, sticky="w", pady=5)
        self.reg_name = tk.Entry(register_frame, font=("Arial", 11), width=25)
        self.reg_name.grid(row=0, column=1, pady=5, padx=10)

        tk.Label(register_frame, text="Email:", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w", pady=5)
        self.reg_email = tk.Entry(register_frame, font=("Arial", 11), width=25)
        self.reg_email.grid(row=1, column=1, pady=5, padx=10)

        tk.Label(register_frame, text="Username:", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", pady=5)
        self.reg_username = tk.Entry(register_frame, font=("Arial", 11), width=25)
        self.reg_username.grid(row=2, column=1, pady=5, padx=10)

        tk.Label(register_frame, text="Password:", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", pady=5)
        self.reg_password = tk.Entry(register_frame, font=("Arial", 11), width=25, show="*")
        self.reg_password.grid(row=3, column=1, pady=5, padx=10)

        tk.Button(
            register_frame,
            text="Register",
            font=("Arial", 12, "bold"),
            bg="#388E3C",
            fg="white",
            width=20,
            command=self._handle_register
        ).grid(row=4, column=0, columnspan=2, pady=15)

        content_frame.grid_columnconfigure(0, weight=1)
        content_frame.grid_columnconfigure(1, weight=1)

    def _handle_login(self):
        """Handle login button click."""
        username = self.login_username.get().strip()
        password = self.login_password.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Please enter both username and password")
            return

        attendee = self.system.login_attendee(username, password)
        if attendee:
            self.current_attendee = attendee
            messagebox.showinfo("Success", f"Welcome back, {attendee.name}!")
            self._show_attendee_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password")

    def _handle_register(self):
        """Handle registration button click."""
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        username = self.reg_username.get().strip()
        password = self.reg_password.get().strip()

        if not all([name, email, username, password]):
            messagebox.showerror("Error", "Please fill in all fields")
            return

        if "@" not in email:
            messagebox.showerror("Error", "Please enter a valid email address")
            return

        attendee = self.system.register_attendee(username, password, name, email)
        if attendee:
            messagebox.showinfo("Success", f"Account created successfully!\nYour ID: {attendee.attendee_id}")
            # Clear fields
            self.reg_name.delete(0, tk.END)
            self.reg_email.delete(0, tk.END)
            self.reg_username.delete(0, tk.END)
            self.reg_password.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Username already exists. Please choose another.")

    def _show_attendee_dashboard(self):
        """Show the attendee dashboard after successful login."""
        # Clear frame
        for widget in self.frame.winfo_children():
            widget.destroy()

        # Header
        header_frame = tk.Frame(self.frame, bg="#2E7D32", height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        tk.Label(
            header_frame,
            text=f"Welcome, {self.current_attendee.name}",
            font=("Arial", 16, "bold"),
            bg="#2E7D32",
            fg="white"
        ).pack(side=tk.LEFT, padx=20, pady=15)

        tk.Button(
            header_frame,
            text="Logout",
            font=("Arial", 10),
            bg="#C62828",
            fg="white",
            command=self._handle_logout
        ).pack(side=tk.RIGHT, padx=20)

        # Main content with tabs
        tab_control = ttk.Notebook(self.frame)

        # Profile Tab
        profile_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(profile_tab, text="My Profile")
        self._create_profile_tab(profile_tab)

        # Passes Tab
        passes_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(passes_tab, text="My Passes")
        self._create_passes_tab(passes_tab)

        # Reservations Tab
        reservations_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(reservations_tab, text="My Reservations")
        self._create_reservations_tab(reservations_tab)

        # Purchase History Tab
        history_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(history_tab, text="Purchase History")
        self._create_history_tab(history_tab)

        tab_control.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Action buttons
        action_frame = tk.Frame(self.frame, bg="#E8F5E9", height=70)
        action_frame.pack(fill=tk.X, side=tk.BOTTOM)
        action_frame.pack_propagate(False)

        tk.Button(
            action_frame,
            text="Purchase Passes",
            font=("Arial", 12, "bold"),
            bg="#1976D2",
            fg="white",
            width=20,
            command=lambda: self.on_login_success(self.current_attendee, "purchase")
        ).pack(side=tk.LEFT, padx=20, pady=15)

        tk.Button(
            action_frame,
            text="Reserve Workshops",
            font=("Arial", 12, "bold"),
            bg="#388E3C",
            fg="white",
            width=20,
            command=lambda: self.on_login_success(self.current_attendee, "reserve")
        ).pack(side=tk.LEFT, padx=20, pady=15)

    def _create_profile_tab(self, parent):
        """Create the profile information tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)

        tk.Label(
            frame,
            text="Profile Information",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).grid(row=0, column=0, columnspan=2, pady=20)

        fields = [
            ("Attendee ID:", self.current_attendee.attendee_id),
            ("Username:", self.current_attendee.username),
            ("Full Name:", self.current_attendee.name),
            ("Email:", self.current_attendee.email),
            ("Registration Date:", self.current_attendee.registration_date)
        ]

        for i, (label, value) in enumerate(fields, start=1):
            tk.Label(frame, text=label, font=("Arial", 12, "bold"), bg="white").grid(row=i, column=0, sticky="w", pady=10)
            tk.Label(frame, text=value, font=("Arial", 12), bg="white").grid(row=i, column=1, sticky="w", padx=20, pady=10)

        # Update profile button
        tk.Button(
            frame,
            text="Update Profile",
            font=("Arial", 11, "bold"),
            bg="#1976D2",
            fg="white",
            width=15,
            command=self._update_profile
        ).grid(row=len(fields)+1, column=0, columnspan=2, pady=20)

    def _create_passes_tab(self, parent):
        """Create the passes display tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(
            frame,
            text="My Conference Passes",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=10)

        if not self.current_attendee.passes:
            tk.Label(
                frame,
                text="You don't have any passes yet.\nClick 'Purchase Passes' to get started!",
                font=("Arial", 12),
                bg="white",
                fg="#666666"
            ).pack(pady=50)
        else:
            for pass_obj in self.current_attendee.passes:
                self._create_pass_card(frame, pass_obj)

    def _create_pass_card(self, parent, pass_obj: Pass):
        """Create a visual card for a pass."""
        card = tk.Frame(parent, bg="#F5F5F5", relief=tk.RAISED, borderwidth=2)
        card.pack(fill=tk.X, padx=20, pady=10)

        header = tk.Frame(card, bg="#2E7D32", height=40)
        header.pack(fill=tk.X)
        header.pack_propagate(False)

        tk.Label(
            header,
            text=f"{pass_obj.pass_type} Pass",
            font=("Arial", 14, "bold"),
            bg="#2E7D32",
            fg="white"
        ).pack(side=tk.LEFT, padx=15, pady=8)

        tk.Label(
            header,
            text=f"AED {pass_obj.price:.0f}",
            font=("Arial", 12, "bold"),
            bg="#2E7D32",
            fg="#FFD700"
        ).pack(side=tk.RIGHT, padx=15)

        content = tk.Frame(card, bg="#F5F5F5")
        content.pack(fill=tk.BOTH, padx=15, pady=15)

        details = pass_obj.get_pass_details()
        info_text = f"""
Pass ID: {details['pass_id']}
Holder: {details['holder_name']}
Issue Date: {details['issue_date']}
Valid: {details['validity']}
Hours: {details['hours']}
Access: {', '.join(details['access_scope'])}
        """

        tk.Label(
            content,
            text=info_text.strip(),
            font=("Arial", 10),
            bg="#F5F5F5",
            justify=tk.LEFT
        ).pack(anchor="w")

    def _create_reservations_tab(self, parent):
        """Create the reservations display tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(
            frame,
            text="My Workshop Reservations",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=10)

        reservations = self.system.get_attendee_reservations(self.current_attendee)

        if not reservations:
            tk.Label(
                frame,
                text="You don't have any workshop reservations yet.",
                font=("Arial", 12),
                bg="white",
                fg="#666666"
            ).pack(pady=50)
        else:
            # Create table
            columns = ("Reservation ID", "Workshop", "Time", "Exhibition", "Date")
            tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=150)

            for res in reservations:
                tree.insert("", tk.END, values=(
                    res["reservation_id"],
                    res["workshop_name"],
                    res["workshop_time"],
                    res["exhibition"],
                    res["reservation_date"]
                ))

            tree.pack(fill=tk.BOTH, expand=True, pady=10)

            # Cancel button
            tk.Button(
                frame,
                text="Cancel Selected Reservation",
                font=("Arial", 11, "bold"),
                bg="#C62828",
                fg="white",
                command=lambda: self._cancel_reservation(tree)
            ).pack(pady=10)

    def _create_history_tab(self, parent):
        """Create the purchase history tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(
            frame,
            text="Purchase History",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=10)

        if not self.current_attendee.purchase_history:
            tk.Label(
                frame,
                text="No purchase history available.",
                font=("Arial", 12),
                bg="white",
                fg="#666666"
            ).pack(pady=50)
        else:
            columns = ("Date", "Item", "Pass ID", "Amount")
            tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=150)

            total = 0
            for purchase in self.current_attendee.purchase_history:
                tree.insert("", tk.END, values=(
                    purchase["date"],
                    purchase["item"],
                    purchase["pass_id"],
                    f"AED {purchase['amount']:.0f}"
                ))
                total += purchase["amount"]

            tree.pack(fill=tk.BOTH, expand=True, pady=10)

            tk.Label(
                frame,
                text=f"Total Spent: AED {total:.0f}",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#2E7D32"
            ).pack(pady=10)

    def _update_profile(self):
        """Show dialog to update profile information."""
        dialog = tk.Toplevel(self.parent)
        dialog.title("Update Profile")
        dialog.geometry("400x300")
        dialog.resizable(False, False)

        tk.Label(dialog, text="Update Profile Information", font=("Arial", 14, "bold")).pack(pady=20)

        tk.Label(dialog, text="New Name (leave blank to keep current):").pack()
        name_entry = tk.Entry(dialog, width=30)
        name_entry.pack(pady=5)

        tk.Label(dialog, text="New Email (leave blank to keep current):").pack()
        email_entry = tk.Entry(dialog, width=30)
        email_entry.pack(pady=5)

        tk.Label(dialog, text="New Password (leave blank to keep current):").pack()
        password_entry = tk.Entry(dialog, width=30, show="*")
        password_entry.pack(pady=5)

        def save_changes():
            name = name_entry.get().strip()
            email = email_entry.get().strip()
            password = password_entry.get().strip()

            self.system.update_attendee_profile(
                self.current_attendee,
                name if name else None,
                email if email else None,
                password if password else None
            )
            messagebox.showinfo("Success", "Profile updated successfully!")
            dialog.destroy()
            self._show_attendee_dashboard()

        tk.Button(dialog, text="Save Changes", bg="#2E7D32", fg="white", command=save_changes).pack(pady=20)

    def _cancel_reservation(self, tree):
        """Cancel a selected reservation."""
        selection = tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a reservation to cancel")
            return

        item = tree.item(selection[0])
        reservation_id = item["values"][0]

        if messagebox.askyesno("Confirm", "Are you sure you want to cancel this reservation?"):
            if self.system.cancel_reservation(self.current_attendee, reservation_id):
                messagebox.showinfo("Success", "Reservation cancelled successfully!")
                self._show_attendee_dashboard()
            else:
                messagebox.showerror("Error", "Failed to cancel reservation")

    def _handle_logout(self):
        """Handle logout."""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.current_attendee = None
            self._create_login_interface()


class TicketPurchaseInterface:
    """GUI interface for purchasing conference passes."""

    def __init__(self, parent: tk.Tk, system: ConferenceSystem, attendee: Attendee, on_complete):
        """
        Initialize the Ticket Purchase Interface.

        Args:
            parent: Parent tkinter window
            system: ConferenceSystem instance
            attendee: Current logged-in attendee
            on_complete: Callback function when purchase is complete
        """
        self.parent = parent
        self.system = system
        self.attendee = attendee
        self.on_complete = on_complete

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill=tk.BOTH, expand=True)

        self._create_interface()

    def _create_interface(self):
        """Create the ticket purchase interface."""
        # Header
        header_frame = tk.Frame(self.frame, bg="#1976D2", height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        tk.Label(
            header_frame,
            text="PURCHASE CONFERENCE PASSES",
            font=("Arial", 18, "bold"),
            bg="#1976D2",
            fg="white"
        ).pack(pady=20)

        # Main content
        content_frame = tk.Frame(self.frame, bg="white")
        content_frame.pack(expand=True, fill=tk.BOTH, padx=40, pady=30)

        # Exhibition Pass Section
        self._create_pass_option(
            content_frame,
            "Exhibition Pass",
            "AED 300",
            [
                "Access to ONE selected exhibition",
                "Access to workshops in that exhibition",
                "Valid: April 15-18, 2026",
                "Hours: 9:00 AM - 6:00 PM daily"
            ],
            "#4CAF50",
            0,
            self._purchase_exhibition_pass
        )

        # All-Access Pass Section
        self._create_pass_option(
            content_frame,
            "All-Access Pass",
            "AED 500",
            [
                "Access to ALL exhibitions",
                "Access to ALL workshops",
                "Priority seating (check in 25 min before)",
                "Session recordings included",
                "Digital materials included",
                "Networking lounge access",
                "Certificate of participation"
            ],
            "#2196F3",
            1,
            self._purchase_all_access_pass
        )

        # Back button
        tk.Button(
            self.frame,
            text="← Back to Dashboard",
            font=("Arial", 11),
            bg="#757575",
            fg="white",
            command=self._go_back
        ).pack(pady=20)

    def _create_pass_option(self, parent, title, price, features, color, column, command):
        """Create a pass option card."""
        card = tk.Frame(parent, bg=color, relief=tk.RAISED, borderwidth=3)
        card.grid(row=0, column=column, padx=20, pady=10, sticky="nsew")

        # Title
        tk.Label(
            card,
            text=title,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="white"
        ).pack(pady=15)

        # Price
        tk.Label(
            card,
            text=price,
            font=("Arial", 24, "bold"),
            bg=color,
            fg="white"
        ).pack(pady=10)

        # Features
        features_frame = tk.Frame(card, bg="white")
        features_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        for feature in features:
            feature_label = tk.Label(
                features_frame,
                text=f"✓ {feature}",
                font=("Arial", 10),
                bg="white",
                fg="#333333",
                anchor="w"
            )
            feature_label.pack(fill=tk.X, pady=5, padx=10)

        # Purchase button
        tk.Button(
            card,
            text="Purchase",
            font=("Arial", 12, "bold"),
            bg="white",
            fg=color,
            width=20,
            height=2,
            command=command
        ).pack(pady=20)

        parent.grid_columnconfigure(column, weight=1)

    def _purchase_exhibition_pass(self):
        """Handle Exhibition Pass purchase."""
        # Create dialog to select exhibition
        dialog = tk.Toplevel(self.parent)
        dialog.title("Select Exhibition")
        dialog.geometry("600x550")
        dialog.resizable(False, False)

        tk.Label(
            dialog,
            text="Select an Exhibition",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        exhibitions = list(self.system.exhibitions.values())
        selected_ex = tk.StringVar()

        for ex in exhibitions:
            frame = tk.Frame(dialog, relief=tk.RAISED, borderwidth=1)
            frame.pack(fill=tk.X, padx=30, pady=10)

            tk.Radiobutton(
                frame,
                text=f"{ex.name}\n{ex.description}",
                variable=selected_ex,
                value=ex.exhibition_id,
                font=("Arial", 11),
                justify=tk.LEFT,
                wraplength=400
            ).pack(anchor="w", padx=10, pady=10)

        def confirm_purchase():
            ex_id = selected_ex.get()
            if not ex_id:
                messagebox.showwarning("Warning", "Please select an exhibition")
                return

            if self._confirm_payment(300):
                pass_obj = self.system.purchase_pass(self.attendee, "Exhibition", ex_id)
                if pass_obj:
                    messagebox.showinfo(
                        "Success",
                        f"Exhibition Pass purchased successfully!\n\n"
                        f"Pass ID: {pass_obj.pass_id}\n"
                        f"Exhibition: {self.system.exhibitions[ex_id].name}"
                    )
                    dialog.destroy()
                    self._go_back()
                else:
                    messagebox.showerror("Error", "Failed to purchase pass")

        tk.Button(
            dialog,
            text="Confirm Purchase",
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            width=25,
            height=2,
            command=confirm_purchase
        ).pack(pady=30)

    def _purchase_all_access_pass(self):
        """Handle All-Access Pass purchase."""
        if self._confirm_payment(500):
            pass_obj = self.system.purchase_pass(self.attendee, "All-Access")
            if pass_obj:
                messagebox.showinfo(
                    "Success",
                    f"All-Access Pass purchased successfully!\n\n"
                    f"Pass ID: {pass_obj.pass_id}\n"
                    f"You now have access to all exhibitions and workshops!"
                )
                self._go_back()
            else:
                messagebox.showerror("Error", "Failed to purchase pass")

    def _confirm_payment(self, amount):
        """Show payment confirmation dialog."""
        dialog = tk.Toplevel(self.parent)
        dialog.title("Payment")
        dialog.geometry("400x350")
        dialog.resizable(False, False)

        tk.Label(
            dialog,
            text="Payment Information",
            font=("Arial", 16, "bold")
        ).pack(pady=20)

        tk.Label(dialog, text=f"Amount: AED {amount}", font=("Arial", 14)).pack(pady=10)

        tk.Label(dialog, text="Payment Method:").pack(pady=5)
        payment_method = ttk.Combobox(dialog, values=["Credit Card", "Debit Card", "PayPal"], state="readonly", width=25)
        payment_method.set("Credit Card")
        payment_method.pack()

        tk.Label(dialog, text="Card Number:").pack(pady=5)
        card_entry = tk.Entry(dialog, width=28)
        card_entry.pack()

        tk.Label(dialog, text="CVV:").pack(pady=5)
        cvv_entry = tk.Entry(dialog, width=28, show="*")
        cvv_entry.pack()

        result = {"confirmed": False}

        def confirm():
            if not card_entry.get() or not cvv_entry.get():
                messagebox.showwarning("Warning", "Please fill in all payment details")
                return
            result["confirmed"] = True
            dialog.destroy()

        tk.Button(
            dialog,
            text="Confirm Payment",
            font=("Arial", 12, "bold"),
            bg="#2E7D32",
            fg="white",
            command=confirm
        ).pack(pady=20)

        dialog.wait_window()
        return result["confirmed"]

    def _go_back(self):
        """Go back to previous screen."""
        self.frame.destroy()
        self.on_complete()


class WorkshopReservationInterface:
    """GUI interface for reserving workshops."""

    def __init__(self, parent: tk.Tk, system: ConferenceSystem, attendee: Attendee, on_complete):
        """
        Initialize the Workshop Reservation Interface.

        Args:
            parent: Parent tkinter window
            system: ConferenceSystem instance
            attendee: Current logged-in attendee
            on_complete: Callback function when complete
        """
        self.parent = parent
        self.system = system
        self.attendee = attendee
        self.on_complete = on_complete

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill=tk.BOTH, expand=True)

        self._create_interface()

    def _create_interface(self):
        """Create the workshop reservation interface."""
        # Header
        header_frame = tk.Frame(self.frame, bg="#388E3C", height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        tk.Label(
            header_frame,
            text="RESERVE WORKSHOPS",
            font=("Arial", 18, "bold"),
            bg="#388E3C",
            fg="white"
        ).pack(pady=20)

        # Check if attendee has any passes
        if not self.attendee.passes:
            tk.Label(
                self.frame,
                text="You need to purchase a pass before reserving workshops.",
                font=("Arial", 14),
                fg="#C62828"
            ).pack(pady=50)

            tk.Button(
                self.frame,
                text="← Back to Dashboard",
                font=("Arial", 11),
                bg="#757575",
                fg="white",
                command=self._go_back
            ).pack(pady=20)
            return

        # Main content
        content_frame = tk.Frame(self.frame, bg="white")
        content_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=20)

        # Create tabs for each exhibition
        tab_control = ttk.Notebook(content_frame)

        for ex_id, exhibition in self.system.exhibitions.items():
            # Check if attendee can access this exhibition
            can_access = any(p.can_access_exhibition(ex_id) for p in self.attendee.passes)

            tab = tk.Frame(tab_control, bg="white")
            tab_control.add(tab, text=exhibition.name)

            if can_access:
                self._create_exhibition_tab(tab, exhibition)
            else:
                tk.Label(
                    tab,
                    text=f"You don't have access to this exhibition.\nPurchase an appropriate pass to reserve workshops.",
                    font=("Arial", 12),
                    fg="#C62828"
                ).pack(pady=50)

        tab_control.pack(expand=True, fill=tk.BOTH)

        # Back button
        tk.Button(
            self.frame,
            text="← Back to Dashboard",
            font=("Arial", 11),
            bg="#757575",
            fg="white",
            command=self._go_back
        ).pack(pady=20)

    def _create_exhibition_tab(self, parent, exhibition):
        """Create workshop list for an exhibition."""
        tk.Label(
            parent,
            text=f"{exhibition.name}",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=15)

        tk.Label(
            parent,
            text=exhibition.description,
            font=("Arial", 11),
            bg="white",
            fg="#666666"
        ).pack(pady=5)

        # Workshops list
        for workshop in exhibition.workshops:
            self._create_workshop_card(parent, workshop)

    def _create_workshop_card(self, parent, workshop):
        """Create a card for a workshop."""
        card = tk.Frame(parent, bg="#F5F5F5", relief=tk.RAISED, borderwidth=1)
        card.pack(fill=tk.X, padx=20, pady=10)

        # Workshop info
        info_frame = tk.Frame(card, bg="#F5F5F5")
        info_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=15)

        tk.Label(
            info_frame,
            text=workshop.name,
            font=("Arial", 13, "bold"),
            bg="#F5F5F5"
        ).pack(anchor="w")

        tk.Label(
            info_frame,
            text=f"Time: {workshop.time}",
            font=("Arial", 11),
            bg="#F5F5F5",
            fg="#555555"
        ).pack(anchor="w", pady=3)

        availability_color = "#4CAF50" if workshop.is_available() else "#C62828"
        tk.Label(
            info_frame,
            text=f"Availability: {workshop.get_availability_info()}",
            font=("Arial", 10),
            bg="#F5F5F5",
            fg=availability_color
        ).pack(anchor="w", pady=3)

        # Reserve button
        button_frame = tk.Frame(card, bg="#F5F5F5")
        button_frame.pack(side=tk.RIGHT, padx=15, pady=15)

        # Check if already reserved
        already_reserved = any(
            r.workshop_id == workshop.workshop_id and r.is_active()
            for r in self.system.reservations.values()
            if r.attendee_id == self.attendee.attendee_id
        )

        if already_reserved:
            tk.Label(
                button_frame,
                text="✓ Reserved",
                font=("Arial", 11, "bold"),
                fg="#4CAF50",
                bg="#F5F5F5"
            ).pack()
        elif workshop.is_available():
            tk.Button(
                button_frame,
                text="Reserve",
                font=("Arial", 11, "bold"),
                bg="#388E3C",
                fg="white",
                width=12,
                command=lambda w=workshop: self._reserve_workshop(w)
            ).pack()
        else:
            tk.Label(
                button_frame,
                text="FULL",
                font=("Arial", 11, "bold"),
                fg="#C62828",
                bg="#F5F5F5"
            ).pack()

    def _reserve_workshop(self, workshop):
        """Reserve a workshop."""
        if messagebox.askyesno(
            "Confirm Reservation",
            f"Reserve workshop:\n\n{workshop.name}\n{workshop.time}\n\nConfirm reservation?"
        ):
            reservation = self.system.create_reservation(self.attendee, workshop.workshop_id)
            if reservation:
                messagebox.showinfo(
                    "Success",
                    f"Workshop reserved successfully!\n\nReservation ID: {reservation.reservation_id}\n"
                    f"Workshop: {workshop.name}\n"
                    f"Time: {workshop.time}"
                )
                # Refresh the interface
                self.frame.destroy()
                self.__init__(self.parent, self.system, self.attendee, self.on_complete)
            else:
                messagebox.showerror("Error", "Failed to create reservation. You may not have the required pass.")

    def _go_back(self):
        """Go back to previous screen."""
        self.frame.destroy()
        self.on_complete()


class AdminDashboard:
    """GUI interface for administrators to monitor system statistics."""

    def __init__(self, parent: tk.Tk, system: ConferenceSystem):
        """
        Initialize the Admin Dashboard.

        Args:
            parent: Parent tkinter window
            system: ConferenceSystem instance
        """
        self.parent = parent
        self.system = system

        self.frame = tk.Frame(parent, bg="white")
        self.frame.pack(fill=tk.BOTH, expand=True)

        self._create_interface()

    def _create_interface(self):
        """Create the admin dashboard interface."""
        # Header
        header_frame = tk.Frame(self.frame, bg="#D32F2F", height=70)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)

        tk.Label(
            header_frame,
            text="ADMIN DASHBOARD",
            font=("Arial", 18, "bold"),
            bg="#D32F2F",
            fg="white"
        ).pack(pady=20)

        # Main content with tabs
        tab_control = ttk.Notebook(self.frame)

        # Sales Tab
        sales_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(sales_tab, text="Ticket Sales")
        self._create_sales_tab(sales_tab)

        # Workshops Tab
        workshops_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(workshops_tab, text="Workshop Attendance")
        self._create_workshops_tab(workshops_tab)

        # Statistics Tab
        stats_tab = tk.Frame(tab_control, bg="white")
        tab_control.add(stats_tab, text="Statistics")
        self._create_stats_tab(stats_tab)

        tab_control.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        # Refresh button
        tk.Button(
            self.frame,
            text="Refresh Data",
            font=("Arial", 12, "bold"),
            bg="#1976D2",
            fg="white",
            command=self._refresh_data
        ).pack(pady=20)

    def _create_sales_tab(self, parent):
        """Create the ticket sales tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(
            frame,
            text="Daily Ticket Sales",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=10)

        # Sales data
        sales = self.system.get_daily_sales()

        if not sales:
            tk.Label(
                frame,
                text="No sales data available yet.",
                font=("Arial", 12),
                bg="white",
                fg="#666666"
            ).pack(pady=50)
        else:
            columns = ("Date", "Passes Sold")
            tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

            for col in columns:
                tree.heading(col, text=col)
                tree.column(col, width=200)

            total_sales = 0
            for date, count in sales.items():
                tree.insert("", tk.END, values=(date, count))
                total_sales += count

            tree.pack(fill=tk.BOTH, expand=True, pady=10)

            tk.Label(
                frame,
                text=f"Total Passes Sold: {total_sales}",
                font=("Arial", 14, "bold"),
                bg="white",
                fg="#2E7D32"
            ).pack(pady=10)

    def _create_workshops_tab(self, parent):
        """Create the workshop attendance tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(
            frame,
            text="Workshop Capacity and Attendance",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=10)

        # Workshop data
        workshops = self.system.get_workshop_attendance()

        columns = ("Workshop", "Exhibition", "Capacity", "Attendance", "Status")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=15)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for workshop in workshops:
            tree.insert("", tk.END, values=(
                workshop["workshop_name"],
                workshop["exhibition"],
                workshop["capacity"],
                workshop["current_attendance"],
                workshop["availability"]
            ))

        tree.pack(fill=tk.BOTH, expand=True, pady=10)

    def _create_stats_tab(self, parent):
        """Create the general statistics tab."""
        frame = tk.Frame(parent, bg="white")
        frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        tk.Label(
            frame,
            text="System Statistics",
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2E7D32"
        ).pack(pady=20)

        # Calculate statistics
        total_attendees = len(self.system.attendees)
        total_passes = len(self.system.passes)
        total_reservations = sum(1 for r in self.system.reservations.values() if r.is_active())

        exhibition_passes = sum(1 for p in self.system.passes.values() if p.pass_type == "Exhibition")
        all_access_passes = sum(1 for p in self.system.passes.values() if p.pass_type == "All-Access")

        total_revenue = sum(p.price for p in self.system.passes.values())

        stats = [
            ("Total Registered Attendees", total_attendees),
            ("Total Passes Sold", total_passes),
            ("Exhibition Passes", exhibition_passes),
            ("All-Access Passes", all_access_passes),
            ("Active Workshop Reservations", total_reservations),
            ("Total Revenue", f"AED {total_revenue:.0f}")
        ]

        for label, value in stats:
            stat_frame = tk.Frame(frame, bg="#F5F5F5", relief=tk.RAISED, borderwidth=1)
            stat_frame.pack(fill=tk.X, pady=10)

            tk.Label(
                stat_frame,
                text=label,
                font=("Arial", 12, "bold"),
                bg="#F5F5F5"
            ).pack(side=tk.LEFT, padx=20, pady=15)

            tk.Label(
                stat_frame,
                text=str(value),
                font=("Arial", 14, "bold"),
                bg="#F5F5F5",
                fg="#1976D2"
            ).pack(side=tk.RIGHT, padx=20, pady=15)

    def _refresh_data(self):
        """Refresh all data in the dashboard."""
        # Destroy and recreate the interface
        self.frame.destroy()
        self.frame = tk.Frame(self.parent, bg="white")
        self.frame.pack(fill=tk.BOTH, expand=True)
        self._create_interface()
        messagebox.showinfo("Refreshed", "Dashboard data has been refreshed!")


class MainApplication:
    """Main application controller that manages all interfaces."""

    def __init__(self):
        """Initialize the main application."""
        self.root = tk.Tk()
        self.root.title("GreenWave Conference Management System")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)

        # Initialize the conference system
        self.system = ConferenceSystem()
        self.system.load_data()

        self.current_attendee: Optional[Attendee] = None
        self.current_interface = None

        # Create menu bar
        self._create_menu()

        # Show initial interface
        self._show_attendee_interface()

    def _create_menu(self):
        """Create the application menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Save Data", command=self._save_data)
        file_menu.add_command(label="Load Data", command=self._load_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self._exit_app)

        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Attendee Login", command=self._show_attendee_interface)
        view_menu.add_command(label="Admin Dashboard", command=self._show_admin_dashboard)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)

    def _clear_window(self):
        """Clear all widgets from the window."""
        for widget in self.root.winfo_children():
            if not isinstance(widget, tk.Menu):
                widget.destroy()

    def _show_attendee_interface(self):
        """Show the attendee login/registration interface."""
        self._clear_window()
        self.current_interface = AttendeeInterface(
            self.root,
            self.system,
            self._handle_attendee_action
        )

    def _handle_attendee_action(self, attendee: Attendee, action: str):
        """Handle actions from the attendee interface."""
        self.current_attendee = attendee

        if action == "purchase":
            self._show_ticket_purchase()
        elif action == "reserve":
            self._show_workshop_reservation()

    def _show_ticket_purchase(self):
        """Show the ticket purchase interface."""
        self._clear_window()
        self.current_interface = TicketPurchaseInterface(
            self.root,
            self.system,
            self.current_attendee,
            self._return_to_attendee_dashboard
        )

    def _show_workshop_reservation(self):
        """Show the workshop reservation interface."""
        self._clear_window()
        self.current_interface = WorkshopReservationInterface(
            self.root,
            self.system,
            self.current_attendee,
            self._return_to_attendee_dashboard
        )

    def _return_to_attendee_dashboard(self):
        """Return to the attendee dashboard."""
        self._clear_window()
        interface = AttendeeInterface(
            self.root,
            self.system,
            self._handle_attendee_action
        )
        interface.current_attendee = self.current_attendee
        interface._show_attendee_dashboard()
        self.current_interface = interface

    def _show_admin_dashboard(self):
        """Show the admin dashboard."""
        self._clear_window()
        self.current_interface = AdminDashboard(self.root, self.system)

    def _save_data(self):
        """Save all data to file."""
        if self.system.save_data():
            messagebox.showinfo("Success", "Data saved successfully!")
        else:
            messagebox.showerror("Error", "Failed to save data")

    def _load_data(self):
        """Load data from file."""
        if self.system.load_data():
            messagebox.showinfo("Success", "Data loaded successfully!")
            self._show_attendee_interface()
        else:
            messagebox.showwarning("Warning", "No saved data found")

    def _show_about(self):
        """Show about dialog."""
        messagebox.showinfo(
            "About",
            "GreenWave Conference Management System\n\n"
            "Version 1.0\n\n"
            "A comprehensive system for managing conference passes,\n"
            "workshop reservations, and attendee information.\n\n"
            "April 15-18, 2026\n"
            "Zayed University - AUH Campus"
        )

    def _exit_app(self):
        """Exit the application."""
        if messagebox.askyesno("Exit", "Save data before exiting?"):
            self.system.save_data()
        self.root.quit()

    def run(self):
        """Start the application."""
        self.root.mainloop()


if __name__ == "__main__":
    app = MainApplication()
    app.run()
