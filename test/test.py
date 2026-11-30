# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_counter(dut):
    dut.clk.value = 0
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    async def cycle(expected):
        await Timer(5, unit="us")
        dut.clk.value = 1
        await Timer(5, unit="us")
        actual = int(dut.uo_out.value)
        assert actual == expected, f"Expected count {expected}, got {actual}"
        dut.clk.value = 0

    await cycle(0)
    dut.rst_n.value = 1
    await cycle(0)

    dut.ui_in.value = 1
    await cycle(1)
    await cycle(2)

    # Other input bits do not enable the counter.
    dut.ui_in.value = 0xFE
    await cycle(2)
    await cycle(2)

    dut.ui_in.value = 1
    for expected in range(3, 256):
        await cycle(expected)
    await cycle(0)
    await cycle(1)

    # Reset takes priority over enable and clears the count without a clock edge.
    await Timer(1, unit="us")
    dut.rst_n.value = 0
    await Timer(1, unit="us")
    assert int(dut.uo_out.value) == 0, "Reset did not clear the count between edges"
    await cycle(0)
    dut.rst_n.value = 1
    await cycle(1)
