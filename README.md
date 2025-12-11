# Git Simulator - Git Simulator with Data Structures

**Author:** Nick

## 📋 Description

Git simulator that implements a version control system using fundamental computer science data structures. This project demonstrates the practical application of:

- **Linked Lists**: For repository and commit management
- **Stacks (LIFO)**: For the staging area
- **Queues (FIFO)**: For Pull Requests
- **Binary Search Trees (BST)**: For collaborators
- **AVL Trees**: For roles and permissions (self-balancing)
- **B-Trees**: For efficient file management
- **N-ary Trees**: For hierarchical branch structure

## 🚀 Installation

### Requirements

- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. **Clone or download the project**

   ```bash
   cd Proyecto_algoritmos
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the simulator**
   ```bash
   python main.py
   ```

## 💻 Usage

### Basic Commands

#### Repository Management

```bash
> git init <name>                     # Create new repository
> git remote set-url origin <name>    # Change current repository
```

#### File Management

```bash
> git add <file> <status>  # Add file to staging
                           # Status: añadido/modificado/eliminado
> git rm                   # Remove last file from staging
> git status               # View current status
```

#### Commits

```bash
> git commit -m "message"  # Create commit with message
> git log                  # View commit history
```

#### Branches

```bash
> git branch <name>        # Create new branch
> git checkout <name>      # Switch to another branch
> git branch --list        # List branches hierarchically
> git branch -d <name>     # Delete branch
> git merge <branch>       # Merge branch with current
```

#### Pull Requests

```bash
> git pr create <source> <target>  # Create Pull Request
> git pr list                      # List all PRs
> git pr status                    # View detailed PR status
> git pr review <id> "comment"     # Review PR
> git pr approve <id>              # Approve PR
> git pr reject <id>               # Reject PR
> git pr merge <id>                # Merge PR
> git pr tag <id> <tag>            # Add tag to PR
> git pr cancel <id>               # Cancel PR
> git pr next                      # Next pending PR
> git pr clear                     # Clear PR queue
```

#### Collaborators

```bash
> git contributors                    # List collaborators
> git add-contributor <name> <role>   # Add collaborator
> git remove-contributor <name>       # Remove collaborator
> git find-contributor <name>         # Find collaborator
```

#### Roles and Permissions

```bash
> git role add <email> <role> <perms...>  # Add role with permissions
> git role update <email> <role>          # Update role
> git role remove <email>                 # Remove role
> git role show <email>                   # Show role
> git role check <email> <permission>     # Check permission
> git role list                           # List all roles
```

#### System

```bash
> git help                 # Show help
> git exit                 # Exit (auto-saves state)
```

## 📁 Project Structure

```
Proyecto_algoritmos/
├── src/
│   ├── models/              # Domain models
│   │   ├── archivo.py       # File model
│   │   ├── commit.py        # Commit model
│   │   ├── pull_request.py  # PR model
│   │   ├── collaborator.py  # Collaborator model
│   │   └── role.py          # Role and permission models
│   ├── data_structures/     # Data structures
│   │   ├── stack.py         # Stack (staging area)
│   │   ├── queue.py         # Queue (pull requests)
│   │   ├── linked_list.py   # Linked list
│   │   ├── bst.py           # Binary search tree
│   │   ├── avl.py           # AVL tree
│   │   ├── btree.py         # B-Tree
│   │   └── nary_tree.py     # N-ary tree
│   ├── core/                # Business logic
│   │   ├── repository.py    # Repository management
│   │   ├── commit_management.py  # Commit management
│   │   └── commands.py      # Command processor
│   └── utils/               # Utilities
├── data/                    # Persistent data
│   └── guardado.json        # Saved state
├── config/                  # Configuration
│   └── config.json          # Command configuration
├── tests/                   # Unit tests
├── docs/                    # Documentation
├── main.py                  # Entry point
├── requirements.txt         # Dependencies
├── .gitignore              # Git ignored files
└── README.md               # This file
```

## 🔧 Technical Features

### Implemented Data Structures

1. **Simple Linked List**

   - Insertion complexity: O(1)
   - Search complexity: O(n)
   - Usage: Repository management

2. **Stack (LIFO)**

   - Push/pop complexity: O(1)
   - Usage: Staging area

3. **Queue (FIFO)**

   - Enqueue complexity: O(1)
   - Dequeue complexity: O(n)
   - Usage: Pull Requests

4. **Binary Search Tree (BST)**

   - Average complexity: O(log n)
   - Worst case: O(n)
   - Usage: Alphabetically ordered collaborators

5. **AVL Tree (Self-balancing)**

   - Guaranteed complexity: O(log n)
   - Usage: Roles and permissions

6. **B-Tree**

   - Complexity: O(log n)
   - Usage: Efficient file management

7. **N-ary Tree**
   - Complexity: O(n)
   - Usage: Hierarchical branch structure

### Persistence

The simulator state is automatically saved to `data/guardado.json` when exiting with the `exit` command. On restart, the state is automatically restored.

## 📚 Usage Examples

### Basic Workflow

```bash
# Start simulator
> python main.py

# Create repository
> git init my-project

# Add files
> git add index.html añadido
> git add styles.css añadido

# View status
> git status

# Create commit
> git commit -m "First commit"

# View history
> git log

# Create branch
> git branch feature-login

# Switch to branch
> git checkout feature-login

# Make changes
> git add login.js añadido
> git commit -m "Add login functionality"

# Return to main
> git checkout main

# Merge
> git merge feature-login

# Exit
> git exit
```

### Pull Request Workflow

```bash
# Create PR
> git pr create feature-login main

# List PRs
> git pr list

# Review PR
> git pr review 1 "Code looks good, just some minor comments"

# Approve PR
> git pr approve 1

# Merge PR
> git pr merge 1
```

## 🤝 Author

- **Nick**

## 📝 License

This project is academic work developed to demonstrate data structure implementation.

## 🐛 Troubleshooting

### Error: "No previous state found"

- **Cause**: First run or corrupted guardado.json file
- **Solution**: Normal on first run, will be created automatically

### Error: "Repository already exists"

- **Cause**: Attempting to create repository with duplicate name
- **Solution**: Use different name or switch to existing repository

### Error: "Empty stack"

- **Cause**: Attempting `git rm` without files in staging
- **Solution**: Add files with `git add` first

### Error: "No commits"

- **Cause**: Attempting to view log without commits
- **Solution**: Create at least one commit with `git commit`

## 📖 Additional Documentation

For more information about architecture and implemented data structures, see:

- `docs/ARCHITECTURE.md` - System architecture
- `docs/DATA_STRUCTURES.md` - Data structure details

---

**Version**: 2.0.0  
**Last updated**: December 2025
