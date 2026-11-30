# Pisec camera service

The main purpose of this project is to provide cheap remote surveillance where online connection is metered and limited.

All commands contain help menus that can be displayed with the `--help` flag.

## Motion detection service

This service records and transmits video to a remote server when motion is detected.

The motion detection service is modelled as a finite state machine (see below).

```mermaid
stateDiagram-v2
    [*] --> Detecting

    state if_detected <<choice>>
    Detecting --> if_detected
    if_detected --> Recording: if motion
    if_detected --> Sleeping: if no motion
    Recording --> Sleeping: Sleep
    Sleeping --> Detecting: Wake

    Detecting --> Stopped: Error
    Recording --> Stopped: Error
    Sleeping --> Stopped: Error

    Stopped --> [*]
```

This system continues looping until the service is force-stopped (SIGINT) or an error occurs.

As this system has a sleep stage, the amount of data transferred can be massively reduced, which is ideal for metered mobile data plans.

## Building

Run `uv build` to build a wheel binary (+ archive) for the CLI app.

This can be installed using a package manager like pip or uv.

```bash
pip install pisec_cam-{version}-py3-none-any.whl
```

Where `{version}` is the version of the application.

## Usage

After building an executable script with `uv sync`, you can run this service in the terminal with the following command:

```bash
pisec-cam serve --wait-time-ms 1000 --delta-ms 500 --video-length-s 5 --video-dir ./recordings --max-files 5
```

Or alternatively, you can run the source code directly like below:

```bash
uv run app/main.py serve --wait-time-ms 1000 --delta-ms 500 --video-length-s 5 --video-dir ./recordings --max-files 5
```

This CLI app also includes other useful commands for taking a photo or recording a video on demand.

```bash
pisec-cam record --seconds 10 --video-dir ./recordings
pisec-cam shoot --photo-dir ./photos
```

The command below will help you discover all available commands:

```bash
pisec-cam --help
```
