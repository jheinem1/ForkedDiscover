#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
NAME="plasma-discover-flatpak-only"
VERSION="$(sed -n 's/^set(PROJECT_VERSION "\(.*\)")$/\1/p' "${ROOT}/CMakeLists.txt")"
TOPDIR="${RPM_TOPDIR:-${ROOT}/.rpm-work}"

if [[ -z "${VERSION}" ]]; then
    echo "Unable to determine PROJECT_VERSION from CMakeLists.txt" >&2
    exit 1
fi

rm -rf "${TOPDIR}"
mkdir -p "${TOPDIR}"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}

tar \
    --exclude='.git' \
    --exclude='.rpm-work' \
    --exclude='build-*' \
    --exclude='*.rpm' \
    --transform "s#^\\.#${NAME}-${VERSION}#" \
    -czf "${TOPDIR}/SOURCES/${NAME}-${VERSION}.tar.gz" \
    -C "${ROOT}" .

cp "${ROOT}/packaging/fedora/discover-flatpak-only.spec" "${TOPDIR}/SPECS/"

rpmbuild \
    --define "_topdir ${TOPDIR}" \
    -ba "${TOPDIR}/SPECS/discover-flatpak-only.spec"

find "${TOPDIR}/RPMS" "${TOPDIR}/SRPMS" -type f -name '*.rpm' -print
