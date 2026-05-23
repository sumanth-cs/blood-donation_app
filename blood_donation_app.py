# # import tkinter as tk
# # from tkinter import ttk, messagebox, scrolledtext
# # from datetime import datetime
# # import json
# # import os

# # class BloodDonationApp:
# #     def __init__(self, root):
# #         self.root = root
# #         self.root.title("LifeSaver - Blood Donation Management System")
# #         self.root.geometry("1000x700")
# #         self.root.configure(bg='#f0f0f0')
        
# #         # Initialize donors list
# #         self.donors = []
        
# #         # Load existing data if available
# #         self.load_data()
        
# #         # Setup style
# #         self.setup_styles()
        
# #         # Create main frame
# #         self.main_frame = ttk.Frame(root, padding="10")
# #         self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
# #         # Configure grid weights
# #         root.columnconfigure(0, weight=1)
# #         root.rowconfigure(0, weight=1)
# #         self.main_frame.columnconfigure(1, weight=1)
# #         self.main_frame.rowconfigure(1, weight=1)
        
# #         # Create header
# #         self.create_header()
        
# #         # Create status bar (moved this up)
# #         self.create_status_bar()
        
# #         # Create notebook (tabs)
# #         self.create_notebook()
        
# #     def setup_styles(self):
# #         style = ttk.Style()
# #         style.theme_use('clam')
        
# #         # Configure styles
# #         style.configure('Header.TLabel', 
# #                        background='#c40b0b', 
# #                        foreground='white', 
# #                        font=('Arial', 18, 'bold'),
# #                        padding=10)
        
# #         style.configure('Title.TLabel',
# #                        font=('Arial', 14, 'bold'),
# #                        foreground='#333333')
        
# #         style.configure('Button.TButton',
# #                        font=('Arial', 10),
# #                        padding=5)
        
# #         style.configure('Success.TButton',
# #                        font=('Arial', 10, 'bold'),
# #                        foreground='white',
# #                        background='#28a745',
# #                        padding=5)
        
# #         style.configure('TNotebook',
# #                        tabposition='n')
        
# #         style.configure('TNotebook.Tab',
# #                        font=('Arial', 10, 'bold'),
# #                        padding=(10, 5))
        
# #         style.map('Success.TButton',
# #                  background=[('active', '#218838')])
        
# #     def create_header(self):
# #         header_frame = ttk.Frame(self.main_frame)
# #         header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
# #         header_label = ttk.Label(header_frame, 
# #                                 text="LifeSaver - Blood Donation Management System", 
# #                                 style='Header.TLabel',
# #                                 anchor=tk.CENTER)
# #         header_label.pack(fill=tk.X)
        
# #     def create_status_bar(self):
# #         status_frame = ttk.Frame(self.main_frame)
# #         status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
# #         self.status_var = tk.StringVar(value="Ready")
# #         status_label = ttk.Label(status_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
# #         status_label.pack(fill=tk.X)
        
# #     def create_notebook(self):
# #         notebook = ttk.Notebook(self.main_frame)
# #         notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
# #         # Create tabs
# #         self.register_tab = ttk.Frame(notebook, padding="10")
# #         self.donors_tab = ttk.Frame(notebook, padding="10")
# #         self.search_tab = ttk.Frame(notebook, padding="10")
# #         self.stats_tab = ttk.Frame(notebook, padding="10")
        
# #         notebook.add(self.register_tab, text="Register Donor")
# #         notebook.add(self.donors_tab, text="View Donors")
# #         notebook.add(self.search_tab, text="Search Donors")
# #         notebook.add(self.stats_tab, text="Statistics")
        
# #         # Setup each tab
# #         self.setup_register_tab()
# #         self.setup_donors_tab()
# #         self.setup_search_tab()
# #         self.setup_stats_tab()
        
# #     def setup_register_tab(self):
# #         # Title
# #         title_label = ttk.Label(self.register_tab, 
# #                                text="Register New Blood Donor", 
# #                                style='Title.TLabel')
# #         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
# #         # Form fields
# #         labels = ["Full Name:", "Age:", "Blood Group:", "Phone:", "Email:", "Address:", "Last Donation Date:"]
# #         self.entries = {}
        
# #         for i, label in enumerate(labels):
# #             ttk.Label(self.register_tab, text=label).grid(row=i+1, column=0, sticky=tk.W, pady=5, padx=5)
# #             entry = ttk.Entry(self.register_tab, width=40)
# #             entry.grid(row=i+1, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
# #             self.entries[label.split(":")[0].lower().replace(" ", "_")] = entry
        
# #         # Blood group combobox
# #         blood_group_combo = ttk.Combobox(self.register_tab, 
# #                                         values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
# #                                         state="readonly",
# #                                         width=37)
# #         blood_group_combo.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
# #         self.entries["blood_group"] = blood_group_combo
        
# #         # Last donation date format hint
# #         date_hint = ttk.Label(self.register_tab, text="Format: YYYY-MM-DD (leave blank if first donation)")
# #         date_hint.grid(row=8, column=1, sticky=tk.W, padx=5)
        
# #         # Buttons
# #         button_frame = ttk.Frame(self.register_tab)
# #         button_frame.grid(row=9, column=0, columnspan=2, pady=20)
        
# #         clear_btn = ttk.Button(button_frame, text="Clear", command=self.clear_form)
# #         clear_btn.pack(side=tk.LEFT, padx=5)
        
# #         register_btn = ttk.Button(button_frame, text="Register Donor", command=self.register_donor, style='Success.TButton')
# #         register_btn.pack(side=tk.LEFT, padx=5)
        
# #         # Configure grid weights
# #         self.register_tab.columnconfigure(1, weight=1)
        
# #     def setup_donors_tab(self):
# #         # Title
# #         title_label = ttk.Label(self.donors_tab, 
# #                                text="Registered Blood Donors", 
# #                                style='Title.TLabel')
# #         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
# #         # Create treeview with scrollbar
# #         tree_frame = ttk.Frame(self.donors_tab)
# #         tree_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
# #         columns = ("name", "age", "blood_group", "phone", "email", "last_donation")
# #         self.donor_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
# #         # Define headings
# #         self.donor_tree.heading("name", text="Name")
# #         self.donor_tree.heading("age", text="Age")
# #         self.donor_tree.heading("blood_group", text="Blood Group")
# #         self.donor_tree.heading("phone", text="Phone")
# #         self.donor_tree.heading("email", text="Email")
# #         self.donor_tree.heading("last_donation", text="Last Donation")
        
