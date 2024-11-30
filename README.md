# Automating the Execution of `run_automation.py` Using Task Scheduler

This guide explains how to automate the execution of the `run_automation.py` file once a month using Windows Task Scheduler. Follow these steps carefully to set up the automation.

---

## Prerequisites
1. **Python Installed**: Make sure Python is installed on your system. You can download it from [python.org](https://www.python.org/).
2. **Path to Python and Script**: Locate:
   - The `python.exe` file.
   - The full path to the `run_automation.py` script.

---

## Step-by-Step Instructions

### 1. Locate Python Executable
   - Open Command Prompt and type:
     ```bash
     where python
     ```
   - Note the path to `python.exe` (e.g., `C:\Users\YourUsername\AppData\Local\Programs\Python\PythonXX\python.exe`).

---

### 2. Open Task Scheduler
   - Press `Windows + S` and search for **Task Scheduler**.
   - Open Task Scheduler.

---

### 3. Create a New Task
   - In the **Actions** pane (right-hand side), click **Create Task**.

---

### 4. General Tab
   - **Name**: Enter a name for your task, e.g., `Run Automation Script`.
   - **Description**: Add an optional description, e.g., "Automates the execution of the run_automation.py script every month."
   - **Run whether user is logged on or not**: Select this option to run the script in the background.
   - Check **Run with highest privileges**.

---

### 5. Trigger Tab
   - Click **New** to create a trigger.
   - In the **Begin the task** dropdown, select **On a schedule**.
   - Set the schedule to run **Monthly**:
     - **Start date**: Set the desired starting date.
     - **Months**: Select "Every Month" or specific months.
   - Click **OK**.

---

### 6. Action Tab
   - Click **New** to create an action.
   - **Action**: Select **Start a program**.
   - **Program/script**: Enter the path to `python.exe` (from Step 1).
     - Example: `C:\Users\YourUsername\AppData\Local\Programs\Python\PythonXX\python.exe`
   - **Add arguments (optional)**: Add the path to `run_automation.py`:
     ```bash
     "C:\path\to\run_automation.py"
     ```
   - **Start in (optional)**: Enter the directory where `run_automation.py` is located:
     ```bash
     C:\path\to
     ```
   - Click **OK**.

---

### 7. Conditions Tab
   - Uncheck **Start the task only if the computer is on AC power** to ensure it runs on battery power as well.
   - Adjust other conditions as needed.

---

### 8. Settings Tab
   - Check **Allow task to be run on demand**.
   - Check **Stop the task if it runs longer than** and set a reasonable time (e.g., 1 hour).
   - Ensure **If the task is already running, then the following rule applies** is set to **Do not start a new instance**.

---

### 9. Save and Test
   - Click **OK** to save the task.
   - If prompted, enter your system username and password to allow the task to run with elevated privileges.
   - Test the task by right-clicking it in Task Scheduler and selecting **Run**.

---

## Verifying Automation
1. Check if the script ran successfully by verifying its output/logs.
2. Look at the Task Scheduler history (if enabled) to see the task's last run status.

---

### Troubleshooting
- **Python Not Found**: Ensure Python is added to the PATH environment variable.
- **Script Errors**: Check the script's logs for any issues during execution.
- **Task Fails to Run**: Verify the task's settings, especially the paths to Python and the script.

---

With this setup, your script will run automatically every month as scheduled. 🎉
