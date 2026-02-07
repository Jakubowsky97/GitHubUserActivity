# 🐙 GitHub User Activity CLI

A simple Command Line Interface (CLI) tool that fetches and displays the recent activity of any GitHub user directly in your terminal.

[Roadmap.sh challange](https://roadmap.sh/projects/github-user-activity)

---

## 🚀 Installation

### 1. Prerequisites
* **Python 3.8+**
* **Git**

### 2. Setup
Clone the repository and navigate to the project folder:

```powershell
git clone [https://github.com/Jakubowsky97/GitHubUserActivity](https://github.com/Jakubowsky97/GitHubUserActivity)
cd GitHubUserActivity
```

### 3. Environment & Dependencies
Create a virtual environment and install the required `requests` library:

```powershell
# Create virtual environment
python -m venv .venv

# Activate (Windows)
.\.venv\Scripts\Activate.ps1
# Activate (Mac/Linux)
# source .venv/bin/activate

# Install dependencies
pip install requests
pip install -e .
```

## 📖 Usage

Once installed, you can use the `github-activity` command followed by any GitHub username to see their recent public events.

### Standard Command
```powershell
github-activity <username>
```

### Examples

| Command | Description |
| :--- | :--- |
| `github-activity octocat` | Shows recent events for the 'octocat' user |
| `github-activity torvalds` | Shows recent events for Linus Torvalds |

### Sample Output
```text
Latest events for Jakubowsky97:
- Pushed to Jakubowsky97/GitHubUserActivity
- Starred pypa/setuptools
- Created issue 5
- Commented on issue 12
```