# #         # Define column widths
# #         self.donor_tree.column("name", width=150)
# #         self.donor_tree.column("age", width=50)
# #         self.donor_tree.column("blood_group", width=80)
# #         self.donor_tree.column("phone", width=120)
# #         self.donor_tree.column("email", width=150)
# #         self.donor_tree.column("last_donation", width=100)
        
# #         # Add scrollbar
# #         scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.donor_tree.yview)
# #         self.donor_tree.configure(yscrollcommand=scrollbar.set)
        
# #         # Grid tree and scrollbar
# #         self.donor_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
# #         scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
# #         # Button frame
# #         button_frame = ttk.Frame(self.donors_tab)
# #         button_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
# #         refresh_btn = ttk.Button(button_frame, text="Refresh", command=self.load_donor_tree)
# #         refresh_btn.pack(side=tk.LEFT, padx=5)
        
# #         delete_btn = ttk.Button(button_frame, text="Delete Selected", command=self.delete_donor)
# #         delete_btn.pack(side=tk.LEFT, padx=5)
        
# #         # Configure grid weights
# #         self.donors_tab.columnconfigure(0, weight=1)
# #         self.donors_tab.rowconfigure(1, weight=1)
# #         tree_frame.columnconfigure(0, weight=1)
# #         tree_frame.rowconfigure(0, weight=1)
        
# #         # Load data into treeview
# #         self.load_donor_tree()
        
# #     def setup_search_tab(self):
# #         # Title
# #         title_label = ttk.Label(self.search_tab, 
# #                                text="Search Blood Donors", 
# #                                style='Title.TLabel')
# #         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
# #         # Search criteria
# #         ttk.Label(self.search_tab, text="Search by:").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
        
# #         search_options = ["Name", "Blood Group", "Location"]
# #         self.search_by = tk.StringVar(value="Name")
        
# #         search_frame = ttk.Frame(self.search_tab)
# #         search_frame.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        
# #         for i, option in enumerate(search_options):
# #             rb = ttk.Radiobutton(search_frame, text=option, value=option, variable=self.search_by)
# #             rb.pack(side=tk.LEFT, padx=10)
        
# #         # Search input
# #         ttk.Label(self.search_tab, text="Search term:").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
# #         self.search_term = ttk.Entry(self.search_tab, width=40)
# #         self.search_term.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        
# #         # Search button
# #         search_btn = ttk.Button(self.search_tab, text="Search", command=self.search_donors)
# #         search_btn.grid(row=3, column=1, sticky=tk.W, pady=10, padx=5)
        
# #         # Results area
# #         results_frame = ttk.LabelFrame(self.search_tab, text="Search Results", padding="10")
# #         results_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
# #         self.search_results = scrolledtext.ScrolledText(results_frame, width=80, height=15)
# #         self.search_results.pack(fill=tk.BOTH, expand=True)
        
# #         # Configure grid weights
# #         self.search_tab.columnconfigure(1, weight=1)
# #         self.search_tab.rowconfigure(4, weight=1)
        
# #     def setup_stats_tab(self):
# #         # Title
# #         title_label = ttk.Label(self.stats_tab, 
# #                                text="Blood Donation Statistics", 
# #                                style='Title.TLabel')
# #         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
# #         # Stats frame
# #         stats_frame = ttk.Frame(self.stats_tab)
# #         stats_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
# #         # Calculate statistics
# #         total_donors = len(self.donors)
        
# #         blood_groups = {}
# #         for donor in self.donors:
# #             bg = donor.get('blood_group', 'Unknown')
# #             blood_groups[bg] = blood_groups.get(bg, 0) + 1
        
# #         # Display statistics
# #         ttk.Label(stats_frame, text=f"Total Donors: {total_donors}", 
# #                  font=('Arial', 12, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=10)
        
# #         ttk.Label(stats_frame, text="Blood Group Distribution:", 
# #                  font=('Arial', 11, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=5)
        
# #         row = 2
# #         for bg, count in blood_groups.items():
# #             percentage = (count / total_donors * 100) if total_donors > 0 else 0
# #             ttk.Label(stats_frame, 
# #                      text=f"{bg}: {count} donors ({percentage:.1f}%)").grid(row=row, column=0, sticky=tk.W)
# #             row += 1
        
# #         # Recent donations frame
# #         recent_frame = ttk.LabelFrame(self.stats_tab, text="Recent Donations", padding="10")
# #         recent_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=20)
        
# #         # Get recent donations (last 5)
# #         recent_donations = []
# #         for donor in self.donors:
# #             if donor.get('last_donation_date') and donor.get('last_donation_date') != 'Never':
# #                 recent_donations.append(donor)
        
# #         recent_donations = sorted(recent_donations, 
# #                                  key=lambda x: x.get('last_donation_date', '2000-01-01'), 
# #                                  reverse=True)[:5]
        
# #         for i, donor in enumerate(recent_donations):
# #             donation_text = f"{donor.get('name', 'Unknown')} ({donor.get('blood_group', 'Unknown')}) - {donor.get('last_donation_date', 'Never')}"
# #             ttk.Label(recent_frame, text=donation_text).grid(row=i, column=0, sticky=tk.W)
        
# #         # Configure grid weights
# #         self.stats_tab.columnconfigure(0, weight=1)
        
# #     def register_donor(self):
# #         # Get form data
# #         donor_data = {}
# #         for key, entry in self.entries.items():
# #             donor_data[key] = entry.get().strip()
        
# #         # Validate required fields
# #         if not donor_data['name']:
# #             messagebox.showerror("Error", "Please enter donor name")
# #             return
            
# #         if not donor_data['age'].isdigit() or not (18 <= int(donor_data['age']) <= 65):
# #             messagebox.showerror("Error", "Please enter a valid age (18-65)")
# #             return
            
# #         if not donor_data['blood_group']:
# #             messagebox.showerror("Error", "Please select blood group")
# #             return
            
# #         # Add registration date
# #         donor_data['registration_date'] = datetime.now().strftime("%Y-%m-%d")
        
# #         # If no last donation date, set to empty
# #         if not donor_data['last_donation_date']:
# #             donor_data['last_donation_date'] = "Never"
        
# #         # Add to donors list
# #         self.donors.append(donor_data)
        
# #         # Save data
# #         self.save_data()
        
# #         # Update status
# #         self.status_var.set(f"Donor {donor_data['name']} registered successfully!")
        
# #         # Show success message
# #         messagebox.showinfo("Success", f"Donor {donor_data['name']} has been registered successfully!")
        
# #         # Clear form
# #         self.clear_form()
        
# #         # Refresh donor tree
# #         self.load_donor_tree()
        
