.. _box-insert-canvas:

Canvas (canvas)
===============

Canvas board game organizer.

- **Source Script**: ``boxes/canvas/canvas.py``
- **BoardGameGeek**: `https://boardgamegeek.com/boardgame/290236/canvas <https://boardgamegeek.com/boardgame/290236/canvas>`_
- **Game Box Dimensions**: ``200 × 250 × 50 mm``
- **Boxes**: 9 sub-box(es)
- **Box Types Used**: :ref:`BoxType.SLIDING <box-type-sliding>`, :ref:`BoxType.NO_LID <box-type-no-lid>`, :ref:`BoxType.CAP <box-type-cap>`

Full Box Packing
----------------

Interactive 3-D view of all boxes, lids, and spacers packed inside the game box:

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32,../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb,../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781,../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684,../_stl/boxes/canvas/PlaymatSpacer_body.stl?v=75c083bd,../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b,../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e,../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f,../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1,../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a,../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2,../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4,../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d,../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a,../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b,../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f,../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17
   :height: 440px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32" data-stl-combine="../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32,../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb,../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781,../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684,../_stl/boxes/canvas/PlaymatSpacer_body.stl?v=75c083bd,../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b,../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e,../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f,../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1,../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a,../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2,../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4,../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d,../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a,../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b,../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f,../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17" download="Canvas_full_packing.stl">⬇ Download Full Box Packing STL (<code>Canvas_full_packing.stl</code>)</a></p>

.. raw:: html

   <p><a href="../_pdf/boxes/canvas/Canvas_packing_guide.pdf?v=b575fa19" download="Canvas_packing_guide.pdf">⬇ Download Packing Guide PDF (<code>Canvas_packing_guide.pdf</code>)</a> &nbsp;|&nbsp; <a href="../_pdf/boxes/canvas/Canvas_packing_guide.pdf?v=b575fa19" target="_blank" rel="noopener">📄 Open in new tab</a></p>
   <details style="margin-bottom:1.2em">
     <summary style="cursor:pointer;font-weight:600">Preview Packing Guide PDF</summary>
     <iframe src="../_pdf/boxes/canvas/Canvas_packing_guide.pdf?v=b575fa19" width="100%" height="580px" style="border:1px solid #ccc;border-radius:4px;margin-top:0.5em"></iframe>
   </details>

Parts Overview
--------------

- **3-D Printed Parts**: 9 bodies, 8 lids, 0 spacers (17 total)
- **Boards & Non-Printed Components**: 1
- **Counted Game Pieces**: 229

.. list-table::
   :header-rows: 1
   :widths: 22 18 17 15 28

   * - Box / Component
     - Type
     - Dimensions (W × L × H)
     - Packed Position
     - Pieces / Contents
   * - :ref:`ArtCardsBox_Left <box-canvas-artcardsbox_left>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``73 × 124 × 30 mm``
     - ``(0, 0, 0)``
     - 60x Transparent Art Cards
   * - :ref:`ArtCardsBox_Right <box-canvas-artcardsbox_right>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``73 × 124 × 30 mm``
     - ``(123, 0, 0)``
     - 37x Background Cards, 12x Scoring Cards
   * - :ref:`PlaymatSpacer <box-canvas-playmatspacer>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>`
     - ``50 × 247 × 29 mm``
     - ``(73, 0, 0)``
     - —
   * - :ref:`RibbonBox_Red <box-canvas-ribbonbox_red>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(0, 124, 0)``
     - 20x Red Ribbon Tokens
   * - :ref:`RibbonBox_Green <box-canvas-ribbonbox_green>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(0, 165, 0)``
     - 20x Green Ribbon Tokens
   * - :ref:`RibbonBox_Grey <box-canvas-ribbonbox_grey>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(0, 206, 0)``
     - 20x Grey Ribbon Tokens
   * - :ref:`RibbonBox_Blue <box-canvas-ribbonbox_blue>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(123, 124, 0)``
     - 20x Blue Ribbon Tokens
   * - :ref:`RibbonBox_Purple <box-canvas-ribbonbox_purple>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(123, 165, 0)``
     - 20x Purple Ribbon Tokens
   * - :ref:`RibbonBox_Palette <box-canvas-ribbonbox_palette>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``73 × 41 × 29 mm``
     - ``(123, 206, 0)``
     - 20x Inspiration Tokens
   * - Rolled Cloth Playmat
     - Board / Non-Printed
     - ``45 × 247 × 45 mm``
     - ``(75.5, 0, 1.5)``
     - 1x Rolled Cloth Playmat (Rests inside the open-ended PlaymatSpacer center channel)

Component Checklist
-------------------

All **230** pieces across **10** component types accounted for:

