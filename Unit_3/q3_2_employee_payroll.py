# Name: Abhishek Singh
# Roll Number: RU-25-10061
# Unit: Unit 3 - Object-Oriented Programming in Python
# Question: 3.2 - University Employee & Payroll System


class Employee:
    """Base class representing a university employee."""

    def __init__(self, emp_id: str, name: str, department: str, base_salary: float) -> None:
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self) -> float:
        """Return monthly salary (overridden by specialized employee subclasses)."""
        return self.base_salary

    def display_info(self) -> str:
        """Return formatted employee summary string."""
        return (
            f"[{self.emp_id}] {self.name:<20} | Dept: {self.department:<18} | "
            f"Role: {'Employee':<14} | Monthly Pay: INR {self.calculate_salary():>10,.2f}"
        )


class FullTimeEmployee(Employee):
    """Full-time faculty/staff receiving base salary plus HRA, DA, and performance bonus."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        base_salary: float,
        hra_pct: float = 0.20,
        da_pct: float = 0.12,
        bonus: float = 5000.0,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = float(bonus)

    def calculate_salary(self) -> float:
        hra = self.base_salary * self.hra_pct
        da = self.base_salary * self.da_pct
        return self.base_salary + hra + da + self.bonus

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<20} | Dept: {self.department:<18} | "
            f"Role: {'Full-Time':<14} | Monthly Pay: INR {self.calculate_salary():>10,.2f} "
            f"(Base={self.base_salary:,.0f}, HRA={self.hra_pct*100:.0f}%, DA={self.da_pct*100:.0f}%, Bonus={self.bonus:,.0f})"
        )


class PartTimeEmployee(Employee):
    """Adjunct/visiting staff compensated by hourly rate multiplied by hours worked."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        hourly_rate: float,
        hours_worked: float,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=0.0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self) -> float:
        return self.hourly_rate * self.hours_worked

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<20} | Dept: {self.department:<18} | "
            f"Role: {'Part-Time':<14} | Monthly Pay: INR {self.calculate_salary():>10,.2f} "
            f"({self.hours_worked:.1f} hrs @ INR {self.hourly_rate:,.0f}/hr)"
        )


class Intern(Employee):
    """Research/teaching intern paid a fixed stipend scaled by an attendance factor."""

    def __init__(
        self,
        emp_id: str,
        name: str,
        department: str,
        fixed_stipend: float,
        days_present: int,
        working_days: int = 25,
    ) -> None:
        super().__init__(emp_id, name, department, base_salary=fixed_stipend)
        self.days_present = days_present
        self.working_days = working_days
        self.attendance_factor = min(1.0, max(0.0, days_present / working_days))

    def calculate_salary(self) -> float:
        return self.base_salary * self.attendance_factor

    def display_info(self) -> str:
        return (
            f"[{self.emp_id}] {self.name:<20} | Dept: {self.department:<18} | "
            f"Role: {'Intern':<14} | Monthly Pay: INR {self.calculate_salary():>10,.2f} "
            f"(Stipend={self.base_salary:,.0f}, Attendance={self.days_present}/{self.working_days} [{self.attendance_factor:.2f}])"
        )


def generate_payroll_report(staff_list: list[Employee]) -> None:
    """Demonstrate polymorphism over mixed Employee subclass instances."""
    print("=" * 112)
    print("                          UNIVERSITY MONTHLY PAYROLL REPORT (POLYMORPHIC)")
    print("=" * 112)

    total_expenditure = 0.0
    for member in staff_list:
        print("  " + member.display_info())
        total_expenditure += member.calculate_salary()

    print("-" * 112)
    print(f"  Total Employees Processed : {len(staff_list)}")
    print(f"  Total Monthly Expenditure : INR {total_expenditure:,.2f}")
    print("=" * 112)


def main() -> None:
    # Mixed list of Employee subclass instances
    university_staff: list[Employee] = [
        FullTimeEmployee("FT-101", "Dr. Ananya Mehta", "Computer Science", base_salary=85000, bonus=8000),
        FullTimeEmployee("FT-102", "Prof. Rajesh Nair", "Mathematics", base_salary=78000, bonus=6000),
        PartTimeEmployee("PT-201", "Vikram Kulkarni", "Data Science", hourly_rate=1200, hours_worked=36),
        PartTimeEmployee("PT-202", "Neha Joshi", "Humanities", hourly_rate=950, hours_worked=28),
        Intern("IN-301", "Abhishek Singh", "AI Lab", fixed_stipend=18000, days_present=24, working_days=25),
        Intern("IN-302", "Simran Kaur", "Robotics Lab", fixed_stipend=15000, days_present=22, working_days=25),
    ]

    generate_payroll_report(university_staff)


if __name__ == "__main__":
    main()
