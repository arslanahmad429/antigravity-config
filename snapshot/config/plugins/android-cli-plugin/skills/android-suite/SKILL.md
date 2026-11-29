---
name: android-suite
description: Master Android Engineering Suite: Complete consolidated suite of all Android skills covering the android CLI, Compose Preview rendering, device mirroring, adb, and layout inspection.
---

# Android Master Suite

Master Android Engineering Suite: Complete consolidated suite of all Android skills covering the android CLI, Compose Preview rendering, device mirroring, adb, and layout inspection.

This master suite consolidates all 3 official skills into a single, comprehensive engineering handbook. Every rule, code snippet, CLI workflow, and parameter schema from the original skills is preserved verbatim below.

---


# ==============================================================================
# Android Master Suite Skill: android-cli
# Description: Provides instructions for installing and using the `android` CLI. The `android` command-line tool is a critical tool for Android development and helps you create new Android projects, run Android apps on devices, manage and interact with Android virtual devices (including screenshots and UI inspection), manage Android SDK components, look up official Android documentation, and discover and install official Android skills.
# ==============================================================================

# Android CLI Specialist

This skill provides instructions for using the `android` CLI tool. The tool includes various commands for creating projects, running applications, interacting with devices, and managing the CLI environment.

## Installation

If the android tool is not in the path, install it. To install run the following command:
Linux x86-64: curl -fsSL https://dl.google.com/android/cli/latest/linux_x86_64/install.sh | bash
Linux ARM64: curl -fsSL https://dl.google.com/android/cli/latest/linux_arm64/install.sh | bash
Mac Arm: curl -fsSL https://dl.google.com/android/cli/latest/darwin_arm64/install.sh | bash
Mac Intel: curl -fsSL https://dl.google.com/android/cli/latest/darwin_x86_64/install.sh | bash
Windows: curl -fsSL https://dl.google.com/android/cli/latest/windows_x86_64/install.cmd -o "%TEMP%\i.cmd" && "%TEMP%\i.cmd"

## SDK management
To manage the installation of Android SDKs and tools, use the `sdk` command. For example:

- `android sdk install <package>[@<version>]...`: Install specific packages. Multiple packages can be specified, separated by spaces. `<version>` defaults to latest. For example: `android sdk install platforms/android-30@2 platforms/android-34`
- `android sdk update [<pkg-name>]`: Update a specific package or all packages to the latest version.
- `android sdk remove <pkg-name>`: Remove a package from the local SDK.
- `android sdk list --all`: List installed and available SDK packages.

## Project creation
Create projects from templates using the `create` command.

For example: `android create empty-activity --name="My App" --output=./my-app`

## Interacting with Android devices
Use the `android layout` command to inspect the UI layout of an Android application in JSON format.
Use the `android screen` command to visually inspect the UI and obtain bounding coordinates for visual regions.

**IMPORTANT:** Before using `android layout` or `android screen`, you MUST read this reference: [interact.md](references/interact.md)
The reference file [interact.md](references/interact.md) contains instructions for properly interacting with Android devices. Follow its instructions exactly.

### Running journey tests
Journey tests involve device interaction; use the `android layout` and `android screen` commands to evaluate Journeys.
The instructions for device interaction apply here as well.

**IMPORTANT:** Before evaluating a journey, you MUST read this reference: [journeys.md](references/journeys.md)
The reference file [journeys.md](references/journeys.md) contains instructions for correctly evaluating an Android journey. Follow its instructions exactly.

## Doc searching
The `docs` command searches authoritative, high-quality Android developer documentation in the Android Knowledge Base.
By providing a few keywords, this tool will return high quality articles that contain examples or guidance on how to use Android APIs or libraries.
Use this tool to obtain additional information on how to achieve Android-specific tasks or to know more about Android APIs, surfaces, libraries, or devices.

Always use this tool to get the most up-to-date information about Android concepts. Typical good use cases are:
  - Finding migration guides for APIs.
  - Finding examples for APIs.
  - Finding up-to-date information about Android APIs.
  - Finding best practices for Android concepts.

## Running APKs
Use the `run` command to run Android apps.

## Managing emulators

Manage Android Virtual Devices (AVDs) using the `android emulator` command

## Capturing screenshots

Capture an image of the current screen of a connected Android device and output it to a file using the `android screen` command.

## Managing skills

Manage agent skills for Android using the `android skills` command.

## Updating the CLI

Update the Android CLI using the `android update` command.

# `android help` output