# #     def clear_form(self):
# #         for key, entry in self.entries.items():
# #             if key != 'blood_group':  # Don't clear combobox selection
# #                 entry.delete(0, tk.END)
# #             else:
# #                 entry.set('')
        
# #     def load_donor_tree(self):
# #         # Clear existing items
# #         for item in self.donor_tree.get_children():
# #             self.donor_tree.delete(item)
            
# #         # Add donors to treeview
# #         for donor in self.donors:
# #             self.donor_tree.insert("", tk.END, values=(
# #                 donor.get('name', ''),
# #                 donor.get('age', ''),
# #                 donor.get('blood_group', ''),
# #                 donor.get('phone', ''),
# #                 donor.get('email', ''),
# #                 donor.get('last_donation_date', 'Never')
# #             ))
            
# #         self.status_var.set(f"Loaded {len(self.donors)} donors")
        
# #     def delete_donor(self):
# #         selected = self.donor_tree.selection()
# #         if not selected:
# #             messagebox.showwarning("Warning", "Please select a donor to delete")
# #             return
            
# #         # Confirm deletion
# #         item = self.donor_tree.item(selected[0])
# #         donor_name = item['values'][0]
        
# #         if messagebox.askyesno("Confirm", f"Are you sure you want to delete {donor_name}?"):
# #             # Remove from list
# #             index = self.donor_tree.index(selected[0])
# #             self.donors.pop(index)
            
# #             # Save data
# #             self.save_data()
            
# #             # Refresh tree
# #             self.load_donor_tree()
            
# #             self.status_var.set(f"Donor {donor_name} deleted successfully")
            
# #     def search_donors(self):
# #         search_by = self.search_by.get()
# #         term = self.search_term.get().strip().lower()
        
# #         if not term:
# #             messagebox.showwarning("Warning", "Please enter a search term")
# #             return
            
# #         results = []
# #         for donor in self.donors:
# #             if search_by == "Name" and term in donor.get('name', '').lower():
# #                 results.append(donor)
# #             elif search_by == "Blood Group" and term in donor.get('blood_group', '').lower():
# #                 results.append(donor)
# #             elif search_by == "Location" and term in donor.get('address', '').lower():
# #                 results.append(donor)
                
# #         # Display results
# #         self.search_results.delete(1.0, tk.END)
        
# #         if not results:
# #             self.search_results.insert(tk.END, "No donors found matching your criteria.")
# #             return
            
# #         self.search_results.insert(tk.END, f"Found {len(results)} donors:\n\n")
        
# #         for donor in results:
# #             self.search_results.insert(tk.END, f"Name: {donor.get('name', 'Unknown')}\n")
# #             self.search_results.insert(tk.END, f"Age: {donor.get('age', 'Unknown')}\n")
# #             self.search_results.insert(tk.END, f"Blood Group: {donor.get('blood_group', 'Unknown')}\n")
# #             self.search_results.insert(tk.END, f"Phone: {donor.get('phone', 'N/A')}\n")
# #             self.search_results.insert(tk.END, f"Email: {donor.get('email', 'N/A')}\n")
# #             self.search_results.insert(tk.END, f"Last Donation: {donor.get('last_donation_date', 'Never')}\n")
# #             self.search_results.insert(tk.END, f"Address: {donor.get('address', 'N/A')}\n")
# #             self.search_results.insert(tk.END, "-" * 40 + "\n")
            
# #         self.status_var.set(f"Found {len(results)} donors matching '{term}'")
        
# #     def save_data(self):
# #         with open('donors_data.json', 'w') as f:
# #             json.dump(self.donors, f)
            
# #     def load_data(self):
# #         if os.path.exists('donors_data.json'):
# #             try:
# #                 with open('donors_data.json', 'r') as f:
# #                     self.donors = json.load(f)
# #             except:
# #                 self.donors = []
# #         else:
# #             self.donors = []

# # def main():
# #     root = tk.Tk()
# #     app = BloodDonationApp(root)
# #     root.mainloop()

# # if __name__ == "__main__":
# #     main()

# import tkinter as tk
# from tkinter import ttk, messagebox, scrolledtext
# from datetime import datetime
# import json
# import os

# class BloodDonationApp:
#     def __init__(self, root):
#         self.root = root
#         self.root.title("LifeSaver - Blood Donation Management System")
#         self.root.geometry("1100x750")
#         self.root.configure(bg='#f8f9fa')
        
#         # Initialize donors list
#         self.donors = []
        
#         # Load existing data if available
#         self.load_data()
        
#         # Setup style
#         self.setup_styles()
        
#         # Create main frame
#         self.main_frame = ttk.Frame(root, padding="15")
#         self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
#         # Configure grid weights
#         root.columnconfigure(0, weight=1)
#         root.rowconfigure(0, weight=1)
#         self.main_frame.columnconfigure(1, weight=1)
#         self.main_frame.rowconfigure(1, weight=1)
        
#         # Create header
#         self.create_header()
        
#         # Create status bar (moved this up)
#         self.create_status_bar()
        
#         # Create notebook (tabs)
#         self.create_notebook()
        
#     def setup_styles(self):
#         style = ttk.Style()
#         style.theme_use('clam')
        
#         # Configure styles
#         style.configure('Header.TLabel', 
#                        background='#dc3545', 
#                        foreground='white', 
#                        font=('Arial', 20, 'bold'),
#                        padding=15)
        
#         style.configure('Title.TLabel',
#                        font=('Arial', 16, 'bold'),
#                        foreground='#2c3e50')
        
#         style.configure('Subtitle.TLabel',
#                        font=('Arial', 12),
#                        foreground='#7f8c8d')
        
#         style.configure('Button.TButton',
#                        font=('Arial', 12),
#                        padding=8)
        
#         style.configure('Success.TButton',
#                        font=('Arial', 12, 'bold'),
#                        foreground='white',
#                        background='#28a745',
#                        padding=8)
        
#         style.configure('TNotebook',
#                        tabposition='n')
        
#         style.configure('TNotebook.Tab',
#                        font=('Arial', 12, 'bold'),
#                        padding=(15, 8))
        
#         style.configure('Treeview',
#                        font=('Arial', 11),
#                        rowheight=25)
        
#         style.configure('Treeview.Heading',
#                        font=('Arial', 12, 'bold'))
        
#         style.configure('TEntry',
#                        font=('Arial', 11))
        
#         style.configure('TCombobox',
#                        font=('Arial', 11))
        
#         style.configure('TRadiobutton',
#                        font=('Arial', 11))
        
#         style.map('Success.TButton',
#                  background=[('active', '#218838')])
        
