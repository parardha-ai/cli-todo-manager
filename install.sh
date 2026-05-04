#!/bin/bash

set -e

echo "Installing to-do manager..."

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Create the todo directory in home
TODO_DIR="$HOME/.todo"
mkdir -p "$TODO_DIR"

# Copy the app to the todo directory
echo "Copying files to $TODO_DIR/app..."
rm -rf "$TODO_DIR/app"
cp -r "$SCRIPT_DIR" "$TODO_DIR/app"

# Create the wrapper script
echo "Creating command wrapper..."
cat > /tmp/todo-wrapper << 'EOF'
#!/bin/bash
cd "$HOME/.todo/app"
python3 -m main "$@"
EOF

chmod +x /tmp/todo-wrapper

# Install the wrapper (requires sudo)
if command -v sudo &> /dev/null; then
    echo "Installing to /usr/local/bin/todo (requires sudo)..."
    sudo mv /tmp/todo-wrapper /usr/local/bin/todo
    echo "✓ Installation complete! You can now use 'todo' from anywhere."
else
    echo "sudo not found. Copying to ~/.local/bin/todo instead..."
    mkdir -p "$HOME/.local/bin"
    mv /tmp/todo-wrapper "$HOME/.local/bin/todo"
    echo "✓ Installation complete!"
    echo "Make sure $HOME/.local/bin is in your PATH:"
    echo "  export PATH=\"\$HOME/.local/bin:\$PATH\""
fi

# Initialize the tasks file
echo "Initializing tasks file..."
echo "[]" > "$TODO_DIR/tasks.json"

echo ""
echo "✓ To-do manager installed successfully!"
echo "Usage: todo add \"Task title\""
echo "       todo list"
echo "       todo delete <id>"
