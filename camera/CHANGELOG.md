# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.3.0] - 2026-12-12

### Added

- Pi support with Picamera2-based camera types
- Dockerfile for pi builds
- Script for setting up development on Pi device

### Changed

- Downgraded to python 3.11 for better Raspberry Pi support (debian bookworm)
- FPS values are in floats instead of integers
- All time values (e.g. sleep time) are floats instead of integers

### Fixed

- Videos recorded should have more consistent frame pacing (not sped up)
- Running out of memory when recording long videos

## [0.2.1] - 2026-11-14

### Added

- Arguments for `shoot` and `record` commands to set the OpenCV camera ID
- Environment variable for OpenCV camera ID
- Ability to set the default OpenCV camera ID (if using the OpenCV camera type)

### Fixed

- Default Windows config/data path isn't real (changed to AppData/Local)
- Dependabot: Updated `dnspython` to 2.9.2 to fix vulnerability CWE-674

## [0.2.0] - 2026-11-06

### Added

- Docker image release

### Changed

- Video and photo directories are set by DATA_DIR environment variable by default
- OpenCV now headless
- Updated to python 3.14 and uv 0.13.5

## [0.1.0] - 2026-10-10

### Added

- Initial release of pisec-camera
- FSM based algorithm with interchangeable parts
- Frame difference motion detection algorithm that's easy to swap out
- Keeps a list/buffer of video files and automatically deletes when limit is reached
- Ability to send data to the pisec-server or work standalone without network access
- Feature flags to customise the behaviour of the app (e.g. video list/buffer size)
- OAuth 2.0 authentication with automatic retries
- Easy to use CLI with help outputs