#     def create_header(self):
#         header_frame = ttk.Frame(self.main_frame)
#         header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
#         header_label = ttk.Label(header_frame, 
#                                 text="🧬 LifeSaver - Blood Donation Management System", 
#                                 style='Header.TLabel',
#                                 anchor=tk.CENTER)
#         header_label.pack(fill=tk.X)
        
#     def create_status_bar(self):
#         status_frame = ttk.Frame(self.main_frame)
#         status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
#         self.status_var = tk.StringVar(value="Ready")
#         status_label = ttk.Label(status_frame, textvariable=self.status_var, 
#                                 relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 10))
#         status_label.pack(fill=tk.X)
        
#     def create_notebook(self):
#         notebook = ttk.Notebook(self.main_frame)
#         notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
#         # Create tabs
#         self.register_tab = ttk.Frame(notebook, padding="15")
#         self.donors_tab = ttk.Frame(notebook, padding="15")
#         self.search_tab = ttk.Frame(notebook, padding="15")
#         self.stats_tab = ttk.Frame(notebook, padding="15")
        
#         notebook.add(self.register_tab, text="➕ Register Donor")
#         notebook.add(self.donors_tab, text="👥 View Donors")
#         notebook.add(self.search_tab, text="🔍 Search Donors")
#         notebook.add(self.stats_tab, text="📊 Statistics")
        
#         # Setup each tab
#         self.setup_register_tab()
#         self.setup_donors_tab()
#         self.setup_search_tab()
#         self.setup_stats_tab()
        
#     def setup_register_tab(self):
#         # Title
#         title_label = ttk.Label(self.register_tab, 
#                                text="Register New Blood Donor", 
#                                style='Title.TLabel')
#         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
#         subtitle_label = ttk.Label(self.register_tab,
#                                   text="Fill in the details below to register as a blood donor",
#                                   style='Subtitle.TLabel')
#         subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
#         # Form fields
#         labels = ["Full Name:", "Age:",  "Phone:","Blood Group:", "Email:", "Address:", "Last Donation Date:"]
#         self.entries = {}
        
#         for i, label in enumerate(labels):
#             ttk.Label(self.register_tab, text=label, font=('Arial', 11)).grid(
#                 row=i+2, column=0, sticky=tk.W, pady=8, padx=5)
#             entry = ttk.Entry(self.register_tab, width=40, font=('Arial', 11))
#             entry.grid(row=i+2, column=1, sticky=(tk.W, tk.E), pady=8, padx=5)
#             self.entries[label.split(":")[0].lower().replace(" ", "_")] = entry
        
#         # Blood group combobox
#         blood_group_combo = ttk.Combobox(self.register_tab, 
#                                         values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
#                                         state="readonly",
#                                         font=('Arial', 11),
#                                         width=37)
#         blood_group_combo.grid(row=5, column=1, sticky=(tk.W, tk.E), pady=8, padx=5)
#         self.entries["blood_group"] = blood_group_combo
        
#         # Last donation date format hint
#         date_hint = ttk.Label(self.register_tab, 
#                              text="Format: YYYY-MM-DD (leave blank if first donation)",
#                              font=('Arial', 10),
#                              foreground='#7f8c8d')
#         date_hint.grid(row=9, column=1, sticky=tk.W, padx=5)
        
#         # Buttons
#         button_frame = ttk.Frame(self.register_tab)
#         button_frame.grid(row=10, column=0, columnspan=2, pady=20)
        
#         clear_btn = ttk.Button(button_frame, text="🗑️ Clear", command=self.clear_form, style='Button.TButton')
#         clear_btn.pack(side=tk.LEFT, padx=10)
        
#         register_btn = ttk.Button(button_frame, text="✅ Register Donor", 
#                                  command=self.register_donor, style='Success.TButton')
#         register_btn.pack(side=tk.LEFT, padx=10)
        
#         # Configure grid weights
#         self.register_tab.columnconfigure(1, weight=1)
        
#     def setup_donors_tab(self):
#         # Title
#         title_label = ttk.Label(self.donors_tab, 
#                                text="Registered Blood Donors", 
#                                style='Title.TLabel')
#         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
#         subtitle_label = ttk.Label(self.donors_tab,
#                                   text="View and manage all registered blood donors",
#                                   style='Subtitle.TLabel')
#         subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
#         # Create treeview with scrollbar
#         tree_frame = ttk.Frame(self.donors_tab)
#         tree_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
#         columns = ("name", "age", "blood_group", "phone", "email", "last_donation")
#         self.donor_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
#         # Define headings
#         self.donor_tree.heading("name", text="Name")
#         self.donor_tree.heading("age", text="Age")
#         self.donor_tree.heading("blood_group", text="Blood Group")
#         self.donor_tree.heading("phone", text="Phone")
#         self.donor_tree.heading("email", text="Email")
#         self.donor_tree.heading("last_donation", text="Last Donation")
        
#         # Define column widths
#         self.donor_tree.column("name", width=180)
#         self.donor_tree.column("age", width=60)
#         self.donor_tree.column("blood_group", width=100)
#         self.donor_tree.column("phone", width=140)
#         self.donor_tree.column("email", width=180)
#         self.donor_tree.column("last_donation", width=120)
        
#         # Add scrollbar
#         scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.donor_tree.yview)
#         self.donor_tree.configure(yscrollcommand=scrollbar.set)
        
#         # Grid tree and scrollbar
#         self.donor_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
#         scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
#         # Button frame
#         button_frame = ttk.Frame(self.donors_tab)
#         button_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
#         refresh_btn = ttk.Button(button_frame, text="🔄 Refresh", command=self.load_donor_tree, style='Button.TButton')
#         refresh_btn.pack(side=tk.LEFT, padx=10)
        
#         delete_btn = ttk.Button(button_frame, text="🗑️ Delete Selected", command=self.delete_donor, style='Button.TButton')
#         delete_btn.pack(side=tk.LEFT, padx=10)
        
#         # Configure grid weights
#         self.donors_tab.columnconfigure(0, weight=1)
#         self.donors_tab.rowconfigure(2, weight=1)
#         tree_frame.columnconfigure(0, weight=1)
#         tree_frame.rowconfigure(0, weight=1)
        
#         # Load data into treeview
#         self.load_donor_tree()
        
#     def setup_search_tab(self):
#         # Title
#         title_label = ttk.Label(self.search_tab, 
#                                text="Search Blood Donors", 
#                                style='Title.TLabel')
#         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
#         subtitle_label = ttk.Label(self.search_tab,
#                                   text="Find donors by name, blood group, or location",
#                                   style='Subtitle.TLabel')
#         subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
#         # Search criteria
#         ttk.Label(self.search_tab, text="Search by:", font=('Arial', 11)).grid(
#             row=2, column=0, sticky=tk.W, pady=8, padx=5)
        
