# Mini with the BAK 165 mAh pack

From the [print folder](print), order one each of Tray.stl, Battery-cover.stl and Lid.stl in unfilled MJF PA12, natural grey finish. Specify millimetres and 100% scale. Use the Mini B logger PCB and the [temperature adapter](../pcb/battery-adapter/SmartMould-Battery-Adapter.kicad_pro).

Use all three STLs from the same revision. The lid roof, battery-cover plate, tray floor and long sidewalls are 1.20 mm nominal. The four end snaps have 1.10 mm tongues and latch through windows in the tray. Clean the 0.60 mm record-button slots and sensor openings after printing. Check button return, snap engagement, cable insertion and pouch clearance on the first print.

| Dimension | Revised Mini | A2 limit | Clearance to A2 limit |
| --- | ---: | ---: | ---: |
| Length | 52.47 mm | 52.6 mm | 0.13 mm |
| Width | 24.00 mm | 21.5 mm | −2.50 mm |
| Height | 16.82 mm | 15.5 mm | −1.32 mm |

The 21.60 mm internal width allows 0.30 mm per side for a 21 mm-wide pack. The 4.75 mm floor-to-cover gap leaves 0.45 mm above the 4.30 mm pack envelope. The PCB sits 2.00 mm above the cover plate. Verify wrapped pack dimensions, expansion allowance and lead routing with a physical sample. Use a non-compressive end spacer sized to the actual pack for vibration trials.

## Connector and harness

Order the BAK LP-402025-IS-3 (Farnell 2077885), one Molex PicoBlade 51047-0300 wire-to-wire housing (Farnell 2112415), and three Molex 50133-8100 male contacts for 28 AWG leads. The inline connector lets the battery be replaced with its factory wires intact. The distributor identifies the pack connector as 51021-3. The supplier assembly drawing labels the housing 51201-3P. Verify keying, pitch and polarity on the delivered pack before energising. Wire by the mating contact on the pack side: the two mating faces are mirror images. [Battery and drawing](https://uk.farnell.com/bak-technology/lp-402025-is-3/battery-li-po-165mah-3-7v/dp/2077885) · [PicoBlade housing](https://uk.farnell.com/molex/51047-0300/conn-housing-plug-3pos-1-25mm/dp/2112415)

| Connection | Destination |
|---|---|
| Contact mating to pack red, positive | Logger J2 pad 3, BAT_1S |
| Contact mating to pack black, negative | Logger J2 pad 1, GND |
| Contact mating to pack yellow, NTC | Adapter TP3, SENSOR |
| Adapter TP2, GND | Logger J2 pad 1 |
| Adapter TP4, CHARGER_TS | Logger J2 pad 2 (U1 pin 1) |
| Adapter TP1, USB VBUS | Logger C1 pad 1 on the underside, via an insulated fine-wire connection with strain relief |

The adapter carries only the sensing and charger-control signals. Pack current flows through the direct red and black leads. Keep the adapter ground and the battery negative joined at J2. Insulate the exposed splices, pad joints and cable tap.

## Temperature control and verification

The USB-powered TLV7042DGKR reads the pack NTC against the adapter's 10.0 kΩ resistor. Both comparator outputs must release the MOSFET gate before it connects the charger's TS input to a valid 10 kΩ termination. A hot, cold, open or shorted sensor removes that termination. Losing USB power to the adapter also releases TS. This operates with the logger switched off. The factory protection module stays in the pack. The logger's BQ24074 supplies 4.2 V nominal and approximately 100 mA. With a 1% 8.87 kΩ setting resistor and TI's maximum programming factor the calculated upper current is 111.1 mA, below BAK's 155 mA maximum. BAK specifies 310 mA continuous discharge. Measure the logger supply transients and battery voltage at the end of a run. [BAK specification](https://www.farnell.com/datasheets/1666646.pdf) · [TI charger](https://www.ti.com/lit/ds/symlink/bq24074.pdf) · [TI comparator](https://www.ti.com/lit/ds/symlink/tlv7042.pdf)

The nominal window is 5.97–20.12 kΩ. For an illustrative 10 kΩ, B3380 thermistor, that corresponds to approximately 39 °C and 8 °C. BAK specifies 10 kΩ at 25 °C but the available pack specification lacks the full resistance-temperature curve. **Closed-case charging is a prototype function pending pack-specific thermal qualification.** Obtain the resistance curve or characterise the actual sensor and confirm tolerances and thermal lag against BAK's 0–45 °C cell limits.

1. With power disconnected verify continuity, harness polarity, and approximately 10 kΩ from yellow to black at 25 °C. Check that the yellow lead reaches TP3 and the switched output reaches J2-2.
2. Before connecting a live pack, use a battery simulator and resistance box. Verify positive charge current at 10 kΩ and suspended charge at 4.7 kΩ, 22 kΩ, open circuit and short circuit, with the logger on and off. Remove TP1 power while USB remains present and confirm suspension. Sweep through the trip points in both directions. Measure battery current directly because the charger status pin can stay asserted during temperature suspension.
3. Trial-fit using a dummy pack. Place the adapter component side up on its two rails, with its USB-side wiring directed to the notch. Lay the mated connector beside the adapter and guide the factory leads between the cell stops. Place the separator on its shoulders, seat the logger board, and close the snaps. Inspect lead bends, insulation, pad clearance and button travel. CAD includes a connector clearance block and populated adapter envelope. Cable dressing, fit of the production connector, snap deflection and pouch retention require physical checks.
4. Verify cut-off and recovery with the pack at controlled temperatures, an independent cell-surface probe and the enclosure closed. Measure worst-case temperature with USB present and during recording. Confirm charge termination, timer behaviour, and no charging outside the pack limits before normal use.
