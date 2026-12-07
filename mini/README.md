# Smart Mould Logger · Mini

The Mini uses a status LED, a single record/power button and built-in storage. Its battery temperature adapter is a second PCB.

[Compare the devices](../README.md#compare-the-devices) · [Enclosure and print files](enclosure/print/) · [PCB manufacturing files](pcb/manufacturing/) · [Firmware](firmware/)

## Parts to order

Quantities are for one Mini. For PCB assembly, use the Gerber and drill ZIP, bill of materials and component placements from the linked manufacturing folder.

| Quantity | Item |
| --- | --- |
| 1 each | Assembled four-layer, 1.6 mm Mini logger PCB (both sides populated) and assembled [battery temperature adapter](pcb/battery-adapter/manufacturing/). Submit each board’s own Gerbers, BOM and placements. Confirm the logger’s U7 storage part at component matching. |
| 1 set | Use the three matching STLs in the print folder. Print one tray, battery cover and lid in natural grey, unfilled MJF PA12 at 100% scale in millimetres. Ask the printer to clear the button slots and sensor vents. |
| 1 | BAK LP-402025-IS-3 protected 165 mAh three-wire pack, Farnell 2077885. |
| 1 set | Molex 51047-0300 three-way housing, 3 Molex 50133-8100 male contacts, 28 AWG harness leads, fine insulated adapter wire, insulation and strain relief. |
| As fitted | Non-compressive end spacer sized to the actual pack for vibration trials. |
| 1 | USB-C data cable. The logger includes its 512 MB storage on the assembled board. |

The [connector and harness notes](enclosure/assembly-notes.md#connector-and-harness) include supplier links and the connection table.

## Assembly

![Exploded Mini assembly showing the enclosure, electronics and battery](enclosure/images/exploded-assembly.png)

1. With the pack and USB disconnected, make the harness and wire the adapter using the connection table. Pack positive goes to logger J2-3, negative to J2-1 and the thermistor to adapter TP3. Connect TP2 to J2-1, TP4 to J2-2 and TP1 to the USB VBUS tap at C1 pad 1. Insulate the joints and strain-relieve the VBUS wire.
2. Verify continuity and polarity, then use a battery simulator and resistance box to check charge enable and suspension. Follow the [temperature verification procedure](enclosure/assembly-notes.md#temperature-control-and-verification), including open and shorted sensor tests, before connecting the live pack.
3. Trial-fit a dummy pack. Seat the adapter component-side up on its rails, place the connector beside it, then fit the separator and logger PCB. Close the snaps and check wire clearance, button return and board retention at the USB port.
4. Check the fit of the delivered pack and qualify the charge cut-offs and thermal lag in the closed enclosure. Closed-case charging remains a prototype function pending these pack-specific checks.

[Detailed enclosure and assembly notes](enclosure/assembly-notes.md)

## Flash the firmware

1. Connect the Mini to the computer with a USB-C data cable. Hold the record/power button for about three seconds to wake the logger, then release. Close any serial monitor and disconnect the viewer.
2. Open a PlatformIO terminal at the **repository root**. Use `pio device list` to identify the logger’s port. Replace `COM7` below with that port and run the command.

   ```sh
   pio run -d mini/firmware -e smartmould_mini -t upload --upload-port COM7
   ```

3. Wait for **SUCCESS** and let the logger restart. Open the shared viewer, connect and confirm the **Mini settings** heading. Follow the test run through to a downloaded CSV. [PlatformIO setup and bootloader recovery](../README.md#flash-the-firmware) · [Real-logger test run](../README.md#check-the-viewer-with-a-real-logger)
