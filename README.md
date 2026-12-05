# SmartAgriBot 2.0

**Autonomous agricultural robotics in Webots R2025a.** A four-wheel rover scouts eight farm beds, reads soil conditions, selects one or more implements, handles service trips and returns home. Alongside it, 48 managed sampling points and 96 untreated reference specimens evolve through four crop-specific lifecycles.

![Webots farm overview](evidence/webots-survey/farm-view.png)

## Start on Windows

1. Extract the entire project if using the ZIP. Keep the world, controller, meshes and textures in their sibling folders.
2. Double-click **Launch_SmartAgriBot.cmd**. The launcher creates a local Python virtual environment, configures the Webots controller interpreter and opens the farm.
3. Press **Play** or **Fast** if Webots opens paused. The showcase visits one sampling point in each bed and demonstrates all seven tool types. The rover unloads its harvest and returns to the charging station.

Webots R2025a and Python 3.10 or newer are required. The simulation has no pip requirements. This laptop's installation at `D:\We Bots\Webots` is detected automatically. For other installations, put Webots on PATH or set `WEBOTS_HOME` to its installation directory. The launcher also detects common Windows installation paths. On Linux or macOS, run `python3 start.py` with the Webots executable on PATH.

To open the world from an existing Webots window, run `python start.py --configure` once from the project folder, then open **worlds/smart_farm.wbt**. Run the configuration again after moving the project. The local interpreter configuration and virtual environment are generated per machine.

## Drive it yourself

Press **1** for manual driving or **2** for autonomous farming at any time while Webots is playing. Click the 3D farm view or the Rover controls window first. To start directly in manual mode, double-click **Launch_Manual.cmd** on Windows, or run `python start.py --manual`. A separate **Rover controls** window opens alongside Webots. Press Play in Webots if the agricultural day is stationary. Use the buttons in the panel or click the panel or 3D view to give it keyboard focus. Press **H** in the 3D view to reopen the panel. The panel uses Python's standard Tk interface.

| Action | Keys or buttons |
| --- | --- |
| Drive forward, reverse and turn | Hold **W/S/A/D** or arrow keys, then release to stop. Clicking a direction gives a short move. |
| Approach the nearest sampling point | **G** drives along the marked aisles and faces the plot. Steering takes over immediately. |
| Read the soil and RGB camera | **Q** when the panel shows **in reach**. The run folder receives a camera image and sensor record. |
| Prepare soil and plant a seed | **C** cultivates an empty bed. **B** sows its assigned crop on prepared soil. |
| Water, fertilize, treat pests, remove weeds, harvest | **I**, **F**, **T**, **R**, **E**, respectively |
| Charge, refill or unload | Stop at the matching depot and press **J**. The service lane runs along the south fence. |
| Hold or release the rover | **X** stops the rover. **P** toggles hold. The agricultural clock keeps running. |
| Switch control mode or camera | **1** selects manual and **2** selects auto. **M** also toggles modes. **V** switches between overview and tracking views. |
| Change agricultural speed | **5** detailed, **6** normal, **3** fast, **4** custom |

**First demonstration.** Press **G** from the starting charger. When the status says the site is in reach, press **Q** to scan, **I** to irrigate, wait for “water applied,” and press **Q** again to compare the moisture reading. Each dose uses 3 L from the onboard tank. Press **2** to resume the autonomous route. The rover retraces your off-aisle drive if needed. Press **1** to take over again, including during a tool action. After a mission ends, pressing **2** starts a fresh pass with the current crops and supplies.

Tools use the same stock limits, motion and agricultural effects in both modes. The operator journal `runs/<run>/operator.jsonl` records scans, tool outcomes, depot visits and mode changes. Manual interventions during a mission also appear in `events.csv`. For a statistically comparable water-savings figure, run the automated showcase or survey without manual treatments.

## Autonomous demo controls

Click the 3D viewport before using the keyboard. **P** holds or releases the rover while crops and weather continue advancing. **V** switches between the farm overview and a tracking camera. Keys **5**, **6**, **3** and **4** select detailed, normal, fast and custom agricultural time. Webots' own pause button freezes the whole simulation.

