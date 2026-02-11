#!/usr/bin/env bash
set -euo pipefail

TIMREV_HOME="$(cd "$(dirname "$0")" && pwd)"

echo "⏱️  timrev Installer"
echo "==================="
echo ""
echo "timrev home: $TIMREV_HOME"
echo ""

# Check gh CLI
if ! command -v gh &>/dev/null; then
  echo "⚠️  gh CLI not found. Install it: https://cli.github.com/"
  echo "   timrev needs gh for GitHub authentication."
  echo ""
fi

# Detect available AI coding tools and install skills
installed_to=""

# Claude Code / Copilot CLI — always install to ~/.claude/skills/
CLAUDE_SKILLS="$HOME/.claude/skills"
mkdir -p "$CLAUDE_SKILLS/team-review" "$CLAUDE_SKILLS/build-team-personas"
sed "s|{{TIMREV_HOME}}|$TIMREV_HOME|g" "$TIMREV_HOME/templates/team-review/SKILL.md" > "$CLAUDE_SKILLS/team-review/SKILL.md"
sed "s|{{TIMREV_HOME}}|$TIMREV_HOME|g" "$TIMREV_HOME/templates/build-team-personas/SKILL.md" > "$CLAUDE_SKILLS/build-team-personas/SKILL.md"
installed_to="Claude Code (~/.claude/skills/)"
echo "✅ Installed skills to: ~/.claude/skills/ (Claude Code + Copilot CLI)"

# Codex — install to ~/.agents/skills/ if detected
if [ -d "$HOME/.agents" ] || command -v codex &>/dev/null; then
  CODEX_SKILLS="$HOME/.agents/skills"
  mkdir -p "$CODEX_SKILLS/team-review" "$CODEX_SKILLS/build-team-personas"
  sed "s|{{TIMREV_HOME}}|$TIMREV_HOME|g" "$TIMREV_HOME/templates/team-review/SKILL.md" > "$CODEX_SKILLS/team-review/SKILL.md"
  sed "s|{{TIMREV_HOME}}|$TIMREV_HOME|g" "$TIMREV_HOME/templates/build-team-personas/SKILL.md" > "$CODEX_SKILLS/build-team-personas/SKILL.md"
  installed_to="$installed_to + Codex (~/.agents/skills/)"
  echo "✅ Installed skills to: ~/.agents/skills/ (Codex)"
fi

# Create config files if they don't exist
if [ ! -f "$TIMREV_HOME/config/team.txt" ] || ! grep -q '^[^#]' "$TIMREV_HOME/config/team.txt" 2>/dev/null; then
  cat > "$TIMREV_HOME/config/team.txt" << 'EOF'
# Team members (one per line)
# Use GitHub username or display name — both are matched
# Example:
# octocat
# Mona Lisa
EOF
  echo "📝 Created config/team.txt — add your team members"
else
  echo "✅ config/team.txt already configured"
fi

if [ ! -f "$TIMREV_HOME/config/repos.txt" ] || ! grep -q '^[^#]' "$TIMREV_HOME/config/repos.txt" 2>/dev/null; then
  cat > "$TIMREV_HOME/config/repos.txt" << 'EOF'
# GitHub repositories to scan (one per line)
# Format: owner/repo
# Example:
# facebook/react
# microsoft/vscode
EOF
  echo "📝 Created config/repos.txt — add your GitHub repos"
else
  echo "✅ config/repos.txt already configured"
fi

# Create directories
mkdir -p "$TIMREV_HOME/data" "$TIMREV_HOME/personas" "$TIMREV_HOME/reviews" "$TIMREV_HOME/repos"

# Install Python dependencies
if command -v pip3 &>/dev/null; then
  pip3 install -q -r "$TIMREV_HOME/requirements.txt" 2>/dev/null || true
  echo "✅ Python dependencies installed"
elif command -v pip &>/dev/null; then
  pip install -q -r "$TIMREV_HOME/requirements.txt" 2>/dev/null || true
  echo "✅ Python dependencies installed"
else
  echo "⚠️  pip not found — install Python dependencies manually: pip install -r requirements.txt"
fi

echo ""
echo "🎉 Installation complete!"
echo "   Skills installed to: $installed_to"
echo ""
echo "Next steps:"
echo "  1. Add team members to:  $TIMREV_HOME/config/team.txt"
echo "  2. Add GitHub repos to:  $TIMREV_HOME/config/repos.txt"
echo "  3. Authenticate GitHub:  gh auth login"
echo "  4. Open your AI tool and say: \"Build reviewer personas for my team\""
