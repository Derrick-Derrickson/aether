=======
 Aether
=======

-----------------------
 Schematic Style Guide
-----------------------

:Version: 1.0
:Author: Tom Merry
:Date: |date|
:Copyright: |copy| Tom Merry 2026

.. |date| date:: %d %B %Y
.. |copy| unicode:: U+00A9
.. |---| unicode:: U+2014

.. epigraph::

   *“A schematic style guide for modern electronics designs”*

.. footer:: |copy| Tom Merry 2026 |---| Aether Schematic Style Guide

.. contents:: Contents
   :depth: 3

.. sectnum::
   :depth: 4


Introduction
============

Motivation
----------

As electronic designs become more and more complex, there has never been a
greater need for clarity in schematics. Modern electrical and electronic
engineering courses, even those with a strong practical focus, neglect the
generation of clear schematics. Graduates coming out of these courses are often
asked early in their careers to develop schematics, yet little guidance is
provided.

This guide seeks to change that. Additionally, this guide can be used to unify
style in larger electronics teams. For those who prefer different styles, this
guide should give points to consider when implementing alternatives.

Example schematics from real projects are collected at the end of this guide,
in `Examples`_.

.. agent-start

Core Principles
---------------

The following principles are core to the philosophy of this style guide. If
nothing else, considering these as often as possible will greatly improve a
schematic.

Glance Value
~~~~~~~~~~~~

A term coined by the gaming world to describe the importance of instantly
recognising a character during chaotic gameplay. The same principle should be
applied to schematic design. A person skilled in the art of electronic design
should not be straining or struggling to figure out your design intent.
Consistency across symbols and structures greatly assists with this.

Reviewers will be able to spend more of their limited time assessing *if* a
circuit works, rather than *what* a circuit does.

Compartmentalisation
~~~~~~~~~~~~~~~~~~~~

By splitting a design up into discrete blocks, those looking at the design can
isolate their view and attention. Compartments enable easy reuse of useful
blocks. Labels allow people to find critical circuits quickly.

.. _flow principle:

Flow
~~~~

Schematics should read like a document or code. Signals should flow from left
to right, with power flowing from top to bottom. Signals that don't follow this
are hard for a reader to follow, which hurts glance value.

Audience Awareness
~~~~~~~~~~~~~~~~~~

Electronics engineers are the bridge between the digital and physical world.
Software engineers rely on schematics for a clear indication of how to control
a device. Mechanical engineers interface actuators and sensors with a PCB. This
triple dependency means a schematic is the core of most products.

When designing a schematic, consider who will be reading it. Software
engineers, mechanical engineers, reviewers, stakeholders, holders of the purse
strings: all these roles will interact with the schematic.

It's Art
~~~~~~~~

While this guide could be followed to the letter, the intention is to get the
designer thinking about the above principles. Schematics are an art; there is
no right way, but there is absolutely a wrong way (as shown in the
`Bad Examples`_ section).

If the layout of a circuit goes against this guide, but conveys the intention
and operation perfectly, it is by definition compliant with this guide. The
`Deviations That Help`_ section covers the most common cases.


Colours
=======

The following table shows the hex codes recommended for use in a schematic.
These are a recommendation, not a requirement.

.. list-table:: Core colours
   :header-rows: 1
   :widths: 40 20

   * - Element
     - Hex Colour
   * - Wire
     - ``#0000B0``
   * - Passive
     - ``#0000FF``
   * - IC Body
     - ``#FEFECE``
   * - IC Outline and Pins
     - ``#831100``
   * - Title Text
     - ``#0000FF``
   * - Design Notes
     - ``#00A000``
   * - Layout Notes
     - ``#D00000``

The following supporting colours complete the palette. They make a sheet read
the same from project to project:

.. list-table:: Supporting colours
   :header-rows: 1
   :widths: 40 20

   * - Element
     - Hex Colour
   * - Net Labels and Power Ports
     - ``#800000``
   * - Port Fill
     - ``#FFFF80``
   * - Sheet Symbol Fill
     - ``#80FF80``
   * - Compartment Lines
     - ``#0000B0``
   * - Sheet Background
     - ``#FFFCF8``

.. figure:: images/palette.svg
   :alt: Swatches of every recommended colour with its hex code.
   :width: 420px

   The full palette.

A few rules make colour useful rather than decorative:

* **Colour carries meaning.** Green text is a design note and red text is a
  layout note. Don't use either colour for anything else, or readers stop
  trusting it.
* **Don't rely on colour alone.** Schematics get printed in greyscale and read
  by colour-blind engineers. Every distinction that matters (a net name, a port
  direction, a polarity) must also be visible in shape or text.
* **The background is off-white, not white.** ``#FFFCF8`` is easier on the
  eyes during long reviews, and pale fills such as the IC body still show
  against it.
* **One palette per project.** If a library part arrives in different colours,
  fix the part, not the sheet.


Symbols
=======

Passives
--------

Passives need to be small, recognisable and consistent. Using different symbols
for the same type of passive, apart from important functional differences, is
strongly discouraged.

For every passive, put the designator above (or to the right of) the symbol and
the value directly below it, both horizontal. Add a third line for the rating
that matters most for that part: voltage for capacitors, current for inductors
and ferrite beads, and tolerance or power for resistors.