Usage: android [-Vhv] [--sdk=PARAM] [COMMAND]
  -h, --help       Shows the help message for the specified command
      --sdk=PARAM  Path to the Android SDK
  -v, --verbose    Enable verbose output for troubleshooting
  -V, --version    Print version information and exit
Commands:
  auth        Authentication commands. Log in/out of Google services for Android
              CLI
  completion  Installs shell autocomplete configuration for Android CLI in the
              current user profile
  create      Creates a new Android project from available templates. You can
              specify the project name, output directory, `minSdk` value, and
              dry-run execution
  describe    Analyzes an Android project to generate descriptive metadata. This
              command identifies and outputs the paths to JSON files that detail
              the project's structure, including build targets and their
              corresponding output artifact locations (such as APKs). This
              information enables other tools and commands to locate build
              artifacts efficiently
  device      Manage physical Android devices. Create remote physical device
              reservations
  docs        Searches and fetches developer documentation from the official
              Android Knowledge Base
  emulator    Manages Android Virtual Devices (AVDs). Includes commands to
              start, stop, list, and view details about emulators
  help        Shows the help information for a specified command
  info        Prints environment information including SDK location, connected
              devices, and configuration variables
  init        Initializes the environment for Android CLI. Sets up required
              configurations, directories, and default skills
  install     Installs an Android app (one or more APKs) on a connected device
              or emulator without activating any components, using incremental
              optimizations for faster deployment than `adb`
  layout      Returns the layout tree of an app
  run         Builds, deploys, and launches an Android app on a connected device
              or emulator
  screen      Captures and inspects the screen of a connected Android device or
              emulator
  sdk         Manages the Android SDK installation. Includes commands to
              install, update, remove, and list available and installed SDK
              packages
  skills      Manages Android CLI skills. Includes commands to install, remove,
              list, and search for skills by keyword
  studio      Connects Android CLI to a running Android Studio instance to
              analyze files, find declarations and usages, render Compose
              previews, and look up library versions
  update      Updates Android CLI to the latest version

auth
          Usage: android auth [-h] [COMMAND]
          Authentication commands. Log in/out of Google services for Android CLI
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            login   Log in to Google services for Android CLI
            logout  Log out from Google services for Android CLI
            status  Prints the currently signed-in account

completion
          Usage: android completion [-h] [<shell>]
          Installs shell autocomplete configuration for Android CLI in the
          current user profile
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          
          Positional Parameters:
            <shell>  If provided, prints the completion configuration script for
                     the specified shell without installing it. Supports Bash
                     and Zsh

create
          Usage: android create [-h] [--application-id=PARAM] [--force] [--list]
                                [--min-sdk=PARAM] [--name=PARAM] [--namespace=PARAM]
                                [--output=PARAM] [<template-name>]
          Creates a new Android project from available templates. You can
          specify the project name, output directory, `minSdk` value, and
          dry-run execution
          
          Options:
                --application-id=PARAM  The app ID for the app, for example
                                        `com.example.myapp`
                --force                 Allow creating the project in a
                                        non-empty directory, overwriting
                                        existing files
            -h, --help                  Shows the help message for the specified
                                        command
                --list                  List all available templates
                --min-sdk=PARAM         The `minSdk` value supported by the app
                                        (the default value is defined in the
                                        template)
                --name=PARAM            The name of the app, for example `My
                                        Application`
                --namespace=PARAM       The namespace for resources and package
                                        name for Kotlin source files
            -o, --output=PARAM          The destination project directory path
                                        (the default value is `.`)
          
          android options:
                --sdk=PARAM             Path to the Android SDK
            -v, --verbose               Enable verbose output for
                                        troubleshooting
            -V, --version               Print version information and exit
          
          Positional Parameters:
            <template-name>  The template name

describe
          Usage: android describe [-h] [--project_dir=PARAM]
          Analyzes an Android project to generate descriptive metadata. This
          command identifies and outputs the paths to JSON files that detail the
          project's structure, including build targets and their corresponding
          output artifact locations (such as APKs). This information enables
          other tools and commands to locate build artifacts efficiently
          
          Options:
            -h, --help               Shows the help message for the specified
                                     command
                --project_dir=PARAM  The project directory to describe
          
          android options:
                --sdk=PARAM          Path to the Android SDK
            -v, --verbose            Enable verbose output for troubleshooting
            -V, --version            Print version information and exit

