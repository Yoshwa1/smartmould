# Smart Mould Logger

Record a mould’s motion, air temperature and humidity, then compare runs to see when vibration peaks and how quickly the air cools.

| Original | Compact | Mini |
|:---:|:---:|:---:|
| [![Original enclosure with an OLED window, record button and openings for probe terminals](docs/images/original.png)](original/) | [![Compact enclosure with an OLED window and integral record button](docs/images/compact.png)](compact/) | [![Mini enclosure with sensor vents and a single record and power button](docs/images/mini.png)](mini/) |

*Enclosures shown at the same scale.*

## Highlights

- **Original** accepts two temperature probes and a strain gauge for trials where you also need to measure the mould itself.
- **Compact** captures vibration at up to 500 Hz and pairs an OLED display with a removable memory card.
- **Mini** fits the same high-rate motion capture into a 52.47 mm-long case with a single button and built-in storage.

## Development status

☑ Complete · ☐ Pending. Each current design has build files ready for its first prototype. Testing tracks checks on physical hardware.

| Device | Design | Prototyping | Testing | Production |
| --- | --- | --- | --- | --- |
| [Original](original/README.md) | ☑ Build files ready | ☐ First build | ☐ Hardware tests | ☐ Release |
| [Compact](compact/README.md) | ☑ Build files ready | ☐ First build | ☐ Hardware tests | ☐ Release |
| [Mini](mini/README.md) | ☑ Build files ready | ☐ First build | ☐ Hardware tests | ☐ Release |

## Compare the devices

| Feature | [Original](original/README.md) | [Compact](compact/README.md) | [Mini](mini/README.md) |
| --- | --- | --- | --- |
| Dimensions (L × W × H) | 87.4 × 73.2 × 27.75 mm¹ | 71 × 43.6 × 26 mm | 52.47 × 24.00 × 16.82 mm |
| Display | OLED | OLED | Status LED |
| Motion sensor | 3-axis | 3-axis | 3-axis |
| Motion recording | Up to 500 Hz | Up to 500 Hz | Up to 500 Hz |
| Air temperature and humidity | Onboard | Onboard | Onboard |
| External temperature | 2 probes | None | None |
| Strain measurement | 1 external gauge | None | None |
| Recording storage | Removable microSD | Removable microSD | 512 MB built-in |
| Battery capacity | 560 mAh | 600 mAh | 165 mAh |
| Charging | USB-C | USB-C | USB-C |
| Controls | Power slider and record button | Power slider and record button | One button — tap to record or stop, hold for power |

¹ Original height includes the closed terminal levers. The lid sits 26.8 mm above the base underside.

## Try a recording

You can explore two shaker runs before building a logger. On Windows, with Python 3 installed and available as `python`, follow these steps.

1. [Download the project ZIP](https://github.com/Yoshwa1/smartmould/archive/refs/heads/main.zip) and extract it.
2. Open the `viewer` folder and double-click `start-viewer.cmd`. The viewer opens in your browser. Keep the command window open while you use it.
3. The same viewer works with Original, Compact and Mini. Under **Viewing**, select **Sample · Baseline shaker**, then **Sample · Stronger shaker** to see how the acceleration trace changes. To inspect a run from your device, choose **Open CSV files…**.

## Flash the firmware

1. Download and extract the project ZIP, or use your local checkout. Open a terminal in the folder containing this README. Use the PlatformIO terminal in VS Code or install [PlatformIO Core](https://docs.platformio.org/en/latest/core/installation/index.html).
2. Connect one logger using a USB-C **data** cable. Switch on the Original or Compact. On the Mini, hold the record/power button for about three seconds to wake it, then release. Disconnect the viewer and close any serial monitor so PlatformIO can open the port.
3. Run `pio device list` before and after connecting the logger. Identify the port that appears. Run the command for your model below, replacing the example `COM7` with that port. PlatformIO builds the firmware and uploads it over USB.

| Device | Upload command from the repository root |
| --- | --- |
| Original | `pio run -d original/firmware -e mould_logger_revb -t upload --upload-port COM7` |
| Compact | `pio run -d compact/firmware -e mould_logger_compact -t upload --upload-port COM7` |
| Mini | `pio run -d mini/firmware -e smartmould_mini -t upload --upload-port COM7` |

Wait for PlatformIO to finish the upload and report **SUCCESS**. Let the logger restart, then run `pio device list` again if its port has changed. To check the build on its own, omit `-t upload --upload-port COM7`. [PlatformIO command reference](https://docs.platformio.org/en/latest/core/userguide/cmd_run.html)

**If the uploader cannot connect:** Check the data cable, power and port first. For manual bootloader entry on Original or Compact, hold the PCB’s **BOOT (SW3)** button, press and release **RESET (SW4)**, then release **BOOT**. Mini uses paired service contacts at SW3 and SW4. With access to the board, bridge the two SW3 contacts, momentarily bridge and release the two SW4 contacts, then release SW3. List the ports again and retry the upload. If the board stays in the bootloader after uploading, reset or power-cycle it.

## Check the viewer with a real logger

Use a FAT32 microSD card with free space in Original or Compact. Mini records to its built-in storage. This first run takes about 15 seconds and gives you a movement you can recognise in the downloaded file.

1. **Connect.** On Windows with Python 3 available as `python`, double-click [start-viewer.cmd](viewer/start-viewer.cmd). Keep its window open and use the local address it prints in desktop Chrome or Edge. Select **Connect USB** and choose the logger’s port. To test Bluetooth instead, select **Connect Bluetooth** and choose **Smart Mould**.
2. **Change the settings.** Open **Settings** and check that the heading matches the device in your hand. Note its current settings so you can restore them afterwards. Choose **Continuous start / stop**, **20 Hz** for acceleration and **2 Hz** for temperature and humidity. Select **Save to logger** and wait for **Settings match the logger.** Disconnect and reconnect, then confirm that the same model and values appear.
3. **Record a recognisable movement.** Open **Viewer**, choose **Live readings** under **Viewing**, and select **Start recording**. Note the run number. Leave the logger flat for five seconds, turn it onto one side for five seconds, then lay it flat again. Select **Stop** and wait for **Ready to record**.
4. **Download that run.** Under **On the logger**, select the run number you noted. Use **Refresh** if needed. Select **View recording** and wait for the transfer to finish. Then select **Export run … CSV** and save the file.
5. **Verify the saved file.** Disconnect the logger. Select **Open CSV files…** and reopen the downloaded CSV. The acceleration plot should show the two changes in orientation, with a steady interval between them. Air temperature and humidity should update more slowly. In the CSV, `elapsed_ms` is time from the start of the run and the `sensor` column separates motion and air samples. Reconnect to restore your previous settings if needed.

**First use of a blank Mini:** If a newly assembled Mini reports that internal storage is unavailable, disconnect the viewer. For a **known blank chip only**, open a USB serial terminal at 115200 baud, send `INITIALIZE BLANK STORAGE` followed by a newline, and wait for `OK Storage initialized`. This operation can format the chip and erase existing runs. Close the terminal before reconnecting the viewer.

## Build a device

Choose a guide for a one-device order list, assembly sequence and firmware upload command.

[Original build guide](original/README.md) · [Compact build guide](compact/README.md) · [Mini build guide](mini/README.md)

Project by [Josh Ryley](https://github.com/Yoshwa1).