Resistors
~~~~~~~~~

Resistors should follow the IPC resistor style. The zig-zag style of resistor
used by IEEE can, at a glance, be mistaken for an inductor. Although this sounds
strange, if all resistors are blocks, inductors are very obviously different.

.. figure:: images/sym_resistor.svg
   :alt: IPC box resistor, IEEE zig-zag resistor and an inductor side by side.
   :width: 640px

   The IPC block (left) cannot be confused with an inductor (right).

Resistance should be quoted with an SI prefix following the resistance
(``10k``, ``4.7k``, ``1M``). If a resistance does not conventionally have a
prefix, ``R`` should be used instead to indicate ohms (``590R``, ``100R``,
``0R``). Pick one style for decimals, either ``4.7k`` or the RKM form ``4k7``,
and use it throughout a project.

Note the resistor size shown within the part in the figure above. This is
optional, but can be useful when cross-probing a schematic or reviewing the
part for thermal dissipation capacity. When tolerance or power rating is not
the project default, show it, as with a ``15k 0.1%`` feedback resistor or a
``0.5R 1W 2512`` current-sense resistor.

Capacitors
~~~~~~~~~~

Capacitors should be two simple lines, with the exception of polar capacitors,
which should follow the IEEE style of a curved negative plate. This visual
distinction is obvious and cannot merge into other elements and text. The
plus-sign style should be avoided, as the sign can be confused with text, or
missed at a glance.

.. figure:: images/sym_capacitors.svg
   :alt: A non-polarised capacitor and a polarised capacitor whose curved negative plate bows toward the flat positive plate.
   :width: 420px

   Non-polarised and polarised capacitors.

Always show the voltage rating beneath the value. Derating is one of the most
common review findings, and a reviewer should not need the BOM to check it. Show
the dielectric (``X7R``, ``C0G``) when it matters, such as for timing, filtering
and anything near its rated voltage.

Inductors
~~~~~~~~~

Inductors should be four simple half circles. Along with the inductance, list
whichever is lower: the saturation current around the target frequency, or the
maximum DC current allowed by thermal considerations. A dot can be used if the
polarity of the inductor is important; use the part's datasheet to decide which
pin gets the dot.

.. figure:: images/sym_inductor.svg
   :alt: Inductor symbol with polarity dot, labelled L1 4.7uH 3.2A.
   :width: 260px

   An inductor with a polarity dot and current rating.

Ferrite beads
~~~~~~~~~~~~~

Ferrite beads are **not** inductors. Do not use the inductor symbol for a
ferrite bead. The material used in ferrite beads absorbs RF energy, which means
that at frequency they have both a reactive and a resistive component, while
remaining transparent to DC current.

Ferrite bead symbols should list both a maximum current and an impedance at a
frequency, as specified by the component datasheet.

.. figure:: images/sym_ferrite.svg
   :alt: Ferrite bead drawn as a slanted block, labelled FB1 600R at 100MHz 2A.
   :width: 260px

   A ferrite bead. The slanted block is distinct from both the resistor and
   the inductor.

Basic ICs
---------

Every IC symbol, from a single gate to a microcontroller, follows the same
rules:

* A rectangular body in the IC body colour, with a border in the outline
  colour.
* **Power pins on top, ground pins on the bottom**, so that power ports point
  the right way without bending wires (see `Power nets`_).
* **Inputs on the left, outputs on the right.** Group pins by function, never
  by pin number.
* Pin *names* inside the body, pin *numbers* outside on the pin.
* Designator above the top-left corner, part number or function below the
  bottom-left corner.
* Active-low pins carry an overbar or an ``n`` prefix that matches the net name
  (``nRESET`` on pin ``nRESET``).
* Unused pins get a no-connect marker wherever the tool supports one, so the
  reader knows they were left open on purpose.

Logic ICs
~~~~~~~~~

Draw logic as functional blocks, not as packages. For multi-gate packages
(a quad NAND, a hex inverter), use a separate part per gate plus one part for
the power pins, and place each gate where its signal flows. The power part sits
with the decoupling for that IC.

For translators, buffers and other ICs with two sides, keep each supply above
the side it powers, each with its own decoupling directly above it. Controls
such as output enable come in from the side, and ground sits at the bottom.

.. figure:: images/fig_level_translator.svg
   :alt: Four-bit level translator with VCCA and VCCB on top, each with its own decoupling capacitor, A pins on the left, B pins on the right, output enable on the left and ground at the bottom.
   :width: 520px

   A four-bit level translator. The A side faces the 1.8V logic on the left
   and the B side faces the 3.3V logic on the right.

Op Amps
~~~~~~~

Use the triangle. Signals enter on the left and leave from the point. Supply
pins go on the top and bottom of the triangle, with local decoupling on the
positive supply, or in a separate power part for dual and quad packages.

Pick one convention for the inputs, such as non-inverting on top, and only
break it when flipping removes a crossing. Keep feedback networks tight around
the amplifier, so the loop is visible as a loop.

.. figure:: images/fig_opamp.svg
   :alt: Non-inverting amplifier with the input on the left, output on the right, supply and decoupling on top, and the feedback resistors in a loop below.
   :width: 460px

   A non-inverting amplifier. The input enters on the left, the output leaves
   on the right, and the feedback network sits in a tight loop below.