#         search_options = ["Name", "Blood Group", "Location"]
#         self.search_by = tk.StringVar(value="Name")
        
#         search_frame = ttk.Frame(self.search_tab)
#         search_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=8, padx=5)
        
#         for i, option in enumerate(search_options):
#             rb = ttk.Radiobutton(search_frame, text=option, value=option, 
#                                 variable=self.search_by, style='TRadiobutton')
#             rb.pack(side=tk.LEFT, padx=15)
        
#         # Search input
#         ttk.Label(self.search_tab, text="Search term:", font=('Arial', 11)).grid(
#             row=3, column=0, sticky=tk.W, pady=8, padx=5)
#         self.search_term = ttk.Entry(self.search_tab, width=40, font=('Arial', 11))
#         self.search_term.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=8, padx=5)
        
#         # Search button
#         search_btn = ttk.Button(self.search_tab, text="🔍 Search", command=self.search_donors, style='Button.TButton')
#         search_btn.grid(row=4, column=1, sticky=tk.W, pady=15, padx=5)
        
#         # Results area
#         results_frame = ttk.LabelFrame(self.search_tab, text="Search Results", padding="10")
#         results_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=15)
        
#         self.search_results = scrolledtext.ScrolledText(results_frame, width=80, height=15, font=('Arial', 11))
#         self.search_results.pack(fill=tk.BOTH, expand=True)
        
#         # Configure grid weights
#         self.search_tab.columnconfigure(1, weight=1)
#         self.search_tab.rowconfigure(5, weight=1)
        
#     def setup_stats_tab(self):
#         # Title
#         title_label = ttk.Label(self.stats_tab, 
#                                text="Blood Donation Statistics", 
#                                style='Title.TLabel')
#         title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
#         subtitle_label = ttk.Label(self.stats_tab,
#                                   text="Overview of donor statistics and recent donations",
#                                   style='Subtitle.TLabel')
#         subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
#         # Stats frame
#         stats_frame = ttk.Frame(self.stats_tab)
#         stats_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
#         # Calculate statistics
#         total_donors = len(self.donors)
        
#         blood_groups = {}
#         for donor in self.donors:
#             bg = donor.get('blood_group', 'Unknown')
#             blood_groups[bg] = blood_groups.get(bg, 0) + 1
        
#         # Display statistics
#         ttk.Label(stats_frame, text=f"Total Donors: {total_donors}", 
#                  font=('Arial', 14, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=10)
        
#         ttk.Label(stats_frame, text="Blood Group Distribution:", 
#                  font=('Arial', 13, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=8)
        
#         row = 2
#         for bg, count in sorted(blood_groups.items()):
#             percentage = (count / total_donors * 100) if total_donors > 0 else 0
#             ttk.Label(stats_frame, 
#                      text=f"{bg}: {count} donors ({percentage:.1f}%)",
#                      font=('Arial', 12)).grid(row=row, column=0, sticky=tk.W, pady=3)
#             row += 1
        
#         # Recent donations frame
#         recent_frame = ttk.LabelFrame(self.stats_tab, text="Recent Donations", padding="15")
#         recent_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=20)
        
#         # Get recent donations (last 5)
#         recent_donations = []
#         for donor in self.donors:
#             if donor.get('last_donation_date') and donor.get('last_donation_date') != 'Never':
#                 recent_donations.append(donor)
        
#         recent_donations = sorted(recent_donations, 
#                                  key=lambda x: x.get('last_donation_date', '2000-01-01'), 
#                                  reverse=True)[:5]
        
#         if recent_donations:
#             for i, donor in enumerate(recent_donations):
#                 donation_text = f"{donor.get('name', 'Unknown')} ({donor.get('blood_group', 'Unknown')}) - {donor.get('last_donation_date', 'Never')}"
#                 ttk.Label(recent_frame, text=donation_text, font=('Arial', 11)).grid(
#                     row=i, column=0, sticky=tk.W, pady=3)
#         else:
#             ttk.Label(recent_frame, text="No recent donations found", 
#                      font=('Arial', 11), foreground='#7f8c8d').grid(row=0, column=0, sticky=tk.W)
        
#         # Configure grid weights
#         self.stats_tab.columnconfigure(0, weight=1)
        
#     def register_donor(self):
#         # Get form data
#         donor_data = {}
#         for key, entry in self.entries.items():
#             donor_data[key] = entry.get().strip()
        
#         # Validate required fields
#         if not donor_data['name']:
#             messagebox.showerror("Error", "Please enter donor name")
#             return
            
#         if not donor_data['age'].isdigit() or not (18 <= int(donor_data['age']) <= 65):
#             messagebox.showerror("Error", "Please enter a valid age (18-65)")
#             return
            
#         if not donor_data['blood_group']:
#             messagebox.showerror("Error", "Please select blood group")
#             return
            
#         # Add registration date
#         donor_data['registration_date'] = datetime.now().strftime("%Y-%m-%d")
        
#         # If no last donation date, set to empty
#         if not donor_data['last_donation_date']:
#             donor_data['last_donation_date'] = "Never"
        
#         # Add to donors list
#         self.donors.append(donor_data)
        
#         # Save data
#         self.save_data()
        
#         # Update status
#         self.status_var.set(f"Donor {donor_data['name']} registered successfully!")
        
#         # Show success message
#         messagebox.showinfo("Success", f"Donor {donor_data['name']} has been registered successfully!")
        
#         # Clear form
#         self.clear_form()
        
#         # Refresh donor tree
#         self.load_donor_tree()
        
#     def clear_form(self):
#         for key, entry in self.entries.items():
#             if key != 'blood_group':  # Don't clear combobox selection
#                 entry.delete(0, tk.END)
#             else:
#                 entry.set('')
        
#     def load_donor_tree(self):
#         # Clear existing items
#         for item in self.donor_tree.get_children():
#             self.donor_tree.delete(item)
            
#         # Add donors to treeview
#         for donor in self.donors:
#             self.donor_tree.insert("", tk.END, values=(
#                 donor.get('name', ''),
#                 donor.get('age', ''),
#                 donor.get('blood_group', ''),
#                 donor.get('phone', ''),
#                 donor.get('email', ''),
#                 donor.get('last_donation_date', 'Never')
#             ))
            
#         self.status_var.set(f"Loaded {len(self.donors)} donors")
        
