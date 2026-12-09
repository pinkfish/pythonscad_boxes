.. _box-insert-root:

Root (root)
===========

Root board game insert — pyboxbuilder port of `examples/root.scad`.

- **Source Script**: ``boxes/root/root.py``
- **BoardGameGeek**: `https://boardgamegeek.com/boardgame/237182/root <https://boardgamegeek.com/boardgame/237182/root>`_
- **Game Box Dimensions**: ``214 × 278 × 67 mm`` (usable height ``39 mm`` with ``28 mm`` board storage)
- **Boxes**: 21 sub-box(es), 6 spacer tray(s)
- **Box Types Used**: :ref:`BoxType.SLIDING <box-type-sliding>`, :ref:`BoxType.CAP <box-type-cap>`, :ref:`BoxType.NO_LID <box-type-no-lid>`

Box & Expansion Selector
------------------------

Select the Root expansions or individual factions you own to see a live breakdown 
by box type, inspect the matching layout in 3-D, and download ready-to-print ZIP archives:

.. raw:: html

   <div class="box-selector" data-box-selector>
     <script type="application/json" data-box-selector-config>{"projectName":"Root","defaultPreset":"base_riverfolk","boardStorage":{"capacityMm":28.0,"totalBoxHeightMm":67.0,"thinTopSpaceHint":"Base Game boards (~22 mm) leave a thin ~6 mm space at the top where Riverfolk's 2 faction boards and rules would go. Place a thin ~6 mm foam/cardboard pad on top of the trays to keep lids snug, or leave open to fit Riverfolk boards later.","exactFitHint":"Base + Riverfolk boards (~28 mm) fill the 28 mm bottom bay flush beneath the 39 mm insert trays.","externalBoxHint":"Expansions beyond Riverfolk exceed the 28 mm board bay in this box: move all game/map and faction boards into a separate dedicated board box, freeing the full 67 mm height of the Base box for expansion insert trays."},"presets":[{"key":"base_only","name":"Base Game Only (No Expansions)","description":"16 core boxes (4 base factions, cards, items, dice) + Base-only spacer trays","subgroups":["shared_cards","items","dice","marquise","eyrie","alliance","vagabond1"],"spacerPresetKey":"base"},{"key":"base_riverfolk","name":"Base + Riverfolk Expansion (Current Layout)","description":"All 21 boxes including Lizard Cult, Riverfolk Company & 2nd Vagabond + Full spacers","subgroups":["shared_cards","items","dice","marquise","eyrie","alliance","vagabond1","lizard_cult","riverfolk_company","vagabond2"],"spacerPresetKey":"base+riverfolk"}],"expansions":[{"key":"base","name":"Base Game","status":"available","required":true,"description":"Core 4 factions (Marquise de Cat, Eyrie Dynasties, Woodland Alliance, Vagabond), shared & overview decks, starting/craftable items, Winter clearing markers, and dice.","subgroups":["shared_cards","items","dice","marquise","eyrie","alliance","vagabond1"],"boardThicknessMm":22.0,"boardsSummary":"Main folded map board, 4 Base faction boards, and Base rulebooks (~22 mm)","notes":""},{"key":"riverfolk","name":"The Riverfolk Expansion","status":"available","required":false,"description":"Adds Lizard Cult, Riverfolk Company, and a 2nd Vagabond tray (extra Vagabond quest/character cards and items already fit in the Base trays).","subgroups":["lizard_cult","riverfolk_company","vagabond2"],"boardThicknessMm":6.0,"boardsSummary":"Lizard Cult & Riverfolk faction boards + expansion rulebook (~6 mm)","notes":""},{"key":"underworld","name":"The Underworld Expansion","status":"planned","required":false,"description":"Underground Duchy & Corvid Conspiracy factions, landmarks, and extra maps.","subgroups":["underground_duchy","corvid_conspiracy"],"boardThicknessMm":11.0,"boardsSummary":"Extra Underground/Lake map board + Duchy & Corvid boards (~11 mm)","notes":"Beyond single-box board capacity: requires moving all boards out to a separate box. Warrior SVGs (duchy_warrior.svg, corvid_warrior.svg) exist in boxes/root/svg/."},{"key":"marauder","name":"The Marauder Expansion","status":"planned","required":false,"description":"Lord of the Hundreds & Keepers in Iron factions, advance setup, and hirelings.","subgroups":["lord_of_the_hundreds","keepers_in_iron"],"boardThicknessMm":7.0,"boardsSummary":"Hundreds & Keepers faction boards + setup/rule sheets (~7 mm)","notes":"Beyond single-box board capacity: requires moving all boards out to a separate box. Warrior SVGs (hundreds_warrior.svg, keepers_warrior.svg) exist in boxes/root/svg/."},{"key":"exiles_and_partisans","name":"Exiles & Partisans Deck","status":"planned","required":false,"description":"Alternative 54-card shared deck storage.","subgroups":[],"boardThicknessMm":0.0,"boardsSummary":"Cards only (no extra boards)","notes":""},{"key":"hirelings_landmarks","name":"Hirelings & Landmarks","status":"planned","required":false,"description":"Modular trays for Hirelings and Landmarks packs.","subgroups":[],"boardThicknessMm":2.0,"boardsSummary":"Hirelings & Landmarks rule/reference sheets (~2 mm)","notes":""}],"subgroups":[{"key":"shared_cards","name":"Shared & Overview Cards","expansion":"base","description":"54-card main deck & overview/reference cards"},{"key":"items","name":"Items, Winter & Extra Tokens","expansion":"base","description":"Vagabond item stacks, ruin loot, Winter clearing markers, and spare token slots"},{"key":"dice","name":"Combat Dice","expansion":"base","description":"2 Root combat dice"},{"key":"marquise","name":"Marquise de Cat","expansion":"base","description":"25 warriors, wood, keep, and buildings"},{"key":"eyrie","name":"Eyrie Dynasties","expansion":"base","description":"20 warriors, 7 roosts, leader & vizier cards"},{"key":"alliance","name":"Woodland Alliance","expansion":"base","description":"10 warriors, 3 bases, 10 sympathy tokens"},{"key":"vagabond1","name":"Vagabond #1 & Quests","expansion":"base","description":"1st Vagabond meeple, items, score, relations & quest/character cards"},{"key":"lizard_cult","name":"Lizard Cult","expansion":"riverfolk","description":"25 warriors, 15 gardens, outcast & score markers"},{"key":"riverfolk_company","name":"Riverfolk Company","expansion":"riverfolk","description":"15 warriors, 9 trade posts, 3 glass gems, score & faction markers"},{"key":"vagabond2","name":"2nd Vagabond","expansion":"riverfolk","description":"2nd Vagabond meeple, score marker & 6 relationship markers"}],"categories":[{"key":"cards","name":"Card Boxes","description":"Sleeved card storage boxes"},{"key":"factions","name":"Faction Boxes","description":"Faction warrior, building & token trays"},{"key":"items_and_dice","name":"Items & Dice Boxes","description":"Shared Vagabond items, clearing markers & dice"},{"key":"spacers","name":"Spacer Trays","description":"Filler trays for unoccupied box space"}],"boxes":[{"label":"BaseCardBox","anchor":"box-root-basecardbox","expansion":"base","subgroup":"shared_cards","category":"cards","categoryName":"Card Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 98.5 \u00d7 39 mm","position":"(79.875, 0, 28)","compartments":1,"description":"Shared 54-card main deck","files":[{"uri":"../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b","filename":"BaseCardBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c","filename":"BaseCardBox_lid.stl","kind":"lid"}]},{"label":"ErieCardBox","anchor":"box-root-eriecardbox","expansion":"base","subgroup":"eyrie","category":"cards","categoryName":"Card Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 98.5 \u00d7 8.6 mm","position":"(0, 0, 28)","compartments":1,"description":"Eyrie leader & vizier cards","files":[{"uri":"../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c","filename":"ErieCardBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f","filename":"ErieCardBox_lid.stl","kind":"lid"}]},{"label":"VagabondCardBox","anchor":"box-root-vagabondcardbox","expansion":"base","subgroup":"vagabond1","category":"cards","categoryName":"Card Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 98.5 \u00d7 19.4 mm","position":"(0, 0, 36.6)","compartments":1,"description":"Vagabond quest & character cards","files":[{"uri":"../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb","filename":"VagabondCardBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143","filename":"VagabondCardBox_lid.stl","kind":"lid"}]},{"label":"OverviewCardBox","anchor":"box-root-overviewcardbox","expansion":"base","subgroup":"shared_cards","category":"cards","categoryName":"Card Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 98.5 \u00d7 11 mm","position":"(0, 0, 56)","compartments":1,"description":"Faction overview cards","files":[{"uri":"../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562","filename":"OverviewCardBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2","filename":"OverviewCardBox_lid.stl","kind":"lid"}]},{"label":"ItemsBoxBottom","anchor":"box-root-itemsboxbottom","expansion":"base","subgroup":"items","category":"items_and_dice","categoryName":"Items & Dice Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 103.5 \u00d7 10 mm","position":"(0, 158.333, 28)","compartments":1,"description":"Starting Vagabond items & ruins","files":[{"uri":"../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb","filename":"ItemsBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c","filename":"ItemsBoxBottom_lid.stl","kind":"lid"}]},{"label":"ItemsBoxMiddle","anchor":"box-root-itemsboxmiddle","expansion":"base","subgroup":"items","category":"items_and_dice","categoryName":"Items & Dice Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 103.5 \u00d7 9 mm","position":"(0, 158.333, 38)","compartments":1,"description":"Craftable items & extra ruin slots","files":[{"uri":"../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d","filename":"ItemsBoxMiddle_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545","filename":"ItemsBoxMiddle_lid.stl","kind":"lid"}]},{"label":"ItemsBoxWinter","anchor":"box-root-itemsboxwinter","expansion":"base","subgroup":"items","category":"items_and_dice","categoryName":"Items & Dice Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 103.5 \u00d7 9 mm","position":"(0, 158.333, 47)","compartments":1,"description":"Winter Map clearing markers","files":[{"uri":"../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2","filename":"ItemsBoxWinter_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648","filename":"ItemsBoxWinter_lid.stl","kind":"lid"}]},{"label":"ItemsBoxExtras","anchor":"box-root-itemsboxextras","expansion":"base","subgroup":"items","category":"items_and_dice","categoryName":"Items & Dice Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 103.5 \u00d7 11 mm","position":"(0, 158.333, 56)","compartments":1,"description":"8 generic scenario/extra token pockets","files":[{"uri":"../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5","filename":"ItemsBoxExtras_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149","filename":"ItemsBoxExtras_lid.stl","kind":"lid"}]},{"label":"MarquisBoxBottom","anchor":"box-root-marquisboxbottom","expansion":"base","subgroup":"marquise","category":"factions","categoryName":"Faction Boxes","boxType":"CAP","boxTypeLabel":"Cap Lid","dimensions":"106.5 \u00d7 59.833 \u00d7 26.5 mm","position":"(0, 98.5, 28)","compartments":1,"description":"Marquise warriors (25 meeples)","files":[{"uri":"../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7","filename":"MarquisBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b","filename":"MarquisBoxBottom_lid.stl","kind":"lid"}]},{"label":"MarquisBoxTop","anchor":"box-root-marquisboxtop","expansion":"base","subgroup":"marquise","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"106.5 \u00d7 59.833 \u00d7 12.5 mm","position":"(0, 98.5, 54.5)","compartments":1,"description":"Marquise wood, keep, buildings & score","files":[{"uri":"../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73","filename":"MarquisBoxTop_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18","filename":"MarquisBoxTop_lid.stl","kind":"lid"}]},{"label":"ErieBoxBottom","anchor":"box-root-erieboxbottom","expansion":"base","subgroup":"eyrie","category":"factions","categoryName":"Faction Boxes","boxType":"CAP","boxTypeLabel":"Cap Lid","dimensions":"106.5 \u00d7 59.833 \u00d7 24.5 mm","position":"(106.5, 158.333, 28)","compartments":1,"description":"Eyrie warriors (20 meeples)","files":[{"uri":"../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641","filename":"ErieBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7","filename":"ErieBoxBottom_lid.stl","kind":"lid"}]},{"label":"ErieBoxTop","anchor":"box-root-erieboxtop","expansion":"base","subgroup":"eyrie","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(53.25, 218.166, 52.5)","compartments":1,"description":"Eyrie roosts, faction & score","files":[{"uri":"../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238","filename":"ErieBoxTop_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d","filename":"ErieBoxTop_lid.stl","kind":"lid"}]},{"label":"AllianceBoxBottom","anchor":"box-root-allianceboxbottom","expansion":"base","subgroup":"alliance","category":"factions","categoryName":"Faction Boxes","boxType":"CAP","boxTypeLabel":"Cap Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 24.5 mm","position":"(53.25, 218.166, 28)","compartments":1,"description":"Woodland Alliance warriors (10 meeples)","files":[{"uri":"../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433","filename":"AllianceBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e","filename":"AllianceBoxBottom_lid.stl","kind":"lid"}]},{"label":"AllianceBoxTop","anchor":"box-root-allianceboxtop","expansion":"base","subgroup":"alliance","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(106.5, 158.333, 52.5)","compartments":1,"description":"Alliance bases, sympathy, faction & score","files":[{"uri":"../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0","filename":"AllianceBoxTop_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168","filename":"AllianceBoxTop_lid.stl","kind":"lid"}]},{"label":"LizardBoxBottom","anchor":"box-root-lizardboxbottom","expansion":"riverfolk","subgroup":"lizard_cult","category":"factions","categoryName":"Faction Boxes","boxType":"CAP","boxTypeLabel":"Cap Lid","dimensions":"106.5 \u00d7 59.833 \u00d7 26.5 mm","position":"(106.5, 98.5, 28)","compartments":1,"description":"Lizard Cult warriors (25 meeples)","files":[{"uri":"../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e","filename":"LizardBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1","filename":"LizardBoxBottom_lid.stl","kind":"lid"}]},{"label":"LizardBoxTop","anchor":"box-root-lizardboxtop","expansion":"riverfolk","subgroup":"lizard_cult","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 59.833 \u00d7 12.5 mm","position":"(106.5, 98.5, 54.5)","compartments":1,"description":"Lizard gardens, outcast, faction & score","files":[{"uri":"../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478","filename":"LizardBoxTop_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2","filename":"LizardBoxTop_lid.stl","kind":"lid"}]},{"label":"RiverfolkBoxBottom","anchor":"box-root-riverfolkboxbottom","expansion":"riverfolk","subgroup":"riverfolk_company","category":"factions","categoryName":"Faction Boxes","boxType":"CAP","boxTypeLabel":"Cap Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 26.5 mm","position":"(106.5, 218.166, 40.5)","compartments":1,"description":"Riverfolk warriors (15 meeples)","files":[{"uri":"../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a","filename":"RiverfolkBoxBottom_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299","filename":"RiverfolkBoxBottom_lid.stl","kind":"lid"}]},{"label":"RiverfolkBoxTop","anchor":"box-root-riverfolkboxtop","expansion":"riverfolk","subgroup":"riverfolk_company","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"79.875 \u00d7 59.833 \u00d7 12.5 mm","position":"(106.5, 218.166, 28)","compartments":1,"description":"Riverfolk trade posts, gems & score","files":[{"uri":"../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3","filename":"RiverfolkBoxTop_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b","filename":"RiverfolkBoxTop_lid.stl","kind":"lid"}]},{"label":"VagabondBox","anchor":"box-root-vagabondbox","expansion":"base","subgroup":"vagabond1","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 19.5 mm","position":"(159.75, 0, 28)","compartments":1,"description":"1st Vagabond meeple, score & relation tokens","files":[{"uri":"../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50","filename":"VagabondBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d","filename":"VagabondBox_lid.stl","kind":"lid"}]},{"label":"VagabondBox2","anchor":"box-root-vagabondbox2","expansion":"riverfolk","subgroup":"vagabond2","category":"factions","categoryName":"Faction Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 19.5 mm","position":"(159.75, 0, 47.5)","compartments":1,"description":"2nd Vagabond meeple, score & relation tokens","files":[{"uri":"../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c","filename":"VagabondBox2_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989","filename":"VagabondBox2_lid.stl","kind":"lid"}]},{"label":"DiceBox","anchor":"box-root-dicebox","expansion":"base","subgroup":"dice","category":"items_and_dice","categoryName":"Items & Dice Boxes","boxType":"SLIDING","boxTypeLabel":"Sliding Lid","dimensions":"53.25 \u00d7 59.833 \u00d7 39 mm","position":"(53.25, 158.333, 28)","compartments":1,"description":"2 combat dice","files":[{"uri":"../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea","filename":"DiceBox_body.stl","kind":"body"},{"uri":"../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1","filename":"DiceBox_lid.stl","kind":"lid"}]}],"spacerSets":{"base+riverfolk":[{"label":"spacer_1","dimensions":"54.25 \u00d7 119.667 \u00d7 14.5 mm","position":"(159.75, 158.333, 52.5)","files":[{"uri":"../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/spacer_2.stl?v=64e4c7e5","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"27.625 \u00d7 59.834 \u00d7 24.5 mm","position":"(186.375, 218.166, 28)","files":[{"uri":"../_stl/boxes/root/spacer_3.stl?v=418d673c","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/spacer_4.stl?v=49d3ef51","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"27.625 \u00d7 59.833 \u00d7 12.5 mm","position":"(186.375, 98.5, 54.5)","files":[{"uri":"../_stl/boxes/root/spacer_5.stl?v=04794665","filename":"spacer_5.stl","kind":"spacer"}]},{"label":"spacer_6","dimensions":"26.625 \u00d7 59.834 \u00d7 12 mm","position":"(159.75, 218.166, 40.5)","files":[{"uri":"../_stl/boxes/root/spacer_6.stl?v=72fd3944","filename":"spacer_6.stl","kind":"spacer"}]}],"base":[{"label":"spacer_1","dimensions":"80.875 \u00d7 278 \u00d7 39 mm","position":"(133.125, 0, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_add687b498e3.stl?v=14df38aa","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"133.125 \u00d7 81 \u00d7 19.5 mm","position":"(53.25, 197, 47.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_f6d884c13533.stl?v=9ea7143d","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"46.667 \u00d7 54.834 \u00d7 19.5 mm","position":"(139.708, 223.166, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_65700d8429e0.stl?v=f9cccabc","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(133.125, 163.333, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_d89c65dc97bd.stl?v=d07957c2","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"53.25 \u00d7 21.167 \u00d7 39 mm","position":"(0, 256.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_cd45b402d47e.stl?v=68903e97","filename":"spacer_5.stl","kind":"spacer"}]},{"label":"spacer_6","dimensions":"26.625 \u00d7 81 \u00d7 19.5 mm","position":"(53.25, 197, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_57dd3dd9f430.stl?v=4405037a","filename":"spacer_6.stl","kind":"spacer"}]}],"base+lizard_cult":[{"label":"spacer_1","dimensions":"107.5 \u00d7 59.834 \u00d7 39 mm","position":"(106.5, 218.166, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_4725b206359c.stl?v=e45a4562","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"107.5 \u00d7 59.833 \u00d7 14.5 mm","position":"(106.5, 158.333, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_9ab2b8fac77b.stl?v=f328a913","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_7e6ba060c386.stl?v=3961197a","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_51da42901f6c.stl?v=878173b9","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"27.625 \u00d7 59.833 \u00d7 12.5 mm","position":"(186.375, 98.5, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_a71324494509.stl?v=3dd3dccb","filename":"spacer_5.stl","kind":"spacer"}]}],"base+riverfolk_company":[{"label":"spacer_1","dimensions":"54.25 \u00d7 119.667 \u00d7 19.5 mm","position":"(159.75, 158.333, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_772b16c676be.stl?v=ba86738f","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_7e6ba060c386.stl?v=3961197a","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"54.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(159.75, 98.5, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_303ee4c1202a.stl?v=58c4ce9e","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 59.834 \u00d7 12.5 mm","position":"(53.25, 218.166, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_d69e10465b2d.stl?v=d0a22c80","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_51da42901f6c.stl?v=878173b9","filename":"spacer_5.stl","kind":"spacer"}]}],"base+vagabond2":[{"label":"spacer_1","dimensions":"27.625 \u00d7 278 \u00d7 39 mm","position":"(186.375, 0, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_3987cea27208.stl?v=c647f096","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"79.875 \u00d7 81 \u00d7 39 mm","position":"(0, 197, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_aa40185e94c7.stl?v=1ee0dee0","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"46.667 \u00d7 158.334 \u00d7 14.5 mm","position":"(139.708, 119.666, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_73ce79e178e9.stl?v=5a6da5d7","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"46.667 \u00d7 54.834 \u00d7 24.5 mm","position":"(139.708, 223.166, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_d80080607c79.stl?v=5e214050","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"53.25 \u00d7 43.667 \u00d7 24.5 mm","position":"(133.125, 119.666, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_80cabf98779d.stl?v=a6b09ea9","filename":"spacer_5.stl","kind":"spacer"}]}],"base+lizard_cult+riverfolk_company":[{"label":"spacer_1","dimensions":"54.25 \u00d7 119.667 \u00d7 14.5 mm","position":"(159.75, 158.333, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_82d67750a216.stl?v=cdfcee76","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_7e6ba060c386.stl?v=3961197a","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"27.625 \u00d7 59.834 \u00d7 24.5 mm","position":"(186.375, 218.166, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_1e365c049fe1.stl?v=81de7e9f","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 59.834 \u00d7 12.5 mm","position":"(53.25, 218.166, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_d69e10465b2d.stl?v=d0a22c80","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_51da42901f6c.stl?v=878173b9","filename":"spacer_5.stl","kind":"spacer"}]},{"label":"spacer_6","dimensions":"27.625 \u00d7 59.833 \u00d7 12.5 mm","position":"(186.375, 98.5, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_a71324494509.stl?v=3dd3dccb","filename":"spacer_6.stl","kind":"spacer"}]},{"label":"spacer_7","dimensions":"26.625 \u00d7 59.834 \u00d7 12 mm","position":"(159.75, 218.166, 40.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_26351688f5b1.stl?v=105417ac","filename":"spacer_7.stl","kind":"spacer"}]}],"base+lizard_cult+vagabond2":[{"label":"spacer_1","dimensions":"107.5 \u00d7 59.834 \u00d7 39 mm","position":"(106.5, 218.166, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_4725b206359c.stl?v=e45a4562","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_7e6ba060c386.stl?v=3961197a","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"54.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(159.75, 158.333, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_8c5d8641ba89.stl?v=8b0654c4","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_51da42901f6c.stl?v=878173b9","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"27.625 \u00d7 59.833 \u00d7 12.5 mm","position":"(186.375, 98.5, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_a71324494509.stl?v=3dd3dccb","filename":"spacer_5.stl","kind":"spacer"}]}],"base+riverfolk_company+vagabond2":[{"label":"spacer_1","dimensions":"107.5 \u00d7 119.667 \u00d7 26.5 mm","position":"(106.5, 158.333, 40.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_64aed51d7570.stl?v=116bf73c","filename":"spacer_1.stl","kind":"spacer"}]},{"label":"spacer_2","dimensions":"54.25 \u00d7 38.667 \u00d7 39 mm","position":"(159.75, 59.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_7e6ba060c386.stl?v=3961197a","filename":"spacer_2.stl","kind":"spacer"}]},{"label":"spacer_3","dimensions":"54.25 \u00d7 119.667 \u00d7 12.5 mm","position":"(159.75, 158.333, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_eaddb7a37135.stl?v=27f8c526","filename":"spacer_3.stl","kind":"spacer"}]},{"label":"spacer_4","dimensions":"54.25 \u00d7 59.833 \u00d7 14.5 mm","position":"(159.75, 98.5, 52.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_303ee4c1202a.stl?v=58c4ce9e","filename":"spacer_4.stl","kind":"spacer"}]},{"label":"spacer_5","dimensions":"53.25 \u00d7 59.833 \u00d7 12.5 mm","position":"(106.5, 158.333, 54.5)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_1d64b56ac3f7.stl?v=8f2e23cd","filename":"spacer_5.stl","kind":"spacer"}]},{"label":"spacer_6","dimensions":"53.25 \u00d7 16.167 \u00d7 39 mm","position":"(0, 261.833, 28)","files":[{"uri":"../_stl/boxes/root/variant_spacers/spacer_51da42901f6c.stl?v=878173b9","filename":"spacer_6.stl","kind":"spacer"}]}]}}</script>
     <div data-box-selector-mount></div>
     <div class="stl-viewer" data-stl-uri="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b,../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c,../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c,../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f,../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb,../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143,../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562,../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2,../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb,../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c,../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d,../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545,../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2,../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648,../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5,../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149,../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7,../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b,../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73,../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18,../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641,../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7,../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238,../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d,../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433,../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e,../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0,../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168,../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e,../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1,../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478,../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2,../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a,../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299,../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3,../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b,../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50,../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d,../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c,../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989,../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea,../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1,../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a,../_stl/boxes/root/spacer_2.stl?v=64e4c7e5,../_stl/boxes/root/spacer_3.stl?v=418d673c,../_stl/boxes/root/spacer_4.stl?v=49d3ef51,../_stl/boxes/root/spacer_5.stl?v=04794665,../_stl/boxes/root/spacer_6.stl?v=72fd3944" data-stl-color="#6f9ac9" style="width:100%;height:420px">
       <div class="stl-viewer-status">Loading 3-D preview&hellip;</div>
     </div>
   </div>

Full Box Packing
----------------

Interactive 3-D view of all boxes, lids, and spacers packed inside the game box:

.. stl:: ../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b,../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c,../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c,../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f,../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb,../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143,../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562,../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2,../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb,../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c,../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d,../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545,../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2,../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648,../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5,../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149,../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7,../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b,../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73,../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18,../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641,../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7,../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238,../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d,../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433,../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e,../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0,../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168,../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e,../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1,../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478,../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2,../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a,../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299,../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3,../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b,../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50,../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d,../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c,../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989,../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea,../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1,../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a,../_stl/boxes/root/spacer_2.stl?v=64e4c7e5,../_stl/boxes/root/spacer_3.stl?v=418d673c,../_stl/boxes/root/spacer_4.stl?v=49d3ef51,../_stl/boxes/root/spacer_5.stl?v=04794665,../_stl/boxes/root/spacer_6.stl?v=72fd3944
   :height: 440px

.. raw:: html

   <p><a href="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b" data-stl-combine="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b,../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c,../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c,../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f,../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb,../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143,../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562,../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2,../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb,../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c,../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d,../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545,../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2,../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648,../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5,../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149,../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7,../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b,../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73,../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18,../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641,../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7,../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238,../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d,../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433,../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e,../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0,../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168,../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e,../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1,../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478,../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2,../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a,../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299,../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3,../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b,../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50,../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d,../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c,../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989,../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea,../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1,../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a,../_stl/boxes/root/spacer_2.stl?v=64e4c7e5,../_stl/boxes/root/spacer_3.stl?v=418d673c,../_stl/boxes/root/spacer_4.stl?v=49d3ef51,../_stl/boxes/root/spacer_5.stl?v=04794665,../_stl/boxes/root/spacer_6.stl?v=72fd3944" download="Root_full_packing.stl">⬇ Download Full Box Packing STL (<code>Root_full_packing.stl</code>)</a></p>

.. raw:: html

   <p><a href="../_pdf/boxes/root/Root_packing_guide.pdf?v=38ee7f98" download="Root_packing_guide.pdf">⬇ Download Packing Guide PDF (<code>Root_packing_guide.pdf</code>)</a> &nbsp;|&nbsp; <a href="../_pdf/boxes/root/Root_packing_guide.pdf?v=38ee7f98" target="_blank" rel="noopener">📄 Open in new tab</a></p>
   <details style="margin-bottom:1.2em">
     <summary style="cursor:pointer;font-weight:600">Preview Packing Guide PDF</summary>
     <iframe src="../_pdf/boxes/root/Root_packing_guide.pdf?v=38ee7f98" width="100%" height="580px" style="border:1px solid #ccc;border-radius:4px;margin-top:0.5em"></iframe>
   </details>

Parts Overview
--------------

- **3-D Printed Parts**: 21 bodies, 21 lids, 6 spacers (48 total)
- **Boards & Non-Printed Components**: 1
- **Counted Game Pieces**: 337

.. list-table::
   :header-rows: 1
   :widths: 22 18 17 15 28

   * - Box / Component
     - Type
     - Dimensions (W × L × H)
     - Packed Position
     - Pieces / Contents
   * - :ref:`BaseCardBox <box-root-basecardbox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 98.5 × 39 mm``
     - ``(79.875, 0, 28)``
     - 54x Shared Deck Cards, Cards
   * - :ref:`ErieCardBox <box-root-eriecardbox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 98.5 × 8.6 mm``
     - ``(0, 0, 28)``
     - 6x Eyrie Leader & Vizier Cards, Cards
   * - :ref:`VagabondCardBox <box-root-vagabondcardbox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 98.5 × 19.4 mm``
     - ``(0, 0, 36.6)``
     - 21x Vagabond Quest & Character Cards, Cards
   * - :ref:`OverviewCardBox <box-root-overviewcardbox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 98.5 × 11 mm``
     - ``(0, 0, 56)``
     - 6x Faction Overview Cards, Cards
   * - :ref:`ItemsBoxBottom <box-root-itemsboxbottom>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 103.5 × 10 mm``
     - ``(0, 158.333, 28)``
     - 12x Vagabond Starting & Craftable Items, 8x Ruin Items
   * - :ref:`ItemsBoxMiddle <box-root-itemsboxmiddle>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 103.5 × 9 mm``
     - ``(0, 158.333, 38)``
     - 12x Vagabond Starting & Craftable Items, 4x Ruin Items
   * - :ref:`ItemsBoxWinter <box-root-itemsboxwinter>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 103.5 × 9 mm``
     - ``(0, 158.333, 47)``
     - 12x Winter Clearing Markers
   * - :ref:`ItemsBoxExtras <box-root-itemsboxextras>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 103.5 × 11 mm``
     - ``(0, 158.333, 56)``
     - 8x Extra Scenario Tokens
   * - :ref:`MarquisBoxBottom <box-root-marquisboxbottom>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``106.5 × 59.833 × 26.5 mm``
     - ``(0, 98.5, 28)``
     - 25x Marquise Warriors
   * - :ref:`MarquisBoxTop <box-root-marquisboxtop>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``106.5 × 59.833 × 12.5 mm``
     - ``(0, 98.5, 54.5)``
     - 8x Marquise Wood Tokens, 6x Marquise Sawmills, 6x Marquise Workshops, 6x Marquise Recruiters, 1x Marquise Keep Token, 1x Marquise Score Marker
   * - :ref:`ErieBoxBottom <box-root-erieboxbottom>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``106.5 × 59.833 × 24.5 mm``
     - ``(106.5, 158.333, 28)``
     - 20x Eyrie Warriors
   * - :ref:`ErieBoxTop <box-root-erieboxtop>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 59.833 × 14.5 mm``
     - ``(53.25, 218.166, 52.5)``
     - 7x Eyrie Roosts, 1x Eyrie Score Marker
   * - :ref:`AllianceBoxBottom <box-root-allianceboxbottom>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``53.25 × 59.833 × 24.5 mm``
     - ``(53.25, 218.166, 28)``
     - 10x Woodland Alliance Warriors
   * - :ref:`AllianceBoxTop <box-root-allianceboxtop>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 59.833 × 14.5 mm``
     - ``(106.5, 158.333, 52.5)``
     - 10x Woodland Alliance Sympathy Tokens, 3x Woodland Alliance Bases, 1x Woodland Alliance Score Marker
   * - :ref:`LizardBoxBottom <box-root-lizardboxbottom>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``106.5 × 59.833 × 26.5 mm``
     - ``(106.5, 98.5, 28)``
     - 25x Lizard Cult Warriors
   * - :ref:`LizardBoxTop <box-root-lizardboxtop>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 59.833 × 12.5 mm``
     - ``(106.5, 98.5, 54.5)``
     - 15x Lizard Cult Gardens, 1x Lizard Cult Outcast Marker, 1x Lizard Cult Lost Souls Marker, 1x Lizard Cult Score Marker
   * - :ref:`RiverfolkBoxBottom <box-root-riverfolkboxbottom>`
     - :ref:`BoxType.CAP <box-type-cap>`
     - ``53.25 × 59.833 × 26.5 mm``
     - ``(106.5, 218.166, 40.5)``
     - 15x Riverfolk Warriors
   * - :ref:`RiverfolkBoxTop <box-root-riverfolkboxtop>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``79.875 × 59.833 × 12.5 mm``
     - ``(106.5, 218.166, 28)``
     - 9x Riverfolk Trade Posts, 3x Riverfolk Glass Gems, 1x Riverfolk Score Marker
   * - :ref:`VagabondBox <box-root-vagabondbox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 59.833 × 19.5 mm``
     - ``(159.75, 0, 28)``
     - 1x Vagabond Meeples, 1x Vagabond Score Markers, 6x Vagabond Relationship Markers
   * - :ref:`VagabondBox2 <box-root-vagabondbox2>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 59.833 × 19.5 mm``
     - ``(159.75, 0, 47.5)``
     - 1x Vagabond Meeples, 1x Vagabond Score Markers, 6x Vagabond Relationship Markers
   * - :ref:`DiceBox <box-root-dicebox>`
     - :ref:`BoxType.SLIDING <box-type-sliding>`
     - ``53.25 × 59.833 × 39 mm``
     - ``(53.25, 158.333, 28)``
     - 2x Combat Dice
   * - :ref:`spacer_1 <spacer-root-spacer_1>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``54.25 × 119.667 × 14.5 mm``
     - ``(159.75, 158.333, 52.5)``
     - Printed spacer tray
   * - :ref:`spacer_2 <spacer-root-spacer_2>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``54.25 × 38.667 × 39 mm``
     - ``(159.75, 59.833, 28)``
     - Printed spacer tray
   * - :ref:`spacer_3 <spacer-root-spacer_3>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``27.625 × 59.834 × 24.5 mm``
     - ``(186.375, 218.166, 28)``
     - Printed spacer tray
   * - :ref:`spacer_4 <spacer-root-spacer_4>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``53.25 × 16.167 × 39 mm``
     - ``(0, 261.833, 28)``
     - Printed spacer tray
   * - :ref:`spacer_5 <spacer-root-spacer_5>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``27.625 × 59.833 × 12.5 mm``
     - ``(186.375, 98.5, 54.5)``
     - Printed spacer tray
   * - :ref:`spacer_6 <spacer-root-spacer_6>`
     - :ref:`BoxType.NO_LID <box-type-no-lid>` (spacer)
     - ``26.625 × 59.834 × 12 mm``
     - ``(159.75, 218.166, 40.5)``
     - Printed spacer tray
   * - Map & Faction Boards
     - Board / Non-Printed
     - ``214 × 278 × 28 mm``
     - ``(0, 0, 0)``
     - 1x Map & Faction Boards (Folded map board, faction boards, and rulebooks in bottom bay)

Component Checklist
-------------------

All **344** pieces across **37** component types accounted for:

.. list-table::
   :header-rows: 1
   :widths: 12 38 50

   * - Count
     - Component / Tile
     - Packed In
   * - 1
     - Main Map Board
     - Map & Faction Boards (Folded map board, faction boards, and rulebooks in bottom bay)
   * - 6
     - Faction Boards
     - Map & Faction Boards (Folded map board, faction boards, and rulebooks in bottom bay)
   * - 25
     - Marquise Warriors
     - MarquisBoxBottom
   * - 8
     - Marquise Wood Tokens
     - MarquisBoxTop
   * - 6
     - Marquise Sawmills
     - MarquisBoxTop
   * - 6
     - Marquise Workshops
     - MarquisBoxTop
   * - 6
     - Marquise Recruiters
     - MarquisBoxTop
   * - 1
     - Marquise Keep Token
     - MarquisBoxTop
   * - 1
     - Marquise Score Marker
     - MarquisBoxTop
   * - 15
     - Riverfolk Warriors
     - RiverfolkBoxBottom
   * - 9
     - Riverfolk Trade Posts
     - RiverfolkBoxTop
   * - 3
     - Riverfolk Glass Gems
     - RiverfolkBoxTop
   * - 1
     - Riverfolk Score Marker
     - RiverfolkBoxTop
   * - 54
     - Shared Deck Cards
     - BaseCardBox
   * - 6
     - Faction Overview Cards
     - OverviewCardBox
   * - 6
     - Eyrie Leader & Vizier Cards
     - ErieCardBox
   * - 20
     - Eyrie Warriors
     - ErieBoxBottom
   * - 7
     - Eyrie Roosts
     - ErieBoxTop
   * - 1
     - Eyrie Score Marker
     - ErieBoxTop
   * - 24
     - Vagabond Starting & Craftable Items
     - ItemsBoxBottom (12), ItemsBoxMiddle (12)
   * - 12
     - Ruin Items
     - ItemsBoxBottom (8), ItemsBoxMiddle (4)
   * - 12
     - Winter Clearing Markers
     - ItemsBoxWinter
   * - 8
     - Extra Scenario Tokens
     - ItemsBoxExtras
   * - 2
     - Combat Dice
     - DiceBox
   * - 10
     - Woodland Alliance Warriors
     - AllianceBoxBottom
   * - 10
     - Woodland Alliance Sympathy Tokens
     - AllianceBoxTop
   * - 3
     - Woodland Alliance Bases
     - AllianceBoxTop
   * - 1
     - Woodland Alliance Score Marker
     - AllianceBoxTop
   * - 21
     - Vagabond Quest & Character Cards
     - VagabondCardBox
   * - 2
     - Vagabond Meeples
     - VagabondBox (1), VagabondBox2 (1)
   * - 2
     - Vagabond Score Markers
     - VagabondBox (1), VagabondBox2 (1)
   * - 12
     - Vagabond Relationship Markers
     - VagabondBox (6), VagabondBox2 (6)
   * - 25
     - Lizard Cult Warriors
     - LizardBoxBottom
   * - 15
     - Lizard Cult Gardens
     - LizardBoxTop
   * - 1
     - Lizard Cult Outcast Marker
     - LizardBoxTop
   * - 1
     - Lizard Cult Lost Souls Marker
     - LizardBoxTop
   * - 1
     - Lizard Cult Score Marker
     - LizardBoxTop

Individual Boxes & Parts
------------------------

.. _box-root-basecardbox:

BaseCardBox
^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 98.5 × 39 mm``
- **Packed Position**: ``(79.875, 0, 28)``
- **Pieces / Contents**: 54x Shared Deck Cards, Cards
- **Compartments (1)**: ``Cards`` (75.875 × 94.5 mm)

**Assembled Box (BaseCardBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b,../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b" data-stl-combine="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b,../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c" download="BaseCardBox_assembled.stl">⬇ Download Assembled BaseCardBox STL (<code>BaseCardBox_assembled.stl</code>)</a></p>

**Part: BaseCardBox Body**

.. stl:: ../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/BaseCardBox_body.stl?v=1c13d59b" download="BaseCardBox_body.stl">⬇ Download BaseCardBox Body STL (<code>BaseCardBox_body.stl</code>)</a></p>

**Part: BaseCardBox Lid**

.. stl:: ../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/BaseCardBox_lid.stl?v=1d3e850c" download="BaseCardBox_lid.stl">⬇ Download BaseCardBox Lid STL (<code>BaseCardBox_lid.stl</code>)</a></p>

.. _box-root-eriecardbox:

ErieCardBox
^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 98.5 × 8.6 mm``
- **Packed Position**: ``(0, 0, 28)``
- **Pieces / Contents**: 6x Eyrie Leader & Vizier Cards, Cards
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``flat (bottom of stack)``, top ``pyramids=2``
- **Compartments (1)**: ``Cards`` (75.875 × 94.5 mm)

**Assembled Box (ErieCardBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c,../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c" data-stl-combine="../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c,../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f" download="ErieCardBox_assembled.stl">⬇ Download Assembled ErieCardBox STL (<code>ErieCardBox_assembled.stl</code>)</a></p>

**Part: ErieCardBox Body**

.. stl:: ../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieCardBox_body.stl?v=5dd5ee4c" download="ErieCardBox_body.stl">⬇ Download ErieCardBox Body STL (<code>ErieCardBox_body.stl</code>)</a></p>

**Part: ErieCardBox Lid**

.. stl:: ../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieCardBox_lid.stl?v=3411106f" download="ErieCardBox_lid.stl">⬇ Download ErieCardBox Lid STL (<code>ErieCardBox_lid.stl</code>)</a></p>

.. _box-root-vagabondcardbox:

VagabondCardBox
^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 98.5 × 19.4 mm``
- **Packed Position**: ``(0, 0, 36.6)``
- **Pieces / Contents**: 21x Vagabond Quest & Character Cards, Cards
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=2``, top ``pyramids=3``
- **Compartments (1)**: ``Cards`` (75.875 × 94.5 mm)

**Assembled Box (VagabondCardBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb,../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb" data-stl-combine="../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb,../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143" download="VagabondCardBox_assembled.stl">⬇ Download Assembled VagabondCardBox STL (<code>VagabondCardBox_assembled.stl</code>)</a></p>

**Part: VagabondCardBox Body**

.. stl:: ../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondCardBox_body.stl?v=285342cb" download="VagabondCardBox_body.stl">⬇ Download VagabondCardBox Body STL (<code>VagabondCardBox_body.stl</code>)</a></p>

**Part: VagabondCardBox Lid**

.. stl:: ../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondCardBox_lid.stl?v=7ff47143" download="VagabondCardBox_lid.stl">⬇ Download VagabondCardBox Lid STL (<code>VagabondCardBox_lid.stl</code>)</a></p>

.. _box-root-overviewcardbox:

OverviewCardBox
^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 98.5 × 11 mm``
- **Packed Position**: ``(0, 0, 56)``
- **Pieces / Contents**: 6x Faction Overview Cards, Cards
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=3``, top ``flat (top of stack)``
- **Compartments (1)**: ``Cards`` (75.875 × 94.5 mm)

**Assembled Box (OverviewCardBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562,../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562" data-stl-combine="../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562,../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2" download="OverviewCardBox_assembled.stl">⬇ Download Assembled OverviewCardBox STL (<code>OverviewCardBox_assembled.stl</code>)</a></p>

**Part: OverviewCardBox Body**

.. stl:: ../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/OverviewCardBox_body.stl?v=82e88562" download="OverviewCardBox_body.stl">⬇ Download OverviewCardBox Body STL (<code>OverviewCardBox_body.stl</code>)</a></p>

**Part: OverviewCardBox Lid**

.. stl:: ../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/OverviewCardBox_lid.stl?v=725fb1e2" download="OverviewCardBox_lid.stl">⬇ Download OverviewCardBox Lid STL (<code>OverviewCardBox_lid.stl</code>)</a></p>

.. _box-root-itemsboxbottom:

ItemsBoxBottom
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 103.5 × 10 mm``
- **Packed Position**: ``(0, 158.333, 28)``
- **Pieces / Contents**: 12x Vagabond Starting & Craftable Items, 8x Ruin Items
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``flat (bottom of stack)``, top ``pyramids=2``
- **Compartments (1)**: ``Items`` (D=6 mm, 20 elements)

**Assembled Box (ItemsBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb,../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb" data-stl-combine="../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb,../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c" download="ItemsBoxBottom_assembled.stl">⬇ Download Assembled ItemsBoxBottom STL (<code>ItemsBoxBottom_assembled.stl</code>)</a></p>

**Part: ItemsBoxBottom Body**

.. stl:: ../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxBottom_body.stl?v=4a6fe3eb" download="ItemsBoxBottom_body.stl">⬇ Download ItemsBoxBottom Body STL (<code>ItemsBoxBottom_body.stl</code>)</a></p>

**Part: ItemsBoxBottom Lid**

.. stl:: ../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxBottom_lid.stl?v=e38b588c" download="ItemsBoxBottom_lid.stl">⬇ Download ItemsBoxBottom Lid STL (<code>ItemsBoxBottom_lid.stl</code>)</a></p>

.. _box-root-itemsboxmiddle:

ItemsBoxMiddle
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 103.5 × 9 mm``
- **Packed Position**: ``(0, 158.333, 38)``
- **Pieces / Contents**: 12x Vagabond Starting & Craftable Items, 4x Ruin Items
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=2``, top ``pyramids=3``
- **Compartments (1)**: ``Items`` (D=5 mm, 18 elements)

**Assembled Box (ItemsBoxMiddle — Body + Lid)**

.. stl:: ../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d,../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d" data-stl-combine="../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d,../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545" download="ItemsBoxMiddle_assembled.stl">⬇ Download Assembled ItemsBoxMiddle STL (<code>ItemsBoxMiddle_assembled.stl</code>)</a></p>

**Part: ItemsBoxMiddle Body**

.. stl:: ../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxMiddle_body.stl?v=ca9d4a8d" download="ItemsBoxMiddle_body.stl">⬇ Download ItemsBoxMiddle Body STL (<code>ItemsBoxMiddle_body.stl</code>)</a></p>

**Part: ItemsBoxMiddle Lid**

.. stl:: ../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxMiddle_lid.stl?v=13e3f545" download="ItemsBoxMiddle_lid.stl">⬇ Download ItemsBoxMiddle Lid STL (<code>ItemsBoxMiddle_lid.stl</code>)</a></p>

.. _box-root-itemsboxwinter:

ItemsBoxWinter
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 103.5 × 9 mm``
- **Packed Position**: ``(0, 158.333, 47)``
- **Pieces / Contents**: 12x Winter Clearing Markers
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=3``, top ``pyramids=(2, 3, 3, 2)``
- **Compartments (1)**: ``WinterTokens`` (D=5 mm, 24 elements)

**Assembled Box (ItemsBoxWinter — Body + Lid)**

.. stl:: ../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2,../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2" data-stl-combine="../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2,../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648" download="ItemsBoxWinter_assembled.stl">⬇ Download Assembled ItemsBoxWinter STL (<code>ItemsBoxWinter_assembled.stl</code>)</a></p>

**Part: ItemsBoxWinter Body**

.. stl:: ../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxWinter_body.stl?v=12153cf2" download="ItemsBoxWinter_body.stl">⬇ Download ItemsBoxWinter Body STL (<code>ItemsBoxWinter_body.stl</code>)</a></p>

**Part: ItemsBoxWinter Lid**

.. stl:: ../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxWinter_lid.stl?v=f92fb648" download="ItemsBoxWinter_lid.stl">⬇ Download ItemsBoxWinter Lid STL (<code>ItemsBoxWinter_lid.stl</code>)</a></p>

.. _box-root-itemsboxextras:

ItemsBoxExtras
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 103.5 × 11 mm``
- **Packed Position**: ``(0, 158.333, 56)``
- **Pieces / Contents**: 8x Extra Scenario Tokens
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=(2, 3, 3, 2)``, top ``flat (top of stack)``
- **Compartments (1)**: ``Extras`` (D=7 mm, 16 elements)

**Assembled Box (ItemsBoxExtras — Body + Lid)**

.. stl:: ../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5,../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5" data-stl-combine="../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5,../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149" download="ItemsBoxExtras_assembled.stl">⬇ Download Assembled ItemsBoxExtras STL (<code>ItemsBoxExtras_assembled.stl</code>)</a></p>

**Part: ItemsBoxExtras Body**

.. stl:: ../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxExtras_body.stl?v=2a629cf5" download="ItemsBoxExtras_body.stl">⬇ Download ItemsBoxExtras Body STL (<code>ItemsBoxExtras_body.stl</code>)</a></p>

**Part: ItemsBoxExtras Lid**

.. stl:: ../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ItemsBoxExtras_lid.stl?v=ba403149" download="ItemsBoxExtras_lid.stl">⬇ Download ItemsBoxExtras Lid STL (<code>ItemsBoxExtras_lid.stl</code>)</a></p>

.. _box-root-marquisboxbottom:

MarquisBoxBottom
^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``106.5 × 59.833 × 26.5 mm``
- **Packed Position**: ``(0, 98.5, 28)``
- **Pieces / Contents**: 25x Marquise Warriors
- **Compartments (1)**: ``Warriors`` (7 elements)

**Assembled Box (MarquisBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7,../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7" data-stl-combine="../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7,../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b" download="MarquisBoxBottom_assembled.stl">⬇ Download Assembled MarquisBoxBottom STL (<code>MarquisBoxBottom_assembled.stl</code>)</a></p>

**Part: MarquisBoxBottom Body**

.. stl:: ../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxBottom_body.stl?v=062786e7" download="MarquisBoxBottom_body.stl">⬇ Download MarquisBoxBottom Body STL (<code>MarquisBoxBottom_body.stl</code>)</a></p>

**Part: MarquisBoxBottom Lid**

.. stl:: ../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxBottom_lid.stl?v=b133397b" download="MarquisBoxBottom_lid.stl">⬇ Download MarquisBoxBottom Lid STL (<code>MarquisBoxBottom_lid.stl</code>)</a></p>

.. _box-root-marquisboxtop:

MarquisBoxTop
^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``106.5 × 59.833 × 12.5 mm``
- **Packed Position**: ``(0, 98.5, 54.5)``
- **Pieces / Contents**: 8x Marquise Wood Tokens, 6x Marquise Sawmills, 6x Marquise Workshops, 6x Marquise Recruiters, 1x Marquise Keep Token, 1x Marquise Score Marker
- **Compartments (1)**: ``WoodAndBuildings`` (20 elements)

**Assembled Box (MarquisBoxTop — Body + Lid)**

.. stl:: ../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73,../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73" data-stl-combine="../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73,../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18" download="MarquisBoxTop_assembled.stl">⬇ Download Assembled MarquisBoxTop STL (<code>MarquisBoxTop_assembled.stl</code>)</a></p>

**Part: MarquisBoxTop Body**

.. stl:: ../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxTop_body.stl?v=fc453e73" download="MarquisBoxTop_body.stl">⬇ Download MarquisBoxTop Body STL (<code>MarquisBoxTop_body.stl</code>)</a></p>

**Part: MarquisBoxTop Lid**

.. stl:: ../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/MarquisBoxTop_lid.stl?v=5b5b9d18" download="MarquisBoxTop_lid.stl">⬇ Download MarquisBoxTop Lid STL (<code>MarquisBoxTop_lid.stl</code>)</a></p>

.. _box-root-erieboxbottom:

ErieBoxBottom
^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``106.5 × 59.833 × 24.5 mm``
- **Packed Position**: ``(106.5, 158.333, 28)``
- **Pieces / Contents**: 20x Eyrie Warriors
- **Compartments (1)**: ``Warriors`` (5 elements)

**Assembled Box (ErieBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641,../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641" data-stl-combine="../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641,../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7" download="ErieBoxBottom_assembled.stl">⬇ Download Assembled ErieBoxBottom STL (<code>ErieBoxBottom_assembled.stl</code>)</a></p>

**Part: ErieBoxBottom Body**

.. stl:: ../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxBottom_body.stl?v=4364b641" download="ErieBoxBottom_body.stl">⬇ Download ErieBoxBottom Body STL (<code>ErieBoxBottom_body.stl</code>)</a></p>

**Part: ErieBoxBottom Lid**

.. stl:: ../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxBottom_lid.stl?v=1cb001b7" download="ErieBoxBottom_lid.stl">⬇ Download ErieBoxBottom Lid STL (<code>ErieBoxBottom_lid.stl</code>)</a></p>

.. _box-root-erieboxtop:

ErieBoxTop
^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 59.833 × 14.5 mm``
- **Packed Position**: ``(53.25, 218.166, 52.5)``
- **Pieces / Contents**: 7x Eyrie Roosts, 1x Eyrie Score Marker
- **Compartments (1)**: ``Roosts`` (6 elements)

**Assembled Box (ErieBoxTop — Body + Lid)**

.. stl:: ../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238,../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238" data-stl-combine="../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238,../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d" download="ErieBoxTop_assembled.stl">⬇ Download Assembled ErieBoxTop STL (<code>ErieBoxTop_assembled.stl</code>)</a></p>

**Part: ErieBoxTop Body**

.. stl:: ../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxTop_body.stl?v=2906f238" download="ErieBoxTop_body.stl">⬇ Download ErieBoxTop Body STL (<code>ErieBoxTop_body.stl</code>)</a></p>

**Part: ErieBoxTop Lid**

.. stl:: ../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/ErieBoxTop_lid.stl?v=f8ed7a6d" download="ErieBoxTop_lid.stl">⬇ Download ErieBoxTop Lid STL (<code>ErieBoxTop_lid.stl</code>)</a></p>

.. _box-root-allianceboxbottom:

AllianceBoxBottom
^^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``53.25 × 59.833 × 24.5 mm``
- **Packed Position**: ``(53.25, 218.166, 28)``
- **Pieces / Contents**: 10x Woodland Alliance Warriors
- **Compartments (1)**: ``Warriors`` (5 elements)

**Assembled Box (AllianceBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433,../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433" data-stl-combine="../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433,../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e" download="AllianceBoxBottom_assembled.stl">⬇ Download Assembled AllianceBoxBottom STL (<code>AllianceBoxBottom_assembled.stl</code>)</a></p>

**Part: AllianceBoxBottom Body**

.. stl:: ../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxBottom_body.stl?v=3e840433" download="AllianceBoxBottom_body.stl">⬇ Download AllianceBoxBottom Body STL (<code>AllianceBoxBottom_body.stl</code>)</a></p>

**Part: AllianceBoxBottom Lid**

.. stl:: ../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxBottom_lid.stl?v=7cddcf2e" download="AllianceBoxBottom_lid.stl">⬇ Download AllianceBoxBottom Lid STL (<code>AllianceBoxBottom_lid.stl</code>)</a></p>

.. _box-root-allianceboxtop:

AllianceBoxTop
^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 59.833 × 14.5 mm``
- **Packed Position**: ``(106.5, 158.333, 52.5)``
- **Pieces / Contents**: 10x Woodland Alliance Sympathy Tokens, 3x Woodland Alliance Bases, 1x Woodland Alliance Score Marker
- **Compartments (1)**: ``BasesAndSympathy`` (8 elements)

**Assembled Box (AllianceBoxTop — Body + Lid)**

.. stl:: ../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0,../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0" data-stl-combine="../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0,../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168" download="AllianceBoxTop_assembled.stl">⬇ Download Assembled AllianceBoxTop STL (<code>AllianceBoxTop_assembled.stl</code>)</a></p>

**Part: AllianceBoxTop Body**

.. stl:: ../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxTop_body.stl?v=425fdbf0" download="AllianceBoxTop_body.stl">⬇ Download AllianceBoxTop Body STL (<code>AllianceBoxTop_body.stl</code>)</a></p>

**Part: AllianceBoxTop Lid**

.. stl:: ../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/AllianceBoxTop_lid.stl?v=916f4168" download="AllianceBoxTop_lid.stl">⬇ Download AllianceBoxTop Lid STL (<code>AllianceBoxTop_lid.stl</code>)</a></p>

.. _box-root-lizardboxbottom:

LizardBoxBottom
^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``106.5 × 59.833 × 26.5 mm``
- **Packed Position**: ``(106.5, 98.5, 28)``
- **Pieces / Contents**: 25x Lizard Cult Warriors
- **Compartments (1)**: ``Warriors`` (26 elements)

**Assembled Box (LizardBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e,../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e" data-stl-combine="../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e,../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1" download="LizardBoxBottom_assembled.stl">⬇ Download Assembled LizardBoxBottom STL (<code>LizardBoxBottom_assembled.stl</code>)</a></p>

**Part: LizardBoxBottom Body**

.. stl:: ../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxBottom_body.stl?v=88d7264e" download="LizardBoxBottom_body.stl">⬇ Download LizardBoxBottom Body STL (<code>LizardBoxBottom_body.stl</code>)</a></p>

**Part: LizardBoxBottom Lid**

.. stl:: ../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxBottom_lid.stl?v=56be1cb1" download="LizardBoxBottom_lid.stl">⬇ Download LizardBoxBottom Lid STL (<code>LizardBoxBottom_lid.stl</code>)</a></p>

.. _box-root-lizardboxtop:

LizardBoxTop
^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 59.833 × 12.5 mm``
- **Packed Position**: ``(106.5, 98.5, 54.5)``
- **Pieces / Contents**: 15x Lizard Cult Gardens, 1x Lizard Cult Outcast Marker, 1x Lizard Cult Lost Souls Marker, 1x Lizard Cult Score Marker
- **Compartments (1)**: ``Gardens`` (12 elements)

**Assembled Box (LizardBoxTop — Body + Lid)**

.. stl:: ../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478,../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478" data-stl-combine="../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478,../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2" download="LizardBoxTop_assembled.stl">⬇ Download Assembled LizardBoxTop STL (<code>LizardBoxTop_assembled.stl</code>)</a></p>

**Part: LizardBoxTop Body**

.. stl:: ../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxTop_body.stl?v=ae71a478" download="LizardBoxTop_body.stl">⬇ Download LizardBoxTop Body STL (<code>LizardBoxTop_body.stl</code>)</a></p>

**Part: LizardBoxTop Lid**

.. stl:: ../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/LizardBoxTop_lid.stl?v=7f539dc2" download="LizardBoxTop_lid.stl">⬇ Download LizardBoxTop Lid STL (<code>LizardBoxTop_lid.stl</code>)</a></p>

.. _box-root-riverfolkboxbottom:

RiverfolkBoxBottom
^^^^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.CAP <box-type-cap>`
- **Outer Dimensions**: ``53.25 × 59.833 × 26.5 mm``
- **Packed Position**: ``(106.5, 218.166, 40.5)``
- **Pieces / Contents**: 15x Riverfolk Warriors
- **Compartments (1)**: ``Warriors`` (7 elements)

**Assembled Box (RiverfolkBoxBottom — Body + Lid)**

.. stl:: ../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a,../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a" data-stl-combine="../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a,../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299" download="RiverfolkBoxBottom_assembled.stl">⬇ Download Assembled RiverfolkBoxBottom STL (<code>RiverfolkBoxBottom_assembled.stl</code>)</a></p>

**Part: RiverfolkBoxBottom Body**

.. stl:: ../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxBottom_body.stl?v=ae61376a" download="RiverfolkBoxBottom_body.stl">⬇ Download RiverfolkBoxBottom Body STL (<code>RiverfolkBoxBottom_body.stl</code>)</a></p>

**Part: RiverfolkBoxBottom Lid**

.. stl:: ../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxBottom_lid.stl?v=291f1299" download="RiverfolkBoxBottom_lid.stl">⬇ Download RiverfolkBoxBottom Lid STL (<code>RiverfolkBoxBottom_lid.stl</code>)</a></p>

.. _box-root-riverfolkboxtop:

RiverfolkBoxTop
^^^^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``79.875 × 59.833 × 12.5 mm``
- **Packed Position**: ``(106.5, 218.166, 28)``
- **Pieces / Contents**: 9x Riverfolk Trade Posts, 3x Riverfolk Glass Gems, 1x Riverfolk Score Marker
- **Compartments (1)**: ``TradePosts`` (14 elements)

**Assembled Box (RiverfolkBoxTop — Body + Lid)**

.. stl:: ../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3,../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3" data-stl-combine="../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3,../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b" download="RiverfolkBoxTop_assembled.stl">⬇ Download Assembled RiverfolkBoxTop STL (<code>RiverfolkBoxTop_assembled.stl</code>)</a></p>

**Part: RiverfolkBoxTop Body**

.. stl:: ../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxTop_body.stl?v=4186bab3" download="RiverfolkBoxTop_body.stl">⬇ Download RiverfolkBoxTop Body STL (<code>RiverfolkBoxTop_body.stl</code>)</a></p>

**Part: RiverfolkBoxTop Lid**

.. stl:: ../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/RiverfolkBoxTop_lid.stl?v=5ccb949b" download="RiverfolkBoxTop_lid.stl">⬇ Download RiverfolkBoxTop Lid STL (<code>RiverfolkBoxTop_lid.stl</code>)</a></p>

.. _box-root-vagabondbox:

VagabondBox
^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 59.833 × 19.5 mm``
- **Packed Position**: ``(159.75, 0, 28)``
- **Pieces / Contents**: 1x Vagabond Meeples, 1x Vagabond Score Markers, 6x Vagabond Relationship Markers
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``flat (bottom of stack)``, top ``pyramids=2``
- **Compartments (1)**: ``ItemsAndScore`` (7 elements)

**Assembled Box (VagabondBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50,../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50" data-stl-combine="../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50,../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d" download="VagabondBox_assembled.stl">⬇ Download Assembled VagabondBox STL (<code>VagabondBox_assembled.stl</code>)</a></p>

**Part: VagabondBox Body**

.. stl:: ../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox_body.stl?v=e0580f50" download="VagabondBox_body.stl">⬇ Download VagabondBox Body STL (<code>VagabondBox_body.stl</code>)</a></p>

**Part: VagabondBox Lid**

.. stl:: ../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox_lid.stl?v=f948459d" download="VagabondBox_lid.stl">⬇ Download VagabondBox Lid STL (<code>VagabondBox_lid.stl</code>)</a></p>

.. _box-root-vagabondbox2:

VagabondBox2
^^^^^^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 59.833 × 19.5 mm``
- **Packed Position**: ``(159.75, 0, 47.5)``
- **Pieces / Contents**: 1x Vagabond Meeples, 1x Vagabond Score Markers, 6x Vagabond Relationship Markers
- **Stackable Mode**: ``StackableMode.PYRAMIDS``
- **Stacking Order Key**: bottom ``pyramids=2``, top ``flat (top of stack)``
- **Compartments (1)**: ``ItemsAndScore`` (7 elements)

**Assembled Box (VagabondBox2 — Body + Lid)**

.. stl:: ../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c,../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c" data-stl-combine="../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c,../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989" download="VagabondBox2_assembled.stl">⬇ Download Assembled VagabondBox2 STL (<code>VagabondBox2_assembled.stl</code>)</a></p>

**Part: VagabondBox2 Body**

.. stl:: ../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox2_body.stl?v=b1390f4c" download="VagabondBox2_body.stl">⬇ Download VagabondBox2 Body STL (<code>VagabondBox2_body.stl</code>)</a></p>

**Part: VagabondBox2 Lid**

.. stl:: ../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/VagabondBox2_lid.stl?v=0fcaa989" download="VagabondBox2_lid.stl">⬇ Download VagabondBox2 Lid STL (<code>VagabondBox2_lid.stl</code>)</a></p>

.. _box-root-dicebox:

DiceBox
^^^^^^^

- **Box Type**: :ref:`BoxType.SLIDING <box-type-sliding>`
- **Outer Dimensions**: ``53.25 × 59.833 × 39 mm``
- **Packed Position**: ``(53.25, 158.333, 28)``
- **Pieces / Contents**: 2x Combat Dice
- **Compartments (1)**: ``Dice`` (3 elements)

**Assembled Box (DiceBox — Body + Lid)**

.. stl:: ../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea,../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1
   :height: 320px

.. raw:: html

   <p><a href="../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea" data-stl-combine="../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea,../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1" download="DiceBox_assembled.stl">⬇ Download Assembled DiceBox STL (<code>DiceBox_assembled.stl</code>)</a></p>

**Part: DiceBox Body**

.. stl:: ../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/DiceBox_body.stl?v=e1fd88ea" download="DiceBox_body.stl">⬇ Download DiceBox Body STL (<code>DiceBox_body.stl</code>)</a></p>

**Part: DiceBox Lid**

.. stl:: ../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/DiceBox_lid.stl?v=74aa1ca1" download="DiceBox_lid.stl">⬇ Download DiceBox Lid STL (<code>DiceBox_lid.stl</code>)</a></p>

Spacer Trays
------------

.. _spacer-root-spacer_1:

spacer_1
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``54.25 × 119.667 × 14.5 mm``
- **Packed Position**: ``(159.75, 158.333, 52.5)``

.. stl:: ../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_1.stl?v=e6ca2e7a" download="spacer_1.stl">⬇ Download spacer_1 STL (<code>spacer_1.stl</code>)</a></p>

.. _spacer-root-spacer_2:

spacer_2
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``54.25 × 38.667 × 39 mm``
- **Packed Position**: ``(159.75, 59.833, 28)``

.. stl:: ../_stl/boxes/root/spacer_2.stl?v=64e4c7e5
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_2.stl?v=64e4c7e5" download="spacer_2.stl">⬇ Download spacer_2 STL (<code>spacer_2.stl</code>)</a></p>

.. _spacer-root-spacer_3:

spacer_3
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``27.625 × 59.834 × 24.5 mm``
- **Packed Position**: ``(186.375, 218.166, 28)``

.. stl:: ../_stl/boxes/root/spacer_3.stl?v=418d673c
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_3.stl?v=418d673c" download="spacer_3.stl">⬇ Download spacer_3 STL (<code>spacer_3.stl</code>)</a></p>

.. _spacer-root-spacer_4:

spacer_4
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``53.25 × 16.167 × 39 mm``
- **Packed Position**: ``(0, 261.833, 28)``

.. stl:: ../_stl/boxes/root/spacer_4.stl?v=49d3ef51
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_4.stl?v=49d3ef51" download="spacer_4.stl">⬇ Download spacer_4 STL (<code>spacer_4.stl</code>)</a></p>

.. _spacer-root-spacer_5:

spacer_5
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``27.625 × 59.833 × 12.5 mm``
- **Packed Position**: ``(186.375, 98.5, 54.5)``

.. stl:: ../_stl/boxes/root/spacer_5.stl?v=04794665
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_5.stl?v=04794665" download="spacer_5.stl">⬇ Download spacer_5 STL (<code>spacer_5.stl</code>)</a></p>

.. _spacer-root-spacer_6:

spacer_6
^^^^^^^^

- **Type**: :ref:`BoxType.NO_LID <box-type-no-lid>` filler spacer tray
- **Outer Dimensions**: ``26.625 × 59.834 × 12 mm``
- **Packed Position**: ``(159.75, 218.166, 40.5)``

.. stl:: ../_stl/boxes/root/spacer_6.stl?v=72fd3944
   :height: 280px

.. raw:: html

   <p><a href="../_stl/boxes/root/spacer_6.stl?v=72fd3944" download="spacer_6.stl">⬇ Download spacer_6 STL (<code>spacer_6.stl</code>)</a></p>