Regulators and Converters
~~~~~~~~~~~~~~~~~~~~~~~~~

Regulators are the clearest place to apply `flow <flow section_>`_. Draw the
chain in the order energy moves through it:

#. Input power port, top left.
#. Input bulk and decoupling capacitors.
#. The regulator IC, with ``VIN`` on the left and ``VOUT`` or ``SW`` on the
   right.
#. For switchers, the inductor and bootstrap capacitor.
#. The feedback divider, immediately beside the ``FB`` pin.
#. Output capacitors.
#. Output power port, top right.

Status and control signals (``EN``, ``PG``, ``SS``) enter or leave on the left
as ports. Put the output voltage calculation in a design note next to the
divider.

.. figure:: images/fig_buck.svg
   :alt: Buck converter laid out from the 12V input and capacitors through the IC, inductor and feedback divider to output capacitors and the 3V3 output, with green and red notes below.
   :width: 100%

   A buck converter drawn in energy order. ``12V`` enters on the left and
   ``3V3`` leaves on the right, enable and power-good are ports, and the notes
   sit beside the parts they describe.

The Rest
~~~~~~~~

Everything else follows the same pattern of function first and package second:

* **Transistors.** Show the designator and part number, and for power devices
  the key rating (``MOSFET 150A``). Gate resistors and pull-downs sit directly
  on the gate.
* **Diodes.** Show the rating that matters: forward current for rectifiers
  (``5A``), standoff voltage and peak current for TVS diodes
  (``TVS 13V 233A``).
* **LEDs.** Show the colour. For RGB packages, colour the individual LED
  symbols to match. It is an instant read.
* **Crystals and oscillators.** Show frequency and load capacitance
  (``16MHz 9pF``) so the load capacitors can be checked.
* **Connectors.** Order pins numerically on the symbol, and show the
  manufacturer part number below the symbol. See
  `Footprint-like symbols`_.

Complex ICs
-----------

Large ICs (MCUs, FPGAs, PHYs, SoCs) should be split into multiple parts of one
symbol. A useful split is:

* **Power part:** every supply and ground pin, placed with its decoupling,
  usually in its own compartment or sheet.
* **Configuration part:** boot, mode, JTAG, clock and reset pins.
* **Function parts:** one per peripheral group or IO bank.

.. figure:: images/fig_complex_split.svg
   :alt: One microcontroller split into three parts: configuration with JTAG, reset and boot pins; power with supply and ground pins; and an IO part with port pins.
   :width: 100%

   One MCU split into configuration, power and IO parts.

Single Sided
~~~~~~~~~~~~

A single-sided symbol puts all signal pins on one side, usually the right. It
suits ICs whose pins are general purpose and go everywhere, such as MCU ports
and FPGA IO banks. The pins are ordered by port (``PA0`` to ``PA15``, then
``PB0`` onwards), and every net leaves in one neat column of labels that can
be scanned top to bottom.

.. figure:: images/fig_single_sided.svg
   :alt: MCU port part with ten pins on the right in port order, each with a net label or a no-connect marker.
   :width: 380px

   An MCU port part. Every pin is on the right in port order, with net labels
   in one column and no-connect markers on unused pins.

Dual Sided
~~~~~~~~~~

A dual-sided symbol puts inputs on the left and outputs on the right. It suits
ICs that sit *between* two things, such as PHYs, codecs, drivers and bridges.
Arrange the pins so the IC reads as a translation from one side to the other.

.. figure:: images/fig_dual_sided.svg
   :alt: USB to UART bridge with USB pins on the left and UART pins on the right, supply on top and ground at the bottom.
   :width: 520px

   A USB-to-UART bridge. The USB side enters from the left and the UART side
   leaves to the right. The UART nets are named from the MCU's side, so the
   bridge's ``TXD`` drives ``MCU-UART-RX``.


Designators
===========

A designator tells the reader what kind of part they are looking at before
they read anything else. Use the same prefixes on every project.

.. list-table:: Designator prefixes
   :header-rows: 1
   :widths: 12 50

   * - Prefix
     - Part
   * - ``U``
     - Integrated circuits, including regulators and current sensors
   * - ``M``
     - Modules (radio modules, SoMs, power modules)
   * - ``R``
     - Resistors
   * - ``TH``
     - Thermistors
   * - ``C``
     - Capacitors
   * - ``L``
     - Inductors
   * - ``FB``
     - Ferrite beads
   * - ``F``
     - Fuses and fuse holders
   * - ``D``
     - Diodes, including TVS and Schottky
   * - ``LD``
     - LEDs
   * - ``Q``
     - Transistors and MOSFETs
   * - ``Y``
     - Crystals and oscillators
   * - ``CN``
     - Connectors that mate with a cable or another board
   * - ``P``
     - Pin headers, including programming and debug headers
   * - ``J``
     - Jumpers and solder links
   * - ``SW``
     - Switches and buttons
   * - ``B``
     - Buzzers and speakers
   * - ``TP``
     - Test points
   * - ``FD``
     - Fiducials
   * - ``MH``
     - Mounting holes

A few rules keep designators useful:

* **Annotate in reading order.** Number parts sheet by sheet, top to bottom and
  left to right, so ``R12`` is near ``R11`` on the sheet and on the board.
