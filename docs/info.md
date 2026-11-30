<!---

This file is used to generate your project datasheet. Please fill in the information below and delete any unused
sections.

You can also include images in this folder and reference them in the markdown. Each image must be less than
512 kb in size, and the combined size of all images must be less than 1 MB.
-->

## How it works

An 8-bit counter. While `enable` (`ui[0]`) is high, the count on `uo[7:0]` (COUNT0 to COUNT7, COUNT0 the least significant bit) advances by one on every rising clock edge and wraps from 255 to 0; while it is low, the count holds. Reset clears it to 0.

The design also carries silicon art: a cover cell on Metal4 with no connections, placed over the free space by TapeLoop's /chip-art.

## How to test

Set a slow clock (for example 1 Hz), hold reset low through a rising edge, then release it: the output LEDs show 0. Set `ui[0]` high and the LEDs count up in binary, once per clock; set it low and they hold.

## External hardware

None. Use the demo board's input switches and output LEDs.
