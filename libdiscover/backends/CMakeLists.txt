function(add_unit_test name)
    add_executable(${name} ${ARGN})
    add_test(${name} dbus-run-session ${CMAKE_BINARY_DIR}/bin/${name})
    ecm_mark_as_test(${name})
    target_link_libraries(${name}
        Discover::Common
        Qt::Test
        Qt::Core
        ${EXTRA_LIBS}
    )
endfunction()

# Shared logging category for backends which don't declare their own ones
ecm_qt_declare_logging_category(libdiscover-backend-logging-category_SRCS
    HEADER libdiscover_backend_debug.h
    IDENTIFIER LIBDISCOVER_BACKEND_LOG
    CATEGORY_NAME org.kde.plasma.libdiscover.backend
    DESCRIPTION "libdiscover (backend)"
    EXPORT DISCOVER
)

add_library(libdiscover-backend-logging-category STATIC
    ${libdiscover-backend-logging-category_SRCS}
)

set_property(TARGET libdiscover-backend-logging-category PROPERTY POSITION_INDEPENDENT_CODE ON)

target_link_libraries(libdiscover-backend-logging-category
    PRIVATE
        Qt::Core
)

if (NOT DISCOVER_FLATPAK_ONLY AND KF6Attica_FOUND AND KF6NewStuff_FOUND AND AppStreamQt_FOUND)
   add_subdirectory(KNSBackend)
endif()

if(DISCOVER_FLATPAK_ONLY)
    set(BUILD_PackageKitBackend_DEFAULT OFF)
    set(BUILD_SnapBackend_DEFAULT OFF)
    set(BUILD_FwupdBackend_DEFAULT OFF)
    set(BUILD_RpmOstreeBackend_DEFAULT OFF)
    set(BUILD_AlpineApkBackend_DEFAULT OFF)
else()
    set(BUILD_PackageKitBackend_DEFAULT "${packagekitqt6_FOUND}")
    set(BUILD_SnapBackend_DEFAULT ON)
    set(BUILD_FwupdBackend_DEFAULT ON)
    set(BUILD_RpmOstreeBackend_DEFAULT "${RpmOstree_FOUND}")
    set(BUILD_AlpineApkBackend_DEFAULT ON)
endif()

option(BUILD_PackageKitBackend "Build PackageKit support." "${BUILD_PackageKitBackend_DEFAULT}")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_PackageKitBackend AND AppStreamQt_FOUND)
    add_subdirectory(PackageKitBackend)
endif()

option(BUILD_DummyBackend "Build the DummyBackend" "OFF")
if (BUILD_DummyBackend)
    add_subdirectory(DummyBackend)
endif()

option(BUILD_FlatpakBackend "Build Flatpak support" "ON")
if (DISCOVER_FLATPAK_ONLY AND NOT BUILD_FlatpakBackend)
    message(FATAL_ERROR "DISCOVER_FLATPAK_ONLY requires BUILD_FlatpakBackend=ON")
endif()
if (Flatpak_FOUND AND AppStreamQt_FOUND AND BUILD_FlatpakBackend)
    add_subdirectory(FlatpakBackend)
elseif (BUILD_FlatpakBackend)
    message(WARNING "BUILD_FlatpakBackend enabled but Flatpak=${Flatpak_FOUND} or AppStreamQt=${AppStreamQt_FOUND} not found")
endif()

if(NOT DISCOVER_FLATPAK_ONLY)
    find_package(Snapd 1.65)
    set_package_properties(Snapd PROPERTIES
        DESCRIPTION "Library that exposes Snapd"
        URL "https://www.snapcraft.io"
        PURPOSE "Required to build the Snap backend"
        TYPE OPTIONAL
    )
endif()

option(BUILD_HoloBackend "Build Holo support." "OFF")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_HoloBackend)
    add_subdirectory(HoloBackend)
endif()

option(BUILD_SystemdSysupdateBackend "Build support for Systemd's SysUpdate." "OFF")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_SystemdSysupdateBackend)
    add_subdirectory(SystemdSysupdateBackend)
endif()

option(BUILD_SnapBackend "Build Snap support." "${BUILD_SnapBackend_DEFAULT}")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_SnapBackend AND AppStreamQt_FOUND AND Snapd_FOUND)
    add_subdirectory(SnapBackend)
endif()

option(BUILD_FwupdBackend "Build Fwupd support." "${BUILD_FwupdBackend_DEFAULT}")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_FwupdBackend AND TARGET PkgConfig::Fwupd)
    add_subdirectory(FwupdBackend)
endif()

option(BUILD_RpmOstreeBackend "Build rpm-ostree support." "${BUILD_RpmOstreeBackend_DEFAULT}")
if (NOT DISCOVER_FLATPAK_ONLY AND BUILD_RpmOstreeBackend AND Ostree_FOUND)
    add_subdirectory(RpmOstreeBackend)
endif()

# Optional library
if(NOT DISCOVER_FLATPAK_ONLY)
    find_package(ApkQt CONFIG)
    set_package_properties(ApkQt PROPERTIES
        DESCRIPTION "C++/Qt interface library for Alpine package keeper"
        URL "https://gitlab.com/postmarketOS/libapk-qt"
        PURPOSE "Required to build the Alpine APK backend"
        TYPE OPTIONAL)
endif()

option(BUILD_AlpineApkBackend "Build Alpine APK support." "${BUILD_AlpineApkBackend_DEFAULT}")
if(NOT DISCOVER_FLATPAK_ONLY AND BUILD_AlpineApkBackend AND ApkQt_FOUND)
    add_subdirectory(AlpineApkBackend)
endif()