* **Suffix repeated channels.** Parts in multi-channel sheets take a channel
  suffix (``R16A``, ``R16B``), so both copies of a circuit share numbers.
* **Never reuse a designator.** If a part is deleted, its designator stays
  retired for that design.
* **Freeze after release.** Once boards are built, don't re-annotate.
  Assembly drawings, rework notes and test reports all refer to designators.
  New parts get the next free number.


Nets and Ports
==============

Net naming
----------

Name every net that leaves a compartment, and every net that someone will want
to probe or ask about. Unnamed nets get tool-generated names (``NetR1_2``) that
change when the design changes and mean nothing to anyone else.

* **Upper case, hyphen separated.** ``BAT-SENSE-EN``, ``MCU-UART-TX``,
  ``LED-OE-3``.
* **General to specific.** Start with the block or interface and end with the
  detail, so related nets sort together in net lists: ``SD-CLK``, ``SD-CMD``,
  ``SD-D0``.
* **Active-low signals take a lowercase n prefix,** such as ``nPHYRST``,
  ``nINIT`` and ``nPROG``. An ``-NEN`` suffix (``LD1-NEN``) also works; pick
  one per project.
* **Short.** Keep names short enough that labels fit beside the pin without
  overlapping anything (see `Overlapping text`_).
* **No pin numbers or designators.** ``U4-PIN12`` describes where a net is,
  not what it does, and goes stale with the first re-annotation.

Use the same name in firmware, test procedures and the schematic. A software
engineer searching the schematic for the signal in their code should find it.

Power nets
----------

Name rails by voltage, using ``V`` as the decimal point: ``3V3``, ``1V8``,
``1V``, ``5V``, ``18V``. Rails that are not fixed voltages, or that share a
voltage, are named by role: ``VBAT``, ``V-RAW``, ``V-SUP``, ``5V-SYS``,
``3V3-PHY``.

Call the ground ``0V`` rather than ``GND``. It says exactly what the net is,
and it avoids the ``GND``/``AGND``/``DGND``/``PGND`` muddle. If a design truly
has separate returns, name them by role (``0V-ANALOGUE``, ``0V-POWER``) and
note where they join.

Negative rails are named the same way with a leading minus: ``-12V``, ``-5V``,
``-3V3``. If a tool or firmware can't handle a leading minus, use ``N``
instead (``N12V``) and use it throughout the project.

Power ports must point in the direction of their voltage:

* Positive rails use a T-bar pointing **up**.
* ``0V`` uses an open triangle pointing **down**.
* Negative rails use a T-bar pointing **down**, because they sit below ``0V``.
* Never flip a port to save a wire bend. Move the part instead.

Order rails by voltage down the sheet: the most positive at the top, ``0V``
below it, and negative rails at the bottom.

.. figure:: images/fig_power_ports.svg
   :alt: Positive rail port pointing up, 0V triangle pointing down and negative rail port pointing down, beside a dual-supply op amp with 12V on top, minus 12V at the bottom, and decoupling stacked through 0V.
   :width: 600px

   Positive rails point up; ``0V`` and negative rails point down. The op amp's
   decoupling is stacked from ``12V`` through ``0V`` to ``-12V`` (see
   `Bipolar stacks`_).

Every rail should be easy to trace back to its source. Place the rail's power
port at the output of the regulator that creates it, and keep that regulator
on a sheet or compartment named for power.

Ambiguous direction signals
---------------------------

Some signals don't have an obvious direction, and their names often lie from
one end:

* **UART.** ``TX`` at the MCU is ``RX`` at the device. Name the net from the
  controlling device (``MCU-UART-TX`` is data leaving the MCU), and note the
  connector's pin function separately if it differs.
* **SPI.** Use ``MOSI``/``MISO`` (or ``COPI``/``CIPO``) rather than
  ``SDI``/``SDO``, which flip meaning at each end.
* **I2C, 1-Wire, GPIO between peers.** These are genuinely bidirectional. Use
  the bidirectional port shape so the symbol says so.

When in doubt, put a short design note at the connector, such as "pin 3: data
from host". This is cheaper than a debug session.

Buses
-----

A bus groups a set of signals that are the same function repeated. Name it
``NAME[0..N]`` and name its members ``NAME0`` to ``NAMEN``, without a
separator before the index. Draw the bus as a thick line, and break members
out with bus entries close to where they are used.

.. figure:: images/fig_bus.svg
   :alt: Eight-bit data bus between an MCU and an SRAM, drawn as a thick line with bus entries and members DATA0 to DATA7.
   :width: 560px

   An 8-bit data bus between an MCU and an SRAM. Members are named ``DATA0``
   to ``DATA7`` and break out through bus entries.

Only bus signals that genuinely belong together, such as data lines, address
lines or a bank of identical channels. A bus of unrelated signals hides what is
in it; use a `harness <Harnesses_>`_ for a defined interface instead.

Differential Pairs
------------------

Name the two halves of a pair with ``-P`` and ``-N`` suffixes (``ADC-CLK-P``,
``ADC-CLK-N``). Keep the pair together on the sheet: adjacent pins, parallel
wires, and the termination drawn right where the pair meets the receiver. Most
tools can also tag pairs for layout (Altium's differential pair directive, for
example). Use it, so impedance and length rules follow the pair automatically.