.. list-table::
   :header-rows: 1
   :widths: 12 38 50

   * - Count
     - Component / Tile
     - Packed In
   * - 60
     - Transparent Art Cards
     - ArtCardsBox_Left
   * - 37
     - Background Cards
     - ArtCardsBox_Right
   * - 12
     - Scoring Cards
     - ArtCardsBox_Right
   * - 1
     - Rolled Cloth Playmat
     - Rolled Cloth Playmat (Rests inside the open-ended PlaymatSpacer center channel)
   * - 20
     - Red Ribbon Tokens
     - RibbonBox_Red
   * - 20
     - Green Ribbon Tokens
     - RibbonBox_Green
   * - 20
     - Grey Ribbon Tokens
     - RibbonBox_Grey
   * - 20
     - Blue Ribbon Tokens
     - RibbonBox_Blue
   * - 20
     - Purple Ribbon Tokens
     - RibbonBox_Purple
   * - 20
     - Inspiration Tokens
     - RibbonBox_Palette

Individual Boxes & Parts
------------------------

.. _box-canvas-artcardsbox_left:

ArtCardsBox_Left
^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``73 × 124 × 30 mm``
- **Packed Position**: ``(0, 0, 0)``
- **Pieces / Contents**: 60x Transparent Art Cards
- **Compartments (1)**: ``ArtCards`` (full interior)

