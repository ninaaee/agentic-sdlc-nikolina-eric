
#!/usr/bin/env bash
set -euo pipefail

# Skip if no Dockerfile exists
if [ ! -f "Dockerfile" ]; then
    exit 0
fi

# Run only when relevant files are staged
STAGED=$(git diff --cached --name-only --diff-filter=AM | \
    grep -E '(^src/|^tests/|^Dockerfile$|^pyproject\.toml$|^\.dockerignore$|^\.github/workflows/ci\.yml$)' || true)

if [ -z "$STAGED" ]; then
    exit 0
fi

echo "Building Docker image..."

if ! docker build -t bank-ocr-precommit . > /dev/null; then
    echo "Docker build failed."
    exit 1
fi

echo "Docker build passed."

# Module 5 will introduce the test suite
if [ ! -d "tests" ]; then
    echo "Tests not available yet (deferred to Module 5)."
    exit 0
fi

echo "Running tests inside Docker..."

if ! docker run --rm bank-ocr-precommit; then
    echo "Docker tests failed."
    exit 1
fi

echo "All Docker tests passed."