.. figure:: images/fig_diff_pair.svg
   :alt: LVDS clock pair from an FPGA to an ADC, running in parallel, with a 100 ohm termination resistor across the pair at the ADC and differential pair directive markers.
   :width: 560px

   An LVDS clock from an FPGA to an ADC. The pair runs together, the ``100R``
   termination sits at the receiver, and the ``DP`` markers are differential
   pair directives for layout.

IC pin names may use ``+``/``-`` or ``P``/``N`` (``CLK+``, ``IO_L1P``). That is
fine; the *net* names should still follow the project convention.

Harnesses
---------

A harness bundles a defined interface (signals with different names but one
purpose, such as RGMII, JTAG or a debug header) into a single connection
between sheets.

Use a harness when:

* the interface is standard, or defined once and repeated (for example, one
  RGMII link per PHY);
* the signals always travel together.

Name the harness after the interface and instance (``RGMII-PHY0``). Define its
members in one place, and never use a harness to hide a collection of unrelated
signals. If readers need to see individual signals at the top level, wire the
sheet entries individually instead, grouped by interface (see
`Hierarchical Design`_).

Ports
-----

Ports carry nets between sheets and out of compartments. Use them in
preference to net labels for anything that crosses a sheet boundary, so that
connectivity is explicit and the hierarchy can check it.

* The port shape shows direction: pointing into the circuit for inputs,
  pointing away for outputs, and pointed at both ends for bidirectional.
* Ports sit at the edge of the circuit they serve: inputs on the left, outputs
  on the right.
* The port name is the net name.
* Use global labels only for power.

.. figure:: images/fig_ports.svg
   :alt: A motor drive block with two input ports on the left, an output port and a bidirectional port on the right.
   :width: 560px

   Inputs on the left point into the circuit; the output and bidirectional
   ports on the right show their direction by shape.


.. _flow section:

Flow
====

.. agent-end

`Flow <flow principle_>`_ is the single most effective principle in this
guide. A sheet that flows can be followed with a finger; a sheet that doesn't
has to be decoded.

.. agent-start

.. figure:: images/flow.svg
   :alt: Diagram of a circuit block with inputs entering from the left, outputs leaving right, power entering from the top and 0V leaving from the bottom.
   :width: 480px

   The two axes of flow.

Within a sheet:

* Put connectors and other inputs on the left, and actuators, indicators and
  outputs on the right. A connector that is both, such as a programming header,
  goes where most of its signals are used.
* Power enters from the top and returns from the bottom of every circuit. Stack
  decoupling capacitors vertically between the rail and ``0V``.
* Keep feedback loops short and local, so a backwards wire is clearly a loop
  and not a stray signal.
* Keep all text horizontal, including on rotated parts (see
  `Overlapping text`_).

Across sheets, order them in the direction the energy and data move. Put the top
sheet first, then power, then the core (MCU or FPGA), then peripherals and
connectors.


Compartments
============

Divide every busy sheet into compartments, each holding one function. Draw
them with **single thick solid lines** in the compartment line colour, running
from the sheet border to the sheet border or to another dividing line. Each
compartment gets a large all-caps title in its top-left corner, in the title
text colour.

Don't draw a separate box around each compartment. Neighbouring boxes put two
lines on every shared edge, leave uneven gaps between them, and make the sheet
look like a set of nested blocks. Where dividing lines meet, use T junctions
rather than crossing them, just as with wires.

.. figure:: images/fig_compartments.svg
   :alt: Two sheets: one with a separate box per compartment, giving double lines and gaps; one divided by single thick lines meeting at T junctions.
   :width: 100%

   Boxes double up every shared edge (left). Single lines divide the sheet
   cleanly (right).

* **One function per compartment.** Closely related functions can share one,
  as in ``CONNECTORS AND RS485``, but if the title needs more than one "and",
  split it.
* **Size compartments to their content.** The dividing lines should follow the
  circuit, not the other way round.
* **Connect compartments with net labels or ports, not wires.** A wire crossing
  a dividing line undoes the separation.
* **Use dashed lines for sub-groups** within a compartment, such as a
  thermistor circuit inside a motor drive block or the two halves of a
  mirrored driver bank.
* **Name compartments the way the team talks.** If firmware calls it the "load
  cell", don't title it ``STRAIN GAUGE FRONT END``.

Sheets and title blocks
-----------------------

The sheet itself is a compartment. Its main heading, the title block ``TITLE``
field and the sheet symbol that references it should all carry the same name,
so a reader always knows which page they are on.

.. figure:: images/fig_title_block.svg
   :alt: Title block with title, project, drawn by, checked by, revision, sheet number, date, file name, logo and copyright line.
   :width: 520px

   A title block with every field a reader needs.

A title block should hold:

* **Title** (matching the sheet heading) and **project**;
* **Drawn by** and **checked by**;
* **Revision** and **sheet** number, as "3 of 8";
* **Date**, written ``2026-11-03`` so it can't be misread in any country;
* **File name**, so a printed sheet can be traced to its source;
* a **logo** and **copyright** line.

Fill every field on every sheet. Printed sheets get separated, and the title
block is how they find their way back.


Notes and Comments
==================

Notes turn a drawing into a design. Two kinds are used, distinguished only by
colour:

* **Design notes** (green ``#00A000``) explain *why*: the calculation behind a
  divider, why a part was chosen, what a strap option selects, what an LED
  colour means, and what to populate for each variant.
* **Layout notes** (red ``#D00000``) are instructions to the PCB designer:
  "place within 2 mm of pin 4", "Kelvin connection", "keep this loop small",
  "no thermal relief".

Notes are plain text in one of those two colours. Don't put them in boxes,
sticky notes or callout shapes, and don't use any other colour. The colour
already marks the text as a note, and boxes add clutter that competes with the
circuit.

.. figure:: images/fig_notes.svg
   :alt: Crystal circuit with a green design note giving the load capacitor calculation and a red layout note giving placement instructions.
   :width: 480px

   A design note (green) with the load capacitor calculation, and a layout
   note (red) with placement instructions, both as plain text beside the
   circuit.

Good notes:

* sit right next to what they describe;
* say something the symbol and datasheet can't;
* are short (link to a design document for long reasoning);
* are spell-checked, because notes are prose and get read as prose.


Common Structures
=================

Some circuits appear in nearly every design. Draw them the same way every time,
and they become shapes a reader recognises without reading. This is glance
value at its most direct.

**Decoupling banks.** Put one row of capacitors per rail, with the rail port at
the top left, ``0V`` at the bottom, and capacitors ordered from bulk to small.
Label the rail at the bank, then run a single wire to the IC's power pins.

.. figure:: images/fig_decoupling.svg
   :alt: Row of four decoupling capacitors on the 3V3 rail feeding the three VDD pins of an MCU power part.
   :width: 560px

   One bank for the ``3V3`` rail, running from bulk to small, with a single
   wire to the IC's power pins.

**Pull-ups and pull-downs.** Pull-ups hang from a rail port above the signal,
and pull-downs drop to ``0V`` below it. Never draw them inline with the
signal's direction of travel.

**Low-side switches.** Draw the load above the FET, the FET below it with its
source to ``0V``, and the gate driven from the left with its pull-down beside
it.

.. figure:: images/fig_lowside.svg
   :alt: Solenoid driven by an N-channel MOSFET with a flyback diode, gate resistor and gate pull-down.
   :width: 400px

   A solenoid driver: load above the FET with its flyback diode alongside,
   gate resistor R1 from the left, and pull-down R2 beside the gate.

**Voltage sensing.** Draw the divider vertically from the rail to ``0V``, with
the tap leaving to the right as a named net. If the divider is switched to save
power, put the switch in series with the divider so no current flows when it is
off.

.. figure:: images/fig_vsense.svg
   :alt: Battery voltage divider with filter capacitor, the sense net leaving to the right, and a green design note giving the scaling.
   :width: 420px

   A battery sense divider with filter capacitor. The tap leaves to the right
   and the design note gives the scaling.

**Others worth standardising** include LED plus series resistor, crystal plus
load capacitors, reset button plus RC, connector plus ESD protection, and
programming headers. Keep a library of these as snippets or reuse blocks, and
start from them.


Hierarchical Design
===================

Any design with more than a few sheets should be hierarchical. The top sheet
becomes a block diagram, and each block is a sheet symbol whose entries are the
ports on its child sheet.

.. figure:: images/fig_top_sheet.svg
   :alt: Top sheet with power, MCU and sensors sheet symbols connected by grouped entries, plus mounting holes and fiducials.
   :width: 600px

   A top sheet as a block diagram, with entries grouped by interface and the
   mechanical parts that have no other home.

* **The top sheet is a block diagram.** It holds sheet symbols and their
  connections, plus mechanical items such as fiducials and mounting holes. It
  holds no working circuitry.
* **Arrange sheet entries by flow and group them by interface,** with inputs on
  the left of a sheet symbol and outputs on the right, and a gap between groups.
* **Use multi-channel (repeated) sheets for identical blocks.** Designators get
  a channel suffix (``R16A``, ``R16B``), which gives one sheet to review and
  one sheet to fix.
* **Keep the hierarchy shallow.** Two or three levels is plenty. Each level
  should be a meaningful system boundary, not a way to save space.


Deviations That Help
====================

The rules in this guide serve readability. Occasionally, following a rule to
the letter makes a sheet harder to read. These are the common cases where a
deliberate deviation is the better choice. When you deviate, do it the same way
every time, and make the reason obvious from the drawing or a design note.

Bipolar stacks
--------------

When a circuit spans positive and negative rails, order it by voltage: the
positive rail at the top, ``0V`` in the middle and the negative rail at the
bottom. The ``0V`` connection then sits mid-stack, branching off to the side
with its symbol still pointing down. Splitting the stack so that ``0V`` lands
at the bottom of each half would hide the fact that it is one network.

.. figure:: images/fig_bipolar_stack.svg
   :alt: Resistor stack from 12V at the top, through REF-HI, 0V in the middle and REF-LO, to minus 12V at the bottom.
   :width: 280px

   A reference divider from ``12V`` to ``-12V``. ``0V`` sits in the middle
   because the stack is ordered by voltage.

The same applies to dual-supply decoupling (see `Power nets`_) and to op amps
on split rails.

Symmetric circuits
------------------

H-bridges, differential amplifiers, push-pull stages and balanced line drivers
read best drawn mirror-symmetric, even though one half's signals then enter
from the right. The symmetry makes it obvious that both halves are the same,
and any difference between them stands out immediately.

.. figure:: images/fig_hbridge.svg
   :alt: H-bridge with two mirrored half bridges, the motor in the middle, VBAT on top, 0V at the bottom, and gate signals entering from both sides.
   :width: 560px

   An H-bridge. The right half's gate signals enter from the right so that
   the bridge stays symmetric about the motor.

Other deviations
----------------

* **Feedback runs backwards.** Feedback paths flow right to left by nature.
  Keep them directly above or below the forward path and as short as
  possible, as in the `op amp <Op Amps_>`_ figure.
* **Mirrored blocks flow outward.** A bank of drivers either side of a central
  bus or MCU can be mirrored so each half flows out to connectors at its own
  sheet edge.
* **Power is the signal on power sheets.** In converters, energy is the thing
  flowing, so the chain runs left to right (see
  `Regulators and Converters`_) rather than top to bottom.
* **Decoupling lives with the power part.** Grouping decoupling in banks beside
  the power part, rather than next to each pin, keeps function parts clean.
  Layout notes say where the capacitors go physically.
* **Local circuits stay compact.** Crystals with their load capacitors,
  bootstrap capacitors and pin filters are drawn tight around the pins they
  serve, even when that bends strict left-to-right flow (see the
  `Notes and Comments`_ figure).
* **Physical order when it matters.** A connector whose pin positions must
  match a cable or a probe can be drawn in physical order, with a note
  saying so (see `Footprint-like symbols`_).


Bad Practices
=============

4-way junctions
---------------

A four-way junction depends entirely on a small dot to tell it apart from a
crossing. Dots vanish in prints, scans, PDFs viewed zoomed out, and tired eyes.
Stagger the connection into two T junctions instead. A T can only mean one
thing.

.. figure:: images/junctions.svg
   :alt: A four-way junction, two staggered T junctions and an unconnected crossing.
   :width: 560px

   Stagger junctions, and reserve plain crossings for wires that don't connect.

For the same reason, keep wire crossings away from junction dots. A crossing a
few grid squares from a junction is clear; one right beside it needs zooming
to check.

Footprint-like symbols
----------------------

A symbol should be arranged for the reader, not to mirror the package. ICs
drawn with pins in package order (pin 1 top left, counting round the body)
scatter related functions and force wires around and across the symbol. Group
pins by function instead.

.. figure:: images/bad_footprint.svg
   :alt: The same EEPROM drawn in package pin order and grouped by function.
   :width: 640px

   The same EEPROM. In package order, ground is on the left and power on the
   right, and the tie-offs wander round the part. Grouped by function, power
   is on top, ground at the bottom, address straps on the left and the bus on
   the right.

Connectors are the exception that proves the rule: for a connector, the pin
number *is* the function, so order pins numerically. Only draw the physical
arrangement when it matters to the reader, and say so in a note.

Rats' nests
-----------

Long wires that snake across a sheet, bend several times and run parallel to
each other are hard to follow and easy to misread. If a wire would leave its
compartment, or needs more than a couple of bends, use a net label at each end
instead.

.. figure:: images/bad_rats_nest.svg
   :alt: A debug header wired to an MCU with tangled wires, and the same connection made with net labels.
   :width: 640px

   The same debug connection. Wires that swap order cross each other and need
   tracing; net labels can be read directly.

Sheet stuffing
--------------

Fitting everything onto as few sheets as possible saves nothing and costs
readability. If text has to be shrunk, or a printed sheet needs a magnifier,
the sheet is too full. Split it along a compartment boundary.

Dense sheets can work when the structure is very regular, such as banks of
identical decoupling (see `Good Examples`_). An irregular circuit with the same
part count needs more room.

Overlapping text
----------------

Text overlapping text, wires or symbols is the easiest problem to see and the
easiest to fix, yet it survives into released designs because it only shows up
at print scale. Rotated text is a close cousin: text that reads bottom to top
forces the reader to turn their head, or the page.

.. figure:: images/bad_text.svg
   :alt: Overlapping labels, rotated labels and clear horizontal labels on the same resistor and capacitor.
   :width: 640px

   Overlapping labels make it unclear which value belongs to which part.
   Rotated labels slow the reader down. Keep text horizontal and clear of
   other objects, even when the part is vertical.

Before release, print the schematic at actual size (or view it at 100%) and
check every label.


Examples
========

Good examples have a green border; bad examples have a red border.

Good Examples
-------------

The following sheets are from real projects, and show the principles of this
guide at work.

.. figure:: images/ex_chugharder.png
   :alt: ChugChug 2 single sheet with titled compartments for power converters, connectors and RS485, MCU, pump, LED, button, strip and load cell amp.
   :width: 100%

   *ChugChug 2: Chug Harder.* A whole product on one sheet without feeling
   cramped. Compartments are titled and sized to their content, the power
   converters read left to right, and all MCU signals leave as labels.

.. figure:: images/ex_objective_tag.png
   :alt: Objective Tag sheet with compartments for power management, RF front end, MCU, buzzer, buttons and LEDs.
   :width: 100%

   *Objective Tag.* Clear compartments, power ports pointing the right way
   throughout, and repeated LED channels drawn identically. The RF front end
   reads left to right from transceiver to antenna.

.. figure:: images/ex_dazzlem_battery.png
   :alt: Dazzlem battery management sheet divided into eight titled compartments by single lines.
   :width: 100%

   *Dazzlem, Battery Management.* Eight compartments divided by single lines,
   each with one function and a title. Finding the SD card slot or the 5V
   regulator takes a glance.

.. figure:: images/ex_santa_fpga_power.png
   :alt: Santa FPGA power sheet with three buck regulators on the left and decoupling banks feeding the FPGA power part on the right.
   :width: 100%

   *Project Santa, FPGA Power.* Regular, repeated structure makes a dense sheet
   readable. Each regulator follows the same left-to-right pattern, and each
   FPGA supply gets an identical decoupling bank.

.. figure:: images/ex_santa_led_drivers.png
   :alt: Santa LED string drivers sheet with four level translators mirrored about a central bus, connectors at both sheet edges, and dashed dividers.
   :width: 100%

   *Project Santa, LED String Drivers.* Drivers mirrored about a central bus so
   each half flows out to the connectors at its own edge, with dashed lines
   separating the halves.

.. figure:: images/ex_pewpew_motor.png
   :alt: PewPew driver sheet with a symmetric H-bridge motor drive, a dashed thermistor sub-group, a differential I2C interface and a 3.3V regulator.
   :width: 100%

   *PewPew Driver.* A symmetric H-bridge with its gate drivers mirrored about
   the motor, a dashed sub-group for the FET thermistor, and a differential
   I2C interface with bias and termination.

Bad Examples
------------

The circuit below is a 3.3 V regulator with a power LED. It is electrically
correct, but it is drawn badly in almost every way this guide warns against.

.. figure:: images/bad_example.svg
   :alt: A regulator circuit drawn with tangled wires, a footprint-like regulator symbol, an upward ground, a downward supply and overlapping text.
   :width: 470px

   How not to do it.

Count the problems:

* The regulator is drawn in package order (``GND``, ``VOUT``, ``VIN``) along
  the bottom, so input and output both have to wrap round it.
* Power flows right to left, and the output rail runs backwards across the
  input.
* ``3V3`` points down, and the ground on C2 points up.
* C2, R1 and the output rail meet at a four-way junction.
* The ground return from P1 crosses four other wires with no way to tell they
  don't connect.
* The resistor is a zig-zag and C1 uses a plus sign.
* C1's label is rotated, and R1's value overlaps D1's designator.
* No voltage ratings on the capacitors, no colour on the LED, an ``LD``
  designator written as ``D``, and no part number on the regulator.

The same circuit, drawn to this guide:

.. figure:: images/good_example.svg
   :alt: The same regulator circuit drawn left to right with correct power ports and clear labels.
   :width: 640px

   Input on the left, output on the right, power up and ground down, and
   every part labelled with what a reviewer needs.


Review Checklist
================

Use this list when drawing, and again at every schematic review. Every item
links back to a principle or section above.

**Sheets**

* ☐ Every title block field is filled in on every sheet.
* ☐ Sheet heading, title block and sheet symbol names match.
* ☐ Sheets are ordered top sheet, power, core, then peripherals.
* ☐ The top sheet is a block diagram with no working circuitry.
* ☐ Busy sheets are divided into titled compartments by single thick lines,
  not boxes.
* ☐ No sheet needs a magnifier to read when printed.

**Flow**

* ☐ Signals flow left to right; power flows top to bottom.
* ☐ Positive rails point up; ``0V`` and negative rails point down.
* ☐ Rails are ordered by voltage down the sheet.
* ☐ Regulators read from input to output, left to right.
* ☐ Wires don't cross compartment lines; net labels or ports are used instead.
* ☐ Every deviation makes the sheet easier to read, and is applied
  consistently.

**Symbols**

* ☐ Resistors use the IPC block; polarised capacitors use the curved plate.
* ☐ Capacitors show voltage rating; inductors and ferrite beads show current.
* ☐ Ferrite beads use the ferrite symbol and show impedance at frequency.
* ☐ IC pins are grouped by function, with power on top and ground at the
  bottom.
* ☐ Large ICs are split into power, configuration and function parts.
* ☐ Unused pins have no-connect markers.
* ☐ Designators use the standard prefixes (see `Designators`_) and are in
  reading order.

**Nets and ports**

* ☐ Every net leaving a compartment has a meaningful name.
* ☐ Net names are upper case, hyphenated and general to specific.
* ☐ Active-low signals use the project convention (``n`` prefix or ``-NEN``).
* ☐ Rails are named by voltage (``3V3``, ``-12V``) or role (``VBAT``); ground
  is ``0V``.
* ☐ Differential pairs use ``-P`` and ``-N``, are terminated at the receiver,
  and are tagged for layout.
* ☐ Port shapes match signal direction.

**Readability**

* ☐ No four-way junctions, and no crossings beside junction dots.
* ☐ No text overlaps text, wires or symbols.
* ☐ All text is horizontal.
* ☐ No wires snake across the sheet.

**Notes**

* ☐ Notes are plain green (design) or red (layout) text, with no boxes or
  sticky notes.
* ☐ Design notes explain non-obvious choices and calculations.
* ☐ Layout notes give placement and routing instructions where they matter.
* ☐ Notes and labels are spell-checked.

.. agent-end