device
          Usage: android device [-h] [COMMAND]
          Manage physical Android devices. Create remote physical device
          reservations
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            remote  Manage remote physical devices. Includes commands to list,
                    reserve, connect to, and manage remote device reservations

docs
          Usage: android docs [-h] [COMMAND]
          Searches and fetches developer documentation from the official Android
          Knowledge Base
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            fetch   Fetches an Android documentation article from a URL starting
                    with `kb://`
            search  Searches Android documentation. Enclose keywords in quotes

emulator
          Usage: android emulator [-h] [COMMAND]
          Manages Android Virtual Devices (AVDs). Includes commands to start,
          stop, list, and view details about emulators
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            create  Creates a virtual device
            list    Lists available virtual devices
            remove  Deletes a virtual device
            start   Launches the specified virtual device. This command returns
                    when the emulator is fully started and ready to use
            stop    Stops the specified virtual device

help
          Usage: android help [-h] [COMMAND]
          Shows the help information for a specified command
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          
          Positional Parameters:
            COMMAND  The command to show help for

info
          Usage: android info [-h] [<field>]
          Prints environment information including SDK location, connected
          devices, and configuration variables
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          
          Positional Parameters:
            <field>  The specific field to print the value of. If omitted,
                     prints all fields

init
          Usage: android init [-h]
          Initializes the environment for Android CLI. Sets up required
          configurations, directories, and default skills
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit

install
          Usage: android install [-h] [--apks=PARAM] [--device=PARAM] [--install-options=PARAM]
                                 [--use-delta-install]
          Installs an Android app (one or more APKs) on a connected device or
          emulator without activating any components, using incremental
          optimizations for faster deployment than `adb`
          
          Options:
                --apks=PARAM             The paths to the APKs, comma separated
                --device=PARAM           The device serial number
            -h, --help                   Shows the help message for the
                                         specified command
                --install-options=PARAM  Additional options or flags to pass to
                                         package manager install (for example,
                                         `-g`, `-d`)
                --use-delta-install      Use fast delta install (speeds up
                                         incremental updates by transferring
                                         only modified code and resources;
                                         default: `true`)
          
          android options:
                --sdk=PARAM              Path to the Android SDK
            -v, --verbose                Enable verbose output for
                                         troubleshooting
            -V, --version                Print version information and exit

layout
          Usage: android layout [-dhp] [--device=PARAM] [--flat] [--full] [--no-idle]
                                [--output=PARAM]
          Returns the layout tree of an app
          
          Options:
                --device=PARAM  The device serial number
            -d, --diff          Deprecated; no-op flag. Will be removed in a
                                future release
                --flat          Returns a flat list instead of a tree
                --full          Returns the full tree, including non-interactive
                                and hidden elements
            -h, --help          Shows the help message for the specified command
                --no-idle       Don't wait for layout idle state when fetching
                                layout
            -o, --output=PARAM  Writes the layout to the specified file or
                                directory. If omitted, prints to standard output
            -p, --pretty        Pretty-prints the returned JSON
          
          android options:
                --sdk=PARAM     Path to the Android SDK
            -v, --verbose       Enable verbose output for troubleshooting
            -V, --version       Print version information and exit

run
          Usage: android run [-h] [--activity=PARAM] [--apks=PARAM] [--debug] [--device=PARAM]
                             [--install-options=PARAM] [--type=PARAM] [--use-delta-install]
          Builds, deploys, and launches an Android app on a connected device or
          emulator
          
          Options:
                --activity=PARAM         The activity name
                --apks=PARAM             The paths to the APKs, comma separated
                --debug                  Run in debug mode
                --device=PARAM           The device serial number
            -h, --help                   Shows the help message for the
                                         specified command
                --install-options=PARAM  Additional options or flags to pass to
                                         package manager install (for example,
                                         `-g`, `-d`)
                --type=PARAM             The component type (`ACTIVITY`,
                                         `WATCH_FACE`, `TILE`, `COMPLICATION`,
                                         `DECLARATIVE_WATCH_FACE`,
                                         `WEAR_WIDGET`)
                --use-delta-install      Use fast delta install (speeds up
                                         incremental updates by transferring
                                         only modified code and resources;
                                         default: `true`)
          
          android options:
                --sdk=PARAM              Path to the Android SDK
            -v, --verbose                Enable verbose output for
                                         troubleshooting
            -V, --version                Print version information and exit

