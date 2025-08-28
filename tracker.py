import sqlite3
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt

console = Console()

# Initialize database
def init_db():
    conn = sqlite3.connect("expenses.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS expenses (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 description TEXT,
                 amount REAL
                 )""")
    conn.commit()
    conn.close()

# Add expense
def add_expense(desc, amt):
    conn = sqlite3.connect("expenses.db")
    c = conn.cursor()
    c.execute("INSERT INTO expenses (description, amount) VALUES (?, ?)", (desc, amt))
    conn.commit()
    conn.close()
    console.print(f"[green]✔ Expense added successfully![/green]")

# View expenses
def view_expenses():
    conn = sqlite3.connect("expenses.db")
    c = conn.cursor()
    c.execute("SELECT * FROM expenses")
    rows = c.fetchall()
    conn.close()

    if rows:
        table = Table(title="💰 Your Expenses", style="cyan")
        table.add_column("ID", justify="center", style="bold yellow")
        table.add_column("Description", style="white")
        table.add_column("Amount (₹)", justify="right", style="bold green")

        total = 0
        for row in rows:
            table.add_row(str(row[0]), row[1], f"{row[2]:.2f}")
            total += row[2]

        console.print(table)
        console.print(f"[bold yellow]Total Spent: ₹{total:.2f}[/bold yellow]")
    else:
        console.print("[red]⚠ No expenses found.[/red]")

# Delete expense
def delete_expense(expense_id):
    conn = sqlite3.connect("expenses.db")
    c = conn.cursor()
    c.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()
    console.print(f"[red]🗑 Expense with ID {expense_id} deleted.[/red]")

# Main menu
def menu():
    init_db()
    while True:
        console.print("\n[bold cyan]=== Expense Tracker ===[/bold cyan]")
        console.print("1. ➕ Add Expense\n2. 📋 View Expenses\n3. ❌ Delete Expense\n4. 🚪 Exit", style="bold white")

        choice = Prompt.ask("Choose an option", choices=["1", "2", "3", "4"], default="4")

        if choice == "1":
            desc = Prompt.ask("Enter description")
            amt = float(Prompt.ask("Enter amount"))
            add_expense(desc, amt)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            expense_id = Prompt.ask("Enter Expense ID to delete")
            delete_expense(expense_id)

        elif choice == "4":
            console.print("[bold magenta]Goodbye! 👋[/bold magenta]")
            break

if __name__ == "__main__":
    menu()