| Option | Behavior |
| --- | --- |
| `--mission full` | Cultivation, planting, irrigation, fertilization, pest treatment, mechanical weeding and harvesting |
| `--mission inspect` | Camera and soil survey with alerts and no interventions |
| `--mission irrigate` | Camera survey with moisture-triggered watering and verification |
| `--route showcase` | Eight stops, one in each bed |
| `--route survey` | Every managed sampling point in serpentine order across all eight beds |
| `--speed detailed`, `normal`, `fast`, `custom` | 60, 10, 2 or a configurable number of simulation seconds per farm day |
| `--manual` | Open the operator panel and start with the rover under keyboard or button control |
| `--batch` | Webots fast mode, console forwarding and automatic exit when the mission ends |
| `--reference` | A faster kinematic regression using synthetic optical patches for testing |

The default is the full showcase at detailed agricultural speed. Edit **config.json** for persistent defaults, custom day length, irrigation threshold, camera sampling, visual update cadence or shadows. For a slower GPU, set `shadows` to `false`. The camera activates during alignment and scanning, in manual mode, and while the close view is enabled.

```powershell
python start.py --mission full --route survey --speed detailed
python start.py --reference --mission irrigate --route survey --speed normal
python -m unittest discover -s tests -v
python experiments.py
```

## What to show in the viva

1. Start with the eight labeled beds, greenhouse, service yard and crossing cart. Use **V** to follow the rover.
2. At the nursery, watch the cultivator and seed dispenser work in sequence. At a dry site compare the before-and-after moisture readings in the event log.
3. Show the saved RGB image beside its scan record. The central scouting panel carries the health class. Smaller neighboring markers indicate weed or pest pressure. The classifier can abstain.
4. Hold the rover with **P**, then select **3**. Observe the agricultural day and weather advance. Select **5** and release the rover to resume the mission.
5. At mission end, show the collection and charging events, measured water use and uniform-watering baseline. Use the paired-season results for a seed-to-harvest comparison spanning many agricultural days.

## Reports and experiment data

Each run writes to a new timestamped folder under **runs/**. **events.csv** records scans, interventions, depot visits and obstacle stops. **summary.json** contains coverage, resource use, perception and navigation metrics. **plants.csv** contains the final state of all 144 planting positions. A physical Webots run also saves each inspected site's actual RGB frame and an overview image. **live.json** exposes the latest physical state while the controller runs.

See [verification results](docs/VERIFICATION.md) for the recorded runs and [model assumptions](docs/MODEL.md) for equations, sensor semantics and limits. The small supervised color classifier was calibrated for simulated scouting markers. It does not diagnose real crop disease.

## Project layout

| Location | Contents |
| --- | --- |
| worlds/, protos/, meshes/, textures/ | Ready-to-open 3D world, original rover PROTO, procedural crop meshes and local textures |
| controllers/field_rover/ | Webots device integration, physics control loop, tool animation and live field visualization |
| agri/ | Plant and soil dynamics, dual clocks, seven tool controllers, mission planner, perception and reporting |
| models/ | Calibrated color centroids, manual patch labels and original camera images |
| design/, build_world.py | Reproducible world, mesh and texture authoring |
| tests/, experiments.py | Regression scenarios and managed-versus-neglected seasonal experiment |
| evidence/ | Recorded mission reports, camera frames and seasonal measurements |

The project runs offline. Regenerating the visual assets or retraining the small optical classifier requires Pillow. Use `python -m pip install -r requirements-build.txt` in a development environment, then `python build_world.py` or `python -m design.train_vision`. Existing runtime assets are bundled.


## Team ownership

The implementation lives under `team/`. Each member folder has a `WORK.md` with responsibilities and a file list. Run the existing project launchers from this directory. The `agri` and `design` packages expose the member-owned modules under their existing import names. Worlds, generated assets, model data, tests and launch entry points are shared.
## Technologies & Tools

- Python
- Webots R2025a
- OpenCV
- PyTorch
- NumPy
- Pandas
- Tkinter
- Git & GitHub

## My Contributions

**Role: Webots Integration & Runtime Management**

- Integrated the agricultural rover with the Webots simulation environment.
- Worked on simulation startup, configuration and runtime management.
- Managed sensor and motor integration.
- Contributed to scene updates and mission execution.
- Worked on simulation settings and runtime outputs.