screen
          Usage: android screen [-h] [COMMAND]
          Captures and inspects the screen of a connected Android device or
          emulator
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            capture  Outputs the device screen to a PNG
            resolve  Targets UI elements visually. Substitutes bounding box
                     coordinates from an annotated screenshot into a string,
                     replacing all instances of `#N` with the center coordinates
                     of the bounding box labeled `N`

sdk
          Usage: android sdk [-h] [--ignore-outdated-xmls] [--platform=PARAM]
                             [COMMAND]
          Manages the Android SDK installation. Includes commands to install,
          update, remove, and list available and installed SDK packages
          
          Options:
            -h, --help                  Shows the help message for the specified
                                        command
                --ignore-outdated-xmls  When installing or updating packages, do
                                        not update other packages' XML files
                --platform=PARAM        Target platform `<os>_<arch>` (for
                                        example, `linux_x86_64`, `mac_arm64`, or
                                        `windows_x86`); defaults to the current
                                        host
          
          android options:
                --sdk=PARAM             Path to the Android SDK
            -v, --verbose               Enable verbose output for
                                        troubleshooting
            -V, --version               Print version information and exit
          Commands:
            install  Installs SDK packages
            list     Lists installed and available SDK packages
            remove   Removes packages from the SDK
            update   Updates one or all packages to the latest version

skills
          Usage: android skills [-h] [COMMAND]
          Manages Android CLI skills. Includes commands to install, remove,
          list, and search for skills by keyword
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            add     Installs a specific skill by its ID to your environment
            find    Searches for available skills in the repository matching a
                    keyword
            list    Lists installed and available skills
            remove  Removes an installed skill by its ID
            update  Updates installed skills

studio
          Usage: android studio [-h] [COMMAND]
          Connects Android CLI to a running Android Studio instance to analyze
          files, find declarations and usages, render Compose previews, and look
          up library versions
          
          Options:
            -h, --help       Shows the help message for the specified command
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit
          Commands:
            analyze-file            Analyzes a file in Android Studio
            check                   Checks the status of running Android Studio
                                    instances
            find-declaration        Finds the declaration of a symbol
            find-usages             Finds usages of a symbol
            open-file               Opens a file in Android Studio
            render-compose-preview  Renders a Compose preview in Android Studio
            version-lookup          Looks up the latest available versions of
                                    Maven artifacts, Android versions, and SDK
                                    tools

update
          Usage: android update [-h] [--url=PARAM]
          Updates Android CLI to the latest version
          
          Options:
            -h, --help       Shows the help message for the specified command
                --url=PARAM  The URL to download the update from
          
          android options:
                --sdk=PARAM  Path to the Android SDK
            -v, --verbose    Enable verbose output for troubleshooting
            -V, --version    Print version information and exit

---

# ==============================================================================
# Android Master Suite Skill: compose-preview
# Description: Instructions for the Android Compose Preview sidecar, which renders Jetpack Compose @Preview functions with `android preview render` and shows them in the Android Compose Preview pane. Use it when the user wants to see a Compose preview, or to review the result of UI changes — re-render after changing the code so that the pane shows the result.
# ==============================================================================

# Android Compose Preview Skill

The **Android Compose Preview** sidecar (plugin `android-cli`) is a local web server run by `android sidecar run compose-preview`.
It renders Compose `@Preview` functions with the `android preview render` CLI, and shows the result in the **Android Compose Preview**
pane, one preview below the other. A function can produce several images (one per `@Preview` annotation, or per value of a
`PreviewParameterProvider`): the pane shows them side by side. Configuring a new session replaces the previews shown.

## Rendering previews