#     def delete_donor(self):
#         selected = self.donor_tree.selection()
#         if not selected:
#             messagebox.showwarning("Warning", "Please select a donor to delete")
#             return
            
#         # Confirm deletion
#         item = self.donor_tree.item(selected[0])
#         donor_name = item['values'][0]
        
#         if messagebox.askyesno("Confirm", f"Are you sure you want to delete {donor_name}?"):
#             # Remove from list
#             index = self.donor_tree.index(selected[0])
#             self.donors.pop(index)
            
#             # Save data
#             self.save_data()
            
#             # Refresh tree
#             self.load_donor_tree()
            
#             self.status_var.set(f"Donor {donor_name} deleted successfully")
            
#     def search_donors(self):
#         search_by = self.search_by.get()
#         term = self.search_term.get().strip().lower()
        
#         if not term:
#             messagebox.showwarning("Warning", "Please enter a search term")
#             return
            
#         results = []
#         for donor in self.donors:
#             if search_by == "Name" and term in donor.get('name', '').lower():
#                 results.append(donor)
#             elif search_by == "Blood Group" and term in donor.get('blood_group', '').lower():
#                 results.append(donor)
#             elif search_by == "Location" and term in donor.get('address', '').lower():
#                 results.append(donor)
                
#         # Display results
#         self.search_results.delete(1.0, tk.END)
        
#         if not results:
#             self.search_results.insert(tk.END, "No donors found matching your criteria.")
#             return
            
#         self.search_results.insert(tk.END, f"Found {len(results)} donors:\n\n")
        
#         for donor in results:
#             self.search_results.insert(tk.END, f"Name: {donor.get('name', 'Unknown')}\n")
#             self.search_results.insert(tk.END, f"Age: {donor.get('age', 'Unknown')}\n")
#             self.search_results.insert(tk.END, f"Blood Group: {donor.get('blood_group', 'Unknown')}\n")
#             self.search_results.insert(tk.END, f"Phone: {donor.get('phone', 'N/A')}\n")
#             self.search_results.insert(tk.END, f"Email: {donor.get('email', 'N/A')}\n")
#             self.search_results.insert(tk.END, f"Last Donation: {donor.get('last_donation_date', 'Never')}\n")
#             self.search_results.insert(tk.END, f"Address: {donor.get('address', 'N/A')}\n")
#             self.search_results.insert(tk.END, "-" * 40 + "\n")
            
#         self.status_var.set(f"Found {len(results)} donors matching '{term}'")
        
#     def save_data(self):
#         with open('donors_data.json', 'w') as f:
#             json.dump(self.donors, f)
            
#     def load_data(self):
#         if os.path.exists('donors_data.json'):
#             try:
#                 with open('donors_data.json', 'r') as f:
#                     self.donors = json.load(f)
#             except:
#                 self.donors = []
#         else:
#             self.donors = []

# def main():
#     root = tk.Tk()
#     app = BloodDonationApp(root)
#     root.mainloop()

# if __name__ == "__main__":
#     main()

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import os

class BloodDonationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("LifeSaver - Blood Donation Management System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f8f9fa')
        
        # Initialize donors list
        self.donors = []
        
        # Load existing data if available
        self.load_data()
        
        # Setup style
        self.setup_styles()
        
        # Create main frame
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(1, weight=1)
        
        # Create header
        self.create_header()
        
        # Create status bar (moved this up)
        self.create_status_bar()
        
        # Create notebook (tabs)
        self.create_notebook()
        
    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Header.TLabel', 
                       background='#dc3545', 
                       foreground='white', 
                       font=('Arial', 24, 'bold'),
                       padding=20)
        
        style.configure('Title.TLabel',
                       font=('Arial', 20, 'bold'),
                       foreground='#2c3e50')
        
        style.configure('Subtitle.TLabel',
                       font=('Arial', 14),
                       foreground='#7f8c8d')
        
        style.configure('Label.TLabel',
                       font=('Arial', 14),
                       foreground='#2c3e50')
        
        style.configure('Button.TButton',
                       font=('Arial', 14),
                       padding=10)
        
        style.configure('Success.TButton',
                       font=('Arial', 14, 'bold'),
                       foreground='white',
                       background='#28a745',
                       padding=10)
        
        style.configure('TNotebook',
                       tabposition='n')
        
        style.configure('TNotebook.Tab',
                       font=('Arial', 14, 'bold'),
                       padding=(15, 10))
        
        style.configure('Treeview',
                       font=('Arial', 12),
                       rowheight=30)
        
        style.configure('Treeview.Heading',
                       font=('Arial', 13, 'bold'))
        
        style.configure('TEntry',
                       font=('Arial', 12))
        
        style.configure('TCombobox',
                       font=('Arial', 12))
        
        style.configure('TRadiobutton',
                       font=('Arial', 12))
        
        style.map('Success.TButton',
                 background=[('active', '#218838')])
        
    def create_header(self):
        header_frame = ttk.Frame(self.main_frame)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        header_label = ttk.Label(header_frame, 
                                text="🧬 LifeSaver - Blood Donation Management System", 
                                style='Header.TLabel',
                                anchor=tk.CENTER)
        header_label.pack(fill=tk.X)
        
    def create_status_bar(self):
        status_frame = ttk.Frame(self.main_frame)
        status_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(status_frame, textvariable=self.status_var, 
                                relief=tk.SUNKEN, anchor=tk.W, font=('Arial', 12))
        status_label.pack(fill=tk.X)
        
    def create_notebook(self):
        notebook = ttk.Notebook(self.main_frame)
        notebook.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=15)
        
        # Create tabs
        self.register_tab = ttk.Frame(notebook, padding="20")
        self.donors_tab = ttk.Frame(notebook, padding="20")
        self.search_tab = ttk.Frame(notebook, padding="20")
        self.stats_tab = ttk.Frame(notebook, padding="20")
        
        notebook.add(self.register_tab, text="➕ Register Donor")
        notebook.add(self.donors_tab, text="👥 View Donors")
        notebook.add(self.search_tab, text="🔍 Search Donors")
        notebook.add(self.stats_tab, text="📊 Statistics")
        
        # Setup each tab
        self.setup_register_tab()
        self.setup_donors_tab()
        self.setup_search_tab()
        self.setup_stats_tab()
        
    def setup_register_tab(self):
        # Title
        title_label = ttk.Label(self.register_tab, 
                               text="Register New Blood Donor", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))
        
        subtitle_label = ttk.Label(self.register_tab,
                                  text="Fill in the details below to register as a blood donor",
                                  style='Subtitle.TLabel')
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 25))
        
        # Form fields - note the order has changed
        labels = ["Full Name:", "Age:", "Phone:", "Email:", "Blood Group:", "Address:", "Last Donation Date:"]
        self.entries = {}
        
        for i, label in enumerate(labels):
            ttk.Label(self.register_tab, text=label, style='Label.TLabel').grid(
                row=i+2, column=0, sticky=tk.W, pady=10, padx=10)
            entry = ttk.Entry(self.register_tab, width=40, font=('Arial', 12))
            entry.grid(row=i+2, column=1, sticky=(tk.W, tk.E), pady=10, padx=10)
            # Create consistent key names regardless of label text
            key_name = label.lower().replace(" ", "_").replace(":", "")
            self.entries[key_name] = entry
        
        # Blood group combobox
        blood_group_combo = ttk.Combobox(self.register_tab, 
                                        values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"],
                                        state="readonly",
                                        font=('Arial', 12),
                                        width=37)
        blood_group_combo.grid(row=6, column=1, sticky=(tk.W, tk.E), pady=10, padx=10)
        self.entries["blood_group"] = blood_group_combo
        
        # Last donation date format hint
        date_hint = ttk.Label(self.register_tab, 
                             text="Format: YYYY-MM-DD (leave blank if first donation)",
                             font=('Arial', 11),
                             foreground='#7f8c8d')
        date_hint.grid(row=9, column=1, sticky=tk.W, padx=10)
        
        # Buttons
        button_frame = ttk.Frame(self.register_tab)
        button_frame.grid(row=10, column=0, columnspan=2, pady=25)
        
        clear_btn = ttk.Button(button_frame, text="🗑️ Clear", command=self.clear_form, style='Button.TButton')
        clear_btn.pack(side=tk.LEFT, padx=15)
        
        register_btn = ttk.Button(button_frame, text="✅ Register Donor", 
                                 command=self.register_donor, style='Success.TButton')
        register_btn.pack(side=tk.LEFT, padx=15)
        
        # Configure grid weights
        self.register_tab.columnconfigure(1, weight=1)
        
    def setup_donors_tab(self):
        # Title
        title_label = ttk.Label(self.donors_tab, 
                               text="Registered Blood Donors", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        subtitle_label = ttk.Label(self.donors_tab,
                                  text="View and manage all registered blood donors",
                                  style='Subtitle.TLabel')
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Create treeview with scrollbar
        tree_frame = ttk.Frame(self.donors_tab)
        tree_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        columns = ("name", "age", "blood_group", "phone", "email", "last_donation")
        self.donor_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        # Define headings
        self.donor_tree.heading("name", text="Name")
        self.donor_tree.heading("age", text="Age")
        self.donor_tree.heading("blood_group", text="Blood Group")
        self.donor_tree.heading("phone", text="Phone")
        self.donor_tree.heading("email", text="Email")
        self.donor_tree.heading("last_donation", text="Last Donation")
        
        # Define column widths
        self.donor_tree.column("name", width=200)
        self.donor_tree.column("age", width=80)
        self.donor_tree.column("blood_group", width=120)
        self.donor_tree.column("phone", width=150)
        self.donor_tree.column("email", width=200)
        self.donor_tree.column("last_donation", width=140)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.donor_tree.yview)
        self.donor_tree.configure(yscrollcommand=scrollbar.set)
        
        # Grid tree and scrollbar
        self.donor_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Button frame
        button_frame = ttk.Frame(self.donors_tab)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        refresh_btn = ttk.Button(button_frame, text="🔄 Refresh", command=self.load_donor_tree, style='Button.TButton')
        refresh_btn.pack(side=tk.LEFT, padx=15)
        
        delete_btn = ttk.Button(button_frame, text="🗑️ Delete Selected", command=self.delete_donor, style='Button.TButton')
        delete_btn.pack(side=tk.LEFT, padx=15)
        
        # Configure grid weights
        self.donors_tab.columnconfigure(0, weight=1)
        self.donors_tab.rowconfigure(2, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Load data into treeview
        self.load_donor_tree()
        
    def setup_search_tab(self):
        # Title
        title_label = ttk.Label(self.search_tab, 
                               text="Search Blood Donors", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        subtitle_label = ttk.Label(self.search_tab,
                                  text="Find donors by name, blood group, or location",
                                  style='Subtitle.TLabel')
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Search criteria
        ttk.Label(self.search_tab, text="Search by:", style='Label.TLabel').grid(
            row=2, column=0, sticky=tk.W, pady=10, padx=10)
        
        search_options = ["Name", "Blood Group", "Location"]
        self.search_by = tk.StringVar(value="Name")
        
        search_frame = ttk.Frame(self.search_tab)
        search_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=10, padx=10)
        
        for i, option in enumerate(search_options):
            rb = ttk.Radiobutton(search_frame, text=option, value=option, 
                                variable=self.search_by, style='TRadiobutton')
            rb.pack(side=tk.LEFT, padx=20)
        
        # Search input
        ttk.Label(self.search_tab, text="Search term:", style='Label.TLabel').grid(
            row=3, column=0, sticky=tk.W, pady=10, padx=10)
        self.search_term = ttk.Entry(self.search_tab, width=40, font=('Arial', 12))
        self.search_term.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=10, padx=10)
        
        # Search button
        search_btn = ttk.Button(self.search_tab, text="🔍 Search", command=self.search_donors, style='Button.TButton')
        search_btn.grid(row=4, column=1, sticky=tk.W, pady=15, padx=10)
        
        # Results area
        results_frame = ttk.LabelFrame(self.search_tab, text="Search Results", padding="15")
        results_frame.grid(row=5, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=20)
        
        self.search_results = scrolledtext.ScrolledText(results_frame, width=80, height=15, font=('Arial', 12))
        self.search_results.pack(fill=tk.BOTH, expand=True)
        
        # Configure grid weights
        self.search_tab.columnconfigure(1, weight=1)
        self.search_tab.rowconfigure(5, weight=1)
        
    def setup_stats_tab(self):
        # Title
        title_label = ttk.Label(self.stats_tab, 
                               text="Blood Donation Statistics", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        subtitle_label = ttk.Label(self.stats_tab,
                                  text="Overview of donor statistics and recent donations",
                                  style='Subtitle.TLabel')
        subtitle_label.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        
        # Stats frame
        stats_frame = ttk.Frame(self.stats_tab)
        stats_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # Calculate statistics
        total_donors = len(self.donors)
        
        blood_groups = {}
        for donor in self.donors:
            bg = donor.get('blood_group', 'Unknown')
            blood_groups[bg] = blood_groups.get(bg, 0) + 1
        
        # Display statistics
        ttk.Label(stats_frame, text=f"Total Donors: {total_donors}", 
                 font=('Arial', 16, 'bold')).grid(row=0, column=0, sticky=tk.W, pady=10)
        
        ttk.Label(stats_frame, text="Blood Group Distribution:", 
                 font=('Arial', 15, 'bold')).grid(row=1, column=0, sticky=tk.W, pady=10)
        
        row = 2
        for bg, count in sorted(blood_groups.items()):
            percentage = (count / total_donors * 100) if total_donors > 0 else 0
            ttk.Label(stats_frame, 
                     text=f"{bg}: {count} donors ({percentage:.1f}%)",
                     font=('Arial', 14)).grid(row=row, column=0, sticky=tk.W, pady=5)
            row += 1
        
        # Recent donations frame
        recent_frame = ttk.LabelFrame(self.stats_tab, text="Recent Donations", padding="15")
        recent_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=20)
        
        # Get recent donations (last 5)
        recent_donations = []
        for donor in self.donors:
            if donor.get('last_donation_date') and donor.get('last_donation_date') != 'Never':
                recent_donations.append(donor)
        
        recent_donations = sorted(recent_donations, 
                                 key=lambda x: x.get('last_donation_date', '2000-01-01'), 
                                 reverse=True)[:5]
        
        if recent_donations:
            for i, donor in enumerate(recent_donations):
                donation_text = f"{donor.get('name', 'Unknown')} ({donor.get('blood_group', 'Unknown')}) - {donor.get('last_donation_date', 'Never')}"
                ttk.Label(recent_frame, text=donation_text, font=('Arial', 12)).grid(
                    row=i, column=0, sticky=tk.W, pady=5)
        else:
            ttk.Label(recent_frame, text="No recent donations found", 
                     font=('Arial', 12), foreground='#7f8c8d').grid(row=0, column=0, sticky=tk.W)
        
        # Configure grid weights
        self.stats_tab.columnconfigure(0, weight=1)
        
    def register_donor(self):
        # Get form data
        donor_data = {}
        for key, entry in self.entries.items():
            donor_data[key] = entry.get().strip()
        
        # Validate required fields - use consistent key names
        if not donor_data.get('full_name'):
            messagebox.showerror("Error", "Please enter donor name")
            return
            
        if not donor_data.get('age') or not donor_data['age'].isdigit() or not (18 <= int(donor_data['age']) <= 65):
            messagebox.showerror("Error", "Please enter a valid age (18-65)")
            return
            
        if not donor_data.get('blood_group'):
            messagebox.showerror("Error", "Please select blood group")
            return
            
        # Add registration date
        donor_data['registration_date'] = datetime.now().strftime("%Y-%m-%d")
        
        # If no last donation date, set to empty
        if not donor_data.get('last_donation_date'):
            donor_data['last_donation_date'] = "Never"
        
        # Add to donors list
        self.donors.append(donor_data)
        
        # Save data
        self.save_data()
        
        # Update status
        self.status_var.set(f"Donor {donor_data['full_name']} registered successfully!")
        
        # Show success message
        messagebox.showinfo("Success", f"Donor {donor_data['full_name']} has been registered successfully!")
        
        # Clear form
        self.clear_form()
        
        # Refresh donor tree
        self.load_donor_tree()
        
    def clear_form(self):
        for key, entry in self.entries.items():
            if key != 'blood_group':  # Don't clear combobox selection
                entry.delete(0, tk.END)
            else:
                entry.set('')
        
    def load_donor_tree(self):
        # Clear existing items
        for item in self.donor_tree.get_children():
            self.donor_tree.delete(item)
            
        # Add donors to treeview
        for donor in self.donors:
            self.donor_tree.insert("", tk.END, values=(
                donor.get('full_name', ''),
                donor.get('age', ''),
                donor.get('blood_group', ''),
                donor.get('phone', ''),
                donor.get('email', ''),
                donor.get('last_donation_date', 'Never')
            ))
            
        self.status_var.set(f"Loaded {len(self.donors)} donors")
        
    def delete_donor(self):
        selected = self.donor_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a donor to delete")
            return
            
        # Confirm deletion
        item = self.donor_tree.item(selected[0])
        donor_name = item['values'][0]
        
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete {donor_name}?"):
            # Remove from list
            index = self.donor_tree.index(selected[0])
            self.donors.pop(index)
            
            # Save data
            self.save_data()
            
            # Refresh tree
            self.load_donor_tree()
            
            self.status_var.set(f"Donor {donor_name} deleted successfully")
            
    def search_donors(self):
        search_by = self.search_by.get()
        term = self.search_term.get().strip().lower()
        
        if not term:
            messagebox.showwarning("Warning", "Please enter a search term")
            return
            
        results = []
        for donor in self.donors:
            if search_by == "Name" and term in donor.get('full_name', '').lower():
                results.append(donor)
            elif search_by == "Blood Group" and term in donor.get('blood_group', '').lower():
                results.append(donor)
            elif search_by == "Location" and term in donor.get('address', '').lower():
                results.append(donor)
                
        # Display results
        self.search_results.delete(1.0, tk.END)
        
        if not results:
            self.search_results.insert(tk.END, "No donors found matching your criteria.")
            return
            
        self.search_results.insert(tk.END, f"Found {len(results)} donors:\n\n")
        
        for donor in results:
            self.search_results.insert(tk.END, f"Name: {donor.get('full_name', 'Unknown')}\n")
            self.search_results.insert(tk.END, f"Age: {donor.get('age', 'Unknown')}\n")
            self.search_results.insert(tk.END, f"Blood Group: {donor.get('blood_group', 'Unknown')}\n")
            self.search_results.insert(tk.END, f"Phone: {donor.get('phone', 'N/A')}\n")
            self.search_results.insert(tk.END, f"Email: {donor.get('email', 'N/A')}\n")
            self.search_results.insert(tk.END, f"Last Donation: {donor.get('last_donation_date', 'Never')}\n")
            self.search_results.insert(tk.END, f"Address: {donor.get('address', 'N/A')}\n")
            self.search_results.insert(tk.END, "-" * 40 + "\n")
            
        self.status_var.set(f"Found {len(results)} donors matching '{term}'")
        
    def save_data(self):
        with open('donors_data.json', 'w') as f:
            json.dump(self.donors, f)
            
    def load_data(self):
        if os.path.exists('donors_data.json'):
            try:
                with open('donors_data.json', 'r') as f:
                    self.donors = json.load(f)
            except:
                self.donors = []
        else:
            self.donors = []

def main():
    root = tk.Tk()
    app = BloodDonationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()