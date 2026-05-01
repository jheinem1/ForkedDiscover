#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
IMAGE="${FEDORA_IMAGE:-fedora:rawhide}"

podman run --rm \
    --security-opt label=disable \
    -v "${ROOT}:/work" \
    -w /work \
    "${IMAGE}" \
    bash -lc '
        set -euo pipefail
        dnf -y install dnf-plugins-core rpm-build
        dnf -y builddep packaging/fedora/discover-flatpak-only.spec
        packaging/fedora/build-rpm.sh
        dnf -y install .rpm-work/RPMS/*/plasma-discover-flatpak-only-[0-9]*.rpm
        rpm -q plasma-discover-flatpak-only
        test -x /usr/bin/plasma-discover
    '
