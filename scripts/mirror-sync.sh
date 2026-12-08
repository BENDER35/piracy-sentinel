#!/usr/bin/env bash
# Sincronización bidireccional GitHub <-> GitLab.
#
# - Hace fetch de ambos remotos.
# - Integra los cambios que falten en cada lado.
# - Empuja main a ambos.
# - Es idempotente: si ya coinciden, no hace nada.
#
# Instalación recomendada (cada 10 minutos):
#   crontab -e
#   */10 * * * * /ruta/al/repo/scripts/mirror-sync.sh >> /ruta/al/repo/.git/mirror.log 2>&1
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

BRANCH="${BRANCH:-main}"
GH_REMOTE="${GH_REMOTE:-github}"
GL_REMOTE="${GL_REMOTE:-gitlab}"
GH_URL="${GH_URL:-https://github.com/BENDER35/piracy-sentinel.git}"
GL_URL="${GL_URL:-https://gitlab.com/BENDER_5000/piracy-sentinel.git}"
export GIT_TERMINAL_PROMPT=0

log() { printf '[mirror %s] %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*"; }

# Evita ejecuciones solapadas (Linux).
if command -v flock >/dev/null 2>&1; then
  exec 9>"$ROOT/.git/mirror.lock"
  if ! flock -n 9; then
    log "Otra sincronización está en curso; se omite."
    exit 0
  fi
fi

if ! git rev-parse --git-dir >/dev/null 2>&1; then
  log "ERROR: $ROOT no es un repositorio git."
  exit 1
fi

if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  log "Hay cambios sin confirmar en ficheros rastreados; se omite para no perder trabajo."
  exit 3
fi

ensure_remote() {
  local name="$1" url="$2"
  if git remote get-url "$name" >/dev/null 2>&1; then
    git remote set-url "$name" "$url"
  else
    git remote add "$name" "$url"
  fi
}
ensure_remote "$GH_REMOTE" "$GH_URL"
ensure_remote "$GL_REMOTE" "$GL_URL"

git checkout -q "$BRANCH" 2>/dev/null || git checkout -q -b "$BRANCH"

have_remote_branch() {
  git rev-parse --verify -q "$1/$BRANCH" >/dev/null
}

fetch_remote() {
  local r="$1"
  if ! git fetch --prune "$r" "$BRANCH" 2>/dev/null; then
    log "AVISO: no se pudo hacer fetch de $r (¿repo vacío o sin red?)."
    return 1
  fi
  return 0
}

fetch_remote "$GH_REMOTE" || true
fetch_remote "$GL_REMOTE" || true

integrate() {
  local r="$1"
  have_remote_branch "$r" || return 0
  local remote_sha local_sha
  remote_sha="$(git rev-parse "$r/$BRANCH")"
  local_sha="$(git rev-parse HEAD)"
  if [ "$remote_sha" = "$local_sha" ]; then
    return 0
  fi
  if git merge-base --is-ancestor "$remote_sha" HEAD; then
    return 0
  fi
  log "Integrando cambios de $r/$BRANCH ($remote_sha)."
  if ! git merge --no-edit --allow-unrelated-histories -X ours "$r/$BRANCH"; then
    log "ERROR: conflicto al integrar $r. Se aborta sin perder cambios."
    git merge --abort 2>/dev/null || true
    exit 4
  fi
}

integrate "$GH_REMOTE"
integrate "$GL_REMOTE"

push_remote() {
  local r="$1"
  log "Empujando $BRANCH a $r..."
  if ! git push "$r" "$BRANCH" 2>&1 | sed 's/^/    /'; then
    log "ERROR: no se pudo empujar a $r."
    return 1
  fi
  return 0
}

rc=0
push_remote "$GH_REMOTE" || rc=1
push_remote "$GL_REMOTE" || rc=1

if [ "$rc" -eq 0 ]; then
  log "Sincronización completada."
else
  log "Sincronización incompleta."
fi
exit "$rc"