1. **Agree on what to render.** Find the candidate `@Preview` functions (e.g. `grep -rn "@Preview" --include=*.kt <module>`, or by
   running `<android_bin> preview list --reference <reference> [--all] [--format=text|json] [-- <build_args>...]` in `project_dir`
   using `android_bin` from `GET /api/status` to also discover custom MultiPreview functions) and **ask the user** which previews to
   render, and confirm the arguments of `android preview render` (see [Arguments](#arguments)). Do not guess silently when several
   modules or previews match.
2. **Configure and render** with `POST /api/session` (see [HTTP API](#http-api)), with `"wait": true` so you get the result. The
   sidecar runs `android preview render`; do not run it yourself.
3. **Check the result.** If the job `status` is `failed`, read its `output` (build errors, render errors, missing classes), fix
   the problem, and render again with `POST /api/render`. If it is `completed`, tell the user to open the
   **Android Compose Preview** pane. You can look at the rendered images yourself: their paths are in the job `images`, and per
   preview in `GET /api/state`.
4. **After changing the code** of a rendered preview, **re-render** with `POST /api/render` and `"wait": true`, **only after
   all your code edits are saved**: never start the render in the same batch of parallel tool calls as an edit, or it may build
   the old code. Fix any render failure. Then tell the user that the pane shows the result, summarizing what you changed.

## Arguments

**Do not run `android preview render` (or `android preview render --help`) yourself.** The sidecar runs it, and it may not even be available
in your shell. To check the arguments, configure the session: a wrong reference fails within seconds, and the error is in the job
`output` (e.g. `No supported build system found for path: ...`). Fix the arguments and call `POST /api/session` again.

The sidecar runs, in `project_dir`, a single command that builds the project once and renders all the previews of the session (or,
if the command line would be too long, several commands one after the other, each with some of the previews):

```bash
android preview render [--daemon] [--component-tree] <reference> --fqn <fqn1> --fqn <fqn2>... [-- <build_args>...]
```

`--daemon` and `--component-tree` are settings of the pane (`--component-tree` on by default, `--daemon` off by default, see `/api/settings`). With `--daemon`, the renderer
keeps running in the background until it is idle for 10 minutes, which makes the next renders faster. With `--component-tree`, it
writes next to each image a JSON file with its composables (see `bounds_url` below), which the pane uses to highlight the composable
under the mouse.

- `reference`: the previewable unit, `[<system>://]<path>?<target>`:
  - `<path>` is a directory relative to `project_dir` (`.` for `project_dir` itself) from which the build system is detected;
  - `<target>` identifies the module or target in that build system: for Gradle, the project path and the build variant,
    `:<project>[@<variant>]` (e.g. `:app@debug`, `:feature:home@demoDebug`). The variant defaults to `debug`: a module with product
    flavors has no `debug` variant, so give the full variant name, flavors first (e.g. `demoDebug`). For Bazel, a label.
  - `<system>` is the build system name. When it is omitted, the build system is detected from `<path>`; if that fails, or
    several build systems match, give it explicitly. Built-in systems: `gradle`, `bazel`, `soong`, `lightbuild`; the user may
    have configured custom ones (e.g. `blaze`).
  - Examples: `gradle://.?:app@debug`, `gradle://.?:feature:home@demoDebug`, `bazel://.?//app/src/main:ui`,
    `blaze://.?//java/com/example/ui:ui` (google3, with `project_dir` the `google3` directory).
  - Ask the user if you are not sure which build system or target to use.
- `fqn`: the fully qualified name of a `@Preview` function to render (`fqns` in the API): the package, the class containing the
  function (for a top-level function in `HomeScreen.kt`, the file class `HomeScreenKt`), and the function name, e.g.
  `com.example.ui.HomeScreenKt.HomeScreenPreview`. The target must contain the files that declare the functions. You can list the
  available `@Preview` (and MultiPreview) FQNs in a target without rendering by running
  `<android_bin> preview list --reference <reference> [--all] [--format=text|json] [-- <build_args>...]` in `project_dir` (`--all`
  includes local workspace module dependencies; `--format=json` returns `@Preview` annotation parameters and
  `PreviewParameterProvider` metadata).
- `build_args`: arguments passed verbatim to the build system (optional).

## Finding the server

The port is chosen by the sidecar host and **changes every time the sidecar restarts**. The server listens on the loopback interface
only. Find its URL, in this order:

1. **The server info file**, written when the server starts and deleted when it stops:

   ```bash
   cat ~/.android/cli/sidecars/compose-preview.json
   # {"name":"compose-preview","url":"http://127.0.0.1:<PORT>","port":<PORT>,"pid":...,"started_at":...}
   ```

   (`$ANDROID_USER_HOME/cli/sidecars/compose-preview.json` if `ANDROID_USER_HOME` is set.)
2. As a last resort, the last "listening" line of the sidecar log, with a shell command (the file is not readable with file-viewing
   tools, and the command may need to run outside the sandbox):
   `tail -n 5 ~/.gemini/jetski/sidecar_data/android-cli/compose-preview/logs/sidecar.log`.

Then check it responds: `curl -s <URL>/api/status`. If it does not, the URL is stale or the sidecar is not running: ask the user
to open the **Android Compose Preview** pane (from the plugins menu of the conversation), which starts the sidecar, then look
for its URL again.

Call the server directly on `127.0.0.1:<PORT>`. Do not use the pane's proxied URL, which requires the user's browser credentials.

## HTTP API

All responses are JSON. Errors are `{"error": "..."}` with a 4xx/5xx status. Requests with an `Origin` header from another site are
rejected with 403; plain `curl` requests are accepted.

**Always send the header `X-Sidecar-Conversation: <your conversation ID>` with `POST /api/session`, `POST /api/render` and `GET
/api/state`.** The sidecar keeps the session, the previews and the last render of each conversation apart, and the pane of a
conversation only shows the previews of that conversation: without the header, the user does not see your previews. Use the header,
not a query parameter, and keep the URLs without a query string.

- `POST /api/session` `{"project_dir": "<absolute path>", "reference": "...", "fqns": ["..."], "build_args": [],
  "output_dir": "<absolute path>", "render": true, "wait": true}`: sets what to render, and renders it unless `"render": false`.
  `build_args` and `output_dir` (default: `<project_dir>/build/compose-preview`) are optional. The pane stops showing the previous
  previews. Returns `{"session": {...}, "job": {...}}`.
- `POST /api/render` `{"wait": true}`: re-renders all the previews of the current session (e.g. after changing code). If a
  render is already running, it returns that render instead of starting another one. With `"wait": true`, the request returns
  when the render is done; otherwise poll `GET /api/jobs/<id>`. The render builds the project first, so it can take minutes.
- `GET /api/jobs/<id>`: a render job: `{"id", "commands": [[...], ...], "status": "running"|"completed"|"failed", "error",
  "output": [lines], "images": ["<path>", ...]}`, with the command that renders all the previews (or the commands run one after the
  other, each with some of the previews). The job fails if any
  preview fails: the `error` lists the failed previews with their render error (e.g. a missing class), and the other previews
  are still rendered. If the build fails, all the previews fail with `android preview failed with exit code <n>`: the reason is in
  the `output`.
- `GET /api/state`: everything the pane shows: `{"session", "render": <last job>, "previews": [{"fqn", "name",
  "status": "pending"|"rendering"|"completed"|"failed", "error", "images": [{"name", "path", "image_url", "bounds_url", "configuration"}]}]}`. A
  preview whose render failed keeps the images of its previous render. `bounds_url` (`GET /api/bounds/<preview>/<image>`, or `null`
  when the component tree setting is off) is the component tree of the image (also copied next to the image as
  `<image name>.json`): `{"previewId", "methodFQN", "width", "height", "components": [...]}`, a tree of `{"name", "bounds":
  {"left", "top", "right", "bottom"}, "sourceLocation": {"fileName", "lineNumber"}, "semantics", "parameters", "modifiers",
  "children"}` composables, with bounds in pixels of the image (see [Reading the component tree](#reading-the-component-tree)).
  `configuration` (or `null` without a component tree) is the configuration the image was rendered with, from its component tree:
  `{"display_name", "width", "height", "density_dpi", "font_scale", "ui_mode", "device_id"}` (each field only if known);
  `ui_mode & 0x30 == 0x20` is night mode, and `ui_mode & 0x0f` the type of device (1 normal, 4 TV, 6 watch...).
- `GET /api/status`: `{"status": "ok", "android_bin", "rendering": bool}`.
- `GET /api/settings`: `{"use_daemon": false, "use_daemon_default": false, "component_tree": true, "component_tree_default": true}`:
  whether `android preview render` runs with `--daemon` and `--component-tree`. The user changes them in the pane; `POST
  /api/settings` with the settings to change (e.g. `{"use_daemon": true}`) changes them too, from the next render on, and keeps the
  others. Do not change them unless the user asks.

Example:

```bash
curl -s -X POST http://127.0.0.1:$PORT/api/session -H "X-Sidecar-Conversation: $CONVERSATION_ID" \
  -H 'Content-Type: application/json' -d '{
  "project_dir": "/home/me/MyApp", "reference": "<reference>",
  "fqns": ["com.example.ui.HomeScreenKt.HomeScreenPreview"], "wait": true}'
```

## Files

The images of each preview are copied to `<output_dir>/<fqn>/`, and replaced by the next render of that preview. They are named
`<function>_<n>.png` (`n` from 0), or `<function>_<display name>.png` for the values of a `PreviewParameterProvider`. The
`@Preview(name = ...)` is not used, and the order of the numbered images does not tell their configuration: read it from the
`configuration` of each image in `GET /api/state` (e.g. night mode, font scale, device), or open the images, and do not assume an
order.

## Reading the component tree

The component tree describes what each image shows, without looking at its pixels. For each composable: `name`, `bounds` (in
pixels of the image), `sourceLocation` (`fileName` and `lineNumber` of the call), and, when the renderer could extract them:

- `semantics`: what it means to the user and to accessibility services, e.g. `text`, `contentDescription`, `role`, `testTag`,
  `stateDescription`, `toggleableState`, `selected`, `disabled`, `heading`, `error`, `progress`, `actions`.
- `modifiers`: e.g. `padding`, `size`, `width`, `height`, `fill`, `background` (color or brush, and shape), `shadow`, `alpha`,
  `clip`, `clickable`, `scroll`, `weight`, `align`.
- `parameters`: the arguments of the call that are not their default value, e.g. the `color` and `fontSize` of a `Text`.

Use it to find the code that draws a part of an image (`sourceLocation`), to check a change (e.g. the `padding` or `text` you
expect), and to review accessibility (clickable composables without `contentDescription` or text, missing `role`). To get only the
trees, without rendering images, run `android preview render --component-tree --no-image` yourself (the pane does not show trees
without images).

## Guidelines

1. Render only the previews the user asked for: rendering more previews makes each render longer.
2. After each render, report failures with the relevant `output` lines instead of silently retrying.

---

# ==============================================================================
# Android Master Suite Skill: device-hub
# Description: Instructions for working with the Android Device Hub sidecar, which lists, starts, stops, creates and removes Android Virtual Devices (AVDs), lists physical devices connected to adb, and lets the user mirror and control any of them (video, touch, keyboard, mouse wheel) in the Device Hub pane. Also explains how to inspect and interact with the screen the user is mirroring, with `android layout`, `android screen` and `adb`.
# ==============================================================================

# Android Device Hub Skill

The **Android Device Hub** sidecar (plugin `android-cli`) is a local web server run by `android sidecar run device-hub`. Its pane
shows the user's devices and lets them:

- start, stop, create and remove **emulators** (AVDs), through the `android emulator` CLI;
- **mirror** any running emulator or **physical device** connected to adb: live video of the display, with touch, keyboard and
  mouse-wheel input forwarded to the device.

Physical devices include USB devices and devices attached with `adb connect` (e.g. a phone tunneled from another machine). They can
only be mirrored: start, stop, create and remove only apply to emulators.

## When to use it

- The user asks to **see or interact with a device screen**: tell them to open the **Android Device Hub** pane and click **Mirror**
  on the device (it must be online). You cannot see the mirrored video yourself; inspect the screen with the commands in
  [Inspecting the mirrored screen](#inspecting-the-mirrored-screen).
- You need to know **which devices the user sees** in the pane, or to start/stop an emulator so that the pane reflects it.

For scripted work, the `android emulator` CLI (`android emulator list|start|stop|create|remove`) and `adb` do the same operations
directly, and are usually simpler than the HTTP API. Operations started from the CLI also show up in the pane, since the pane reads
the same AVD and emulator files.

## Inspecting the mirrored screen

The mirror shows the user the live screen, but you can only inspect it with the `android` CLI and `adb`. They run on the same adb
server as the sidecar, so they reach every device listed by the pane, including physical devices attached with `adb connect` (e.g.
`127.0.0.1:6555`). Any input you send shows up live in the user's mirror view. Taking a screenshot or a layout does not disturb an
open mirror.

1. **Pick the device** the user is looking at: its `serial` in `GET /api/devices` (only online devices can be inspected), or
   `adb devices`.
2. **Read the UI structure** (start here; it is fast and text-based):
   ```bash
   android layout --device <serial> --pretty        # add --full for hidden and non-interactive elements, --flat for a list
   ```
   It returns the visible text, resource IDs, content descriptions, states and bounds of the UI elements.
3. **Look at the pixels** when the layout is not enough (custom-drawn UI, games, WebViews, images, or to check how the screen
   actually looks):
   ```bash
   android screen capture --device <serial> --annotate --output /tmp/screen.png
   ```
   `--annotate` draws numbered boxes around the UI elements detected in the screenshot. Open the PNG to view it. Omit
   `--annotate` for a plain screenshot.
4. **Act on an element**: tap the center of the element bounds reported by `android layout`, or substitute the center of an
   annotated box `#N` with `android screen resolve`:
   ```bash
   adb -s <serial> shell $(android screen resolve --screenshot /tmp/screen.png --string "input tap #7")
   ```
   Other input: `adb -s <serial> shell input text '<text>'`, `input keyevent KEYCODE_BACK`, `input swipe x1 y1 x2 y2`.

A screen capture takes a few seconds (more for a device attached over a tunnel), so re-capture only after actions that change the
screen. Secure windows (e.g. banking apps, DRM video) capture as black, as they appear in the mirror.

## Finding the server

The port is chosen by the sidecar host and **changes every time the sidecar restarts**. The server listens on the loopback interface
only. Find the current port from the last "listening" line of the sidecar log:

```bash
grep -o 'Device Hub listening on http://localhost:[0-9]*' \
  ~/.gemini/jetski/sidecar_data/android-cli/device-hub/logs/sidecar.log | tail -1
```

Then check it responds: `curl -s http://127.0.0.1:$PORT/api/status`.

Call the server directly on `127.0.0.1:$PORT` from the machine it runs on. Do not use the pane's proxied URL, which requires the
user's browser credentials.

## HTTP API

All responses are JSON. Errors are `{"error": "..."}` with a 4xx status.

### Read

- `GET /api/status`: `{"status": "ok", "port": <loopback port>, "android_bin": ..., "active_jobs": N, "server_time": ms}`
- `GET /api/devices`: `{"devices": [...]}`, emulators first, then physical devices:
  - Emulator: `{"kind": "emulator", "id": "<avd id>", "name", "target": "<API level>", "path", "status": "Online"|"Offline",
    "serial": "emulator-5554"|null, "active_job": {"id", "action", "status"}|null, "error": "<error of the last job on the
    device, if it failed>"|null}`
  - Physical device: `{"kind": "physical", "id": "<serial>", "name": "<model>", "target": "Android 15 (API 35)", "status":
    "Online"|"Unauthorized"|"Offline", "state": "<adb state>", "serial": "<serial>", "active_job": null}`
  - Both have `"api_level": "36"|null`, `"abi": "x86_64"|null`, `"android_version": "Android 16.0 (\"Baklava\")"|null` and
    `"form_factor": "phone"|"wear"|"tv"|"automotive"|"desktop"|"xr"`.
  - "Online" for an emulator means its process is running; it may still be booting. Wait for boot with
    `adb -s <serial> wait-for-device shell 'while [ -z "$(getprop sys.boot_completed)" ]; do sleep 1; done'`.
  - "Unauthorized" means the user must accept the "Allow USB debugging?" prompt on the device.
- `GET /api/profiles`: `{"profiles": [...]}`, the device profiles accepted by `/api/create`.
- `GET /api/jobs`: `{"jobs": [...]}`, the 50 most recent jobs, newest first: `{"id", "cmd", "action", "target", "status":
  "running"|"completed"|"failed", "output": [lines], "error", "created_at", "completed_at"}`.
- `GET /api/logs`: `{"logs": [...]}`, the server log shown in the pane.

### Actions

Actions run as background jobs. They return immediately with `{"job_id", "status", ...}`; poll `GET /api/jobs` for the result. The
body is JSON:

- `POST /api/start` `{"device": "<avd id>", "cold": false}`: start an emulator. The job completes once the device has booted.
- `POST /api/stop` `{"device": "<avd id>"}`: stop an emulator.
- `POST /api/create` `{"profile": "<profile>"}`: create an AVD from a profile listed by `/api/profiles`.
- `POST /api/remove` `{"device": "<avd id>", "force": false}`: delete an AVD. Stop it first; this is not checked. `force` deletes
  the AVD's `.ini` file even if its `.avd` folder is missing or invalid.

Example:

```bash
curl -s -X POST http://127.0.0.1:$PORT/api/start -H 'Content-Type: application/json' -d '{"device": "medium_phone"}'
curl -s http://127.0.0.1:$PORT/api/jobs
```

Requests with an `Origin` header from another site are rejected with 403; plain `curl` requests are accepted.

### Mirroring

The pane mirrors a device through the WebSocket `/mirror/ws`, which is for the web UI only. To send input to a device yourself, use
`adb shell input` instead. Opening a mirror of a device that is already mirrored in another view takes over the session: the other
view is disconnected.

## Guidelines

1. Check `GET /api/devices` (or `android emulator list` and `adb devices`) before starting a device, to avoid starting one that is
   already running.
2. Do not start several jobs on the same device at once (e.g. start and remove): the server does not serialize them.
3. After starting an emulator for the user to look at, tell them they can mirror it from the Device Hub pane.

---