**Assembled Box (ArtCardsBox_Left — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32,../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32" data-stl-combine="../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32,../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb" download="ArtCardsBox_Left_assembled.stl">⬇ Download Assembled ArtCardsBox_Left STL (<code>ArtCardsBox_Left_assembled.stl</code>)</a></p>

**Part: ArtCardsBox_Left Body**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Left_body.stl?v=821fcc32" download="ArtCardsBox_Left_body.stl">⬇ Download ArtCardsBox_Left Body STL (<code>ArtCardsBox_Left_body.stl</code>)</a></p>

**Part: ArtCardsBox_Left Lid**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Left_lid.stl?v=571777bb" download="ArtCardsBox_Left_lid.stl">⬇ Download ArtCardsBox_Left Lid STL (<code>ArtCardsBox_Left_lid.stl</code>)</a></p>

.. _box-canvas-artcardsbox_right:

ArtCardsBox_Right
^^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``73 × 124 × 30 mm``
- **Packed Position**: ``(123, 0, 0)``
- **Pieces / Contents**: 37x Background Cards, 12x Scoring Cards
- **Compartments (1)**: ``ArtCards`` (full interior)

**Assembled Box (ArtCardsBox_Right — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781,../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781" data-stl-combine="../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781,../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684" download="ArtCardsBox_Right_assembled.stl">⬇ Download Assembled ArtCardsBox_Right STL (<code>ArtCardsBox_Right_assembled.stl</code>)</a></p>

**Part: ArtCardsBox_Right Body**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Right_body.stl?v=641b4781" download="ArtCardsBox_Right_body.stl">⬇ Download ArtCardsBox_Right Body STL (<code>ArtCardsBox_Right_body.stl</code>)</a></p>

**Part: ArtCardsBox_Right Lid**

.. stl:: ../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/ArtCardsBox_Right_lid.stl?v=12ba4684" download="ArtCardsBox_Right_lid.stl">⬇ Download ArtCardsBox_Right Lid STL (<code>ArtCardsBox_Right_lid.stl</code>)</a></p>

.. _box-canvas-playmatspacer:

PlaymatSpacer
^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.NO_LID <box-type-no-lid>`
- **Outer Dimensions**: ``50 × 247 × 29 mm``
- **Packed Position**: ``(73, 0, 0)``

**Part: PlaymatSpacer Body**

.. stl:: ../_stl/boxes/canvas/PlaymatSpacer_body.stl?v=75c083bd
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/PlaymatSpacer_body.stl?v=75c083bd" download="PlaymatSpacer_body.stl">⬇ Download PlaymatSpacer Body STL (<code>PlaymatSpacer_body.stl</code>)</a></p>

.. _box-canvas-ribbonbox_red:

RibbonBox_Red
^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(0, 124, 0)``
- **Pieces / Contents**: 20x Red Ribbon Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Red — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b,../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b,../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e" download="RibbonBox_Red_assembled.stl">⬇ Download Assembled RibbonBox_Red STL (<code>RibbonBox_Red_assembled.stl</code>)</a></p>

**Part: RibbonBox_Red Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Red_body.stl?v=93934d8b" download="RibbonBox_Red_body.stl">⬇ Download RibbonBox_Red Body STL (<code>RibbonBox_Red_body.stl</code>)</a></p>

**Part: RibbonBox_Red Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Red_lid.stl?v=7d0e337e" download="RibbonBox_Red_lid.stl">⬇ Download RibbonBox_Red Lid STL (<code>RibbonBox_Red_lid.stl</code>)</a></p>

.. _box-canvas-ribbonbox_green:

RibbonBox_Green
^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(0, 165, 0)``
- **Pieces / Contents**: 20x Green Ribbon Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Green — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f,../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f,../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1" download="RibbonBox_Green_assembled.stl">⬇ Download Assembled RibbonBox_Green STL (<code>RibbonBox_Green_assembled.stl</code>)</a></p>

**Part: RibbonBox_Green Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Green_body.stl?v=78847c6f" download="RibbonBox_Green_body.stl">⬇ Download RibbonBox_Green Body STL (<code>RibbonBox_Green_body.stl</code>)</a></p>

**Part: RibbonBox_Green Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Green_lid.stl?v=b0d28ee1" download="RibbonBox_Green_lid.stl">⬇ Download RibbonBox_Green Lid STL (<code>RibbonBox_Green_lid.stl</code>)</a></p>

.. _box-canvas-ribbonbox_grey:

RibbonBox_Grey
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(0, 206, 0)``
- **Pieces / Contents**: 20x Grey Ribbon Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Grey — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a,../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a,../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2" download="RibbonBox_Grey_assembled.stl">⬇ Download Assembled RibbonBox_Grey STL (<code>RibbonBox_Grey_assembled.stl</code>)</a></p>

**Part: RibbonBox_Grey Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Grey_body.stl?v=e83f466a" download="RibbonBox_Grey_body.stl">⬇ Download RibbonBox_Grey Body STL (<code>RibbonBox_Grey_body.stl</code>)</a></p>

**Part: RibbonBox_Grey Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Grey_lid.stl?v=83e5ade2" download="RibbonBox_Grey_lid.stl">⬇ Download RibbonBox_Grey Lid STL (<code>RibbonBox_Grey_lid.stl</code>)</a></p>

.. _box-canvas-ribbonbox_blue:

RibbonBox_Blue
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(123, 124, 0)``
- **Pieces / Contents**: 20x Blue Ribbon Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Blue — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4,../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4,../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d" download="RibbonBox_Blue_assembled.stl">⬇ Download Assembled RibbonBox_Blue STL (<code>RibbonBox_Blue_assembled.stl</code>)</a></p>

**Part: RibbonBox_Blue Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Blue_body.stl?v=1a28a1e4" download="RibbonBox_Blue_body.stl">⬇ Download RibbonBox_Blue Body STL (<code>RibbonBox_Blue_body.stl</code>)</a></p>

**Part: RibbonBox_Blue Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Blue_lid.stl?v=c397af1d" download="RibbonBox_Blue_lid.stl">⬇ Download RibbonBox_Blue Lid STL (<code>RibbonBox_Blue_lid.stl</code>)</a></p>

.. _box-canvas-ribbonbox_purple:

RibbonBox_Purple
^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(123, 165, 0)``
- **Pieces / Contents**: 20x Purple Ribbon Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Purple — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a,../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a,../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b" download="RibbonBox_Purple_assembled.stl">⬇ Download Assembled RibbonBox_Purple STL (<code>RibbonBox_Purple_assembled.stl</code>)</a></p>

**Part: RibbonBox_Purple Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Purple_body.stl?v=e1b7e19a" download="RibbonBox_Purple_body.stl">⬇ Download RibbonBox_Purple Body STL (<code>RibbonBox_Purple_body.stl</code>)</a></p>

**Part: RibbonBox_Purple Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Purple_lid.stl?v=cc270d1b" download="RibbonBox_Purple_lid.stl">⬇ Download RibbonBox_Purple Lid STL (<code>RibbonBox_Purple_lid.stl</code>)</a></p>

.. _box-canvas-ribbonbox_palette:

RibbonBox_Palette
^^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``73 × 41 × 29 mm``
- **Packed Position**: ``(123, 206, 0)``
- **Pieces / Contents**: 20x Inspiration Tokens
- **Compartments (1)**: ``Ribbons`` (full interior)

**Assembled Box (RibbonBox_Palette — Body + Lid)**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f,../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f" data-stl-combine="../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f,../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17" download="RibbonBox_Palette_assembled.stl">⬇ Download Assembled RibbonBox_Palette STL (<code>RibbonBox_Palette_assembled.stl</code>)</a></p>

**Part: RibbonBox_Palette Body**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Palette_body.stl?v=0cd2b60f" download="RibbonBox_Palette_body.stl">⬇ Download RibbonBox_Palette Body STL (<code>RibbonBox_Palette_body.stl</code>)</a></p>

**Part: RibbonBox_Palette Lid**

.. stl:: ../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/canvas/RibbonBox_Palette_lid.stl?v=c4dd4b17" download="RibbonBox_Palette_lid.stl">⬇ Download RibbonBox_Palette Lid STL (<code>RibbonBox_Palette_lid.stl</code>)</a></p>
