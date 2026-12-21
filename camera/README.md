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

## Development Environments

This project supports both Pi devices and generic systems.

Pi systems run the project using the system interpreter as the picamera2 and opencv packages are installed using apt for compatibility reasons.
Generic systems install all dependencies using uv.

To switch between Pi or generic environments, set the MISE_ENV environment variable to pi (can be done in .miserc.toml or shell startup script e.g. .bashrc).
If the MISE_ENV environment variable is left unset, the project will assume you are developing for generic systems.

## Building

Run `mise run build` to build a wheel binary (+ archive) for the CLI app.

This can be installed using a package manager like pip or uv.

```bash
pip install pisec_cam-{version}-py3-none-any.whl
```

Where `{version}` is the version of the application.

> [!NOTE]
> For Pi systems, you should install the wheel to the system (using pip) and
> not a virtual environment.

### Docker

To build the docker image, 2 docker files have been included: One for pi systems and one for generic devices.

The command to build the docker image can be seen below:

```bash
mise run build image
```

## Usage

After installing the required dependencies using `mise restore`, you can run this service in the terminal with the following command:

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
