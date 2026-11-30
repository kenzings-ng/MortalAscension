# ASH-B03 · Molten lava v3

81 logical tiles, 324 opaque RGB frames at 64×64. The interior bank has 12 interchangeable bases, a bubbling vent, a hot-core variation and 51 pieces for seven connected currents. The shoreline has all 16 TL/TR/BL/BR masks, four frames each. Bit 0 denotes ash.

[Animated pool](pool-2x.gif) · [Full scene](scene-anim.gif) · [Asset gallery](../review.html) · [Frame and placement manifest](manifest.json)

## Flipbook and placement

The preview uses 180 ms per frame for a 720 ms loop. Play all neighbours on the same phase. The owner approved v3 and the _F01–_F04 filename suffixes on 2026-11-30 (“Duyệt cả hai”). UE import, playback speed in game and the surrounding dynamic lights await engine review.

A–L, the vent and the hot core fit any neutral lava edge. Place each LAVARUN assembly using its zero-based cell coordinates. The manifest lists edge IDs clockwise from the top. Equal IDs and equal ordered corner materials define legal joins. Exterior edges of each assembly fit the neutral bank and shoreline.

## Verification

Final run of `python -B scripts/verify_batch.py` exited 0. [Machine measurements](checks.json) · [Visual gate decisions tied to frame hashes](visual-review.json).

| Check | Result |
|---|---|
| Frame inventory, palette and opacity | 324 native RGB PNGs. Every pixel belongs to the approved palette. The lava ramp uses the three newly approved colours plus orange-red and ember yellow. |
| Horizontal and vertical joins | 3,331 horizontal and 3,403 vertical ordered pairs per phase across the active batch. 3,290 per phase involve v3, or 13,160 across F01–F04. Zero mismatches. |
| Endpoints and rim | M0000 equals ash A in all four frames. M1111 equals lava A frame for frame. Ash colours and positions match the approved ash base at every visible ash pixel. Ash and cooled material masks and RGB values stay fixed across phases. |
| Shore thickness | 161 two-pixel, 431 three-pixel and 221 four-pixel samples at the F01 hot-side boundary. Measured in centred legal fixtures using rounded Euclidean distance to the nearest ash centre minus one pixel. Every measured width meets 2–5 px. |
| Heat coverage | Each of the 260 interior PNGs and four M1111 copies meets both thresholds. Minimum molten coverage is 99.15%. Maximum cooled coverage is 0.85%. The per-asset table gives each phase separately. |
| Clusters | Zero 1–2 px same-colour, 8-connected islands in 324 centred fixtures. All legal edge pairs also passed the two-singleton seam test. The approved geometry supplies four copies of a shared corner sample. |
| Flow and wrap | Each moving tile changes on every step. Wrap changes range from 0.58× to 1.34× the median of its three internal steps, within the stated 0.55–1.65× test. M0000 holds still. Temporal luminance correlation in the 8×8 field gives southeast shifts of (+3, +2), (+2, +2), (+2, +2), (+3, +2) native pixels in playback order, including the wrap. |
| Seven tileability checks | Exact horizontal/vertical joins and centred 3×3 fixtures passed. Visual review covered visible seams, edge brightness, continuity of large marks, repetition in the mixed field and variant mixing. The 8×8 field uses 59 distinct tiles, at most 3 placements of one tile. See the two straight-bank deductions below. |
| Motion details and heat hierarchy | Native filmstrips show three small boils per interior cell and five on the vent. The rim or cap breaks into a short splash. Two wider hot flows cross cell borders in the scene. The ash keeps its original neutral colours. |
| Preview assembly | Reassembled both families at 3×3 and 8×8 in all four phases. All exported field PNGs and all seven decoded GIFs agree pixel-for-pixel with the source frames at their specified nearest-neighbour scales, durations and infinite-loop settings. |
| Scene and protected assets | Same 14×10 corner grid and 140 cell positions. All 23 anchors and opaque prop footprints clear molten and cooled pixels in all four phases. Overlap is 0 pixels. 251 protected file hashes match, including the approved exports, placements and v1 archive. |
| Rejected C exports | All 80 files moved to Rejected/lava_v2_C. Their SHA-256 digests match the pre-move manifest and their old export paths are empty. |
| Aseprite | Live preflight twice returned bridgeConnected=true, pluginConnected=false, ready=false. The Aseprite validate pass is unchecked. |
| Gameplay camera | UE filtering, compression, mipmaps, depth, glow and flipbook playback are unchecked. Gate item 9 earns zero for every tile. |

During QA, F04 exposed a two-pixel disagreement at an outer cut. Sampling the same periodic border on both sides fixed it. A few isolated brown chips where slate met the lip were merged into adjacent cooled pixels. A corner-pool wrap that changed unusually little gained a local popping bubble. The final checks above include those cases.

## Asset gates and coverage

79 assets score 14/15 and 2 score 13/15. M0011 and M1100 lose item 10 because their shallow scallop becomes recognizable on consecutive straight-bank placements. All 81 meet the offline gate. The owner subsequently accepted all 81 tiles on 2026-11-30.

Gate positions follow the project order. 1. Camera · 2. Tileability · 3. Shape language · 4. Pixel density · 5. Clean clusters · 6. Locked palette · 7. Upper-left lighting · 8. Material read · 9. Gameplay camera read · 10. Designed variation · 11. Ground pivot · 12. Alpha / opacity · 13. Hard pixel edges · 14. Artifact check · 15. Scene style match.

P means pass, F means a visual deduction and U means unchecked. Percentages and changed-pixel counts follow playback order. The last change count measures F04→F01. The colour count is the union across four frames. The project colour-count bands are guidelines. The specified warm ramp intentionally leaves most interior tiles below the Special guideline of 10–20 colours. Variations use a 6–12 guideline and Wang tiles use 8–16.

| Tile (MA_TILE_ASH_ prefix) | Score | Gates 1–15 | Colours | Molten % F01–04 | Crust % F01–04 | Changed pixels per step |
|---|---:|---|---:|---|---|---|
| LAVA_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 679 / 634 / 630 / 694 |
| LAVA_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 699 / 712 / 688 / 792 |
| LAVA_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 587 / 527 / 537 / 581 |
| LAVA_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 476 / 408 / 420 / 491 |
| LAVA_E | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.58 / 99.58 / 99.58 / 99.58 | 0.42 / 0.42 / 0.42 / 0.42 | 609 / 501 / 580 / 567 |
| LAVA_F | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.68 / 99.68 / 99.68 / 99.66 | 0.32 / 0.32 / 0.32 / 0.34 | 596 / 578 / 558 / 604 |
| LAVA_G | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.80 / 99.80 / 99.80 / 99.80 | 0.20 / 0.20 / 0.20 / 0.20 | 637 / 528 / 549 / 602 |
| LAVA_H | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 564 / 547 / 527 / 583 |
| LAVA_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 678 / 687 / 665 / 732 |
| LAVA_J | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.76 / 99.76 / 99.76 / 99.76 | 0.24 / 0.24 / 0.24 / 0.24 | 686 / 547 / 658 / 630 |
| LAVA_K | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.85 / 99.85 / 99.85 / 99.85 | 0.15 / 0.15 / 0.15 / 0.15 | 524 / 487 / 490 / 592 |
| LAVA_L | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.34 / 99.32 / 99.34 / 99.22 | 0.66 / 0.68 / 0.66 / 0.78 | 721 / 676 / 702 / 745 |
| LAVAVENT_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.71 / 99.71 / 99.71 / 99.71 | 0.29 / 0.29 / 0.29 / 0.29 | 595 / 562 / 564 / 660 |
| LAVACORE_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 779 / 757 / 809 / 865 |
| LAVARUNA_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 751 / 631 / 737 / 725 |
| LAVARUNA_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 636 / 667 / 670 / 690 |
| LAVARUNA_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 775 / 746 / 731 / 719 |
| LAVARUNA_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 666 / 657 / 655 / 722 |
| LAVARUNB_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.63 / 99.58 / 99.63 / 99.63 | 0.37 / 0.42 / 0.37 / 0.37 | 788 / 746 / 706 / 759 |
| LAVARUNB_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 755 / 790 / 772 / 726 |
| LAVARUNB_C | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.76 / 99.76 / 99.76 / 99.76 | 0.24 / 0.24 / 0.24 / 0.24 | 684 / 686 / 687 / 721 |
| LAVARUNB_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 579 / 557 / 530 / 596 |
| LAVARUNB_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 733 / 771 / 783 / 750 |
| LAVARUNB_F | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.27 / 99.27 / 99.27 / 99.27 | 0.73 / 0.73 / 0.73 / 0.73 | 729 / 613 / 775 / 665 |
| LAVARUNC_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.24 / 99.24 / 99.24 / 99.24 | 0.76 / 0.76 / 0.76 / 0.76 | 860 / 728 / 712 / 813 |
| LAVARUNC_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 655 / 626 / 638 / 636 |
| LAVARUNC_C | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.15 / 99.15 / 99.15 / 99.15 | 0.85 / 0.85 / 0.85 / 0.85 | 802 / 769 / 744 / 758 |
| LAVARUNC_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 646 / 694 / 661 / 738 |
| LAVARUNC_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 947 / 898 / 886 / 928 |
| LAVARUNC_F | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.61 / 99.61 / 99.61 / 99.61 | 0.39 / 0.39 / 0.39 / 0.39 | 913 / 898 / 878 / 868 |
| LAVARUNC_G | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 821 / 788 / 820 / 778 |
| LAVARUNC_H | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.61 / 99.61 / 99.61 / 99.61 | 0.39 / 0.39 / 0.39 / 0.39 | 893 / 927 / 980 / 941 |
| LAVARUNC_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 858 / 822 / 818 / 830 |
| LAVARUNC_J | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.80 / 99.80 / 99.80 / 99.80 | 0.20 / 0.20 / 0.20 / 0.20 | 693 / 802 / 714 / 768 |
| LAVARUNC_K | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.58 / 99.58 / 99.58 / 99.58 | 0.42 / 0.42 / 0.42 / 0.42 | 662 / 733 / 662 / 719 |
| LAVARUNC_L | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.85 / 99.85 / 99.85 / 99.85 | 0.15 / 0.15 / 0.15 / 0.15 | 694 / 743 / 712 / 791 |
| LAVARUND_A | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 765 / 652 / 686 / 733 |
| LAVARUND_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 738 / 715 / 709 / 773 |
| LAVARUNE_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.90 / 99.90 / 99.90 / 99.90 | 0.10 / 0.10 / 0.10 / 0.10 | 731 / 665 / 636 / 693 |
| LAVARUNE_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 802 / 843 / 803 / 806 |
| LAVARUNE_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 748 / 704 / 710 / 744 |
| LAVARUNE_D | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.61 / 99.61 / 99.61 / 99.61 | 0.39 / 0.39 / 0.39 / 0.39 | 805 / 711 / 721 / 751 |
| LAVARUNE_E | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.76 / 99.73 / 99.76 / 99.73 | 0.24 / 0.27 / 0.24 / 0.27 | 858 / 830 / 840 / 808 |
| LAVARUNE_F | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.76 / 99.76 / 99.76 / 99.76 | 0.24 / 0.24 / 0.24 / 0.24 | 666 / 703 / 690 / 704 |
| LAVARUNE_G | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 812 / 815 / 783 / 856 |
| LAVARUNE_H | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.29 / 99.29 / 99.29 / 99.29 | 0.71 / 0.71 / 0.71 / 0.71 | 854 / 759 / 782 / 762 |
| LAVARUNE_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 841 / 813 / 826 / 864 |
| LAVARUNE_J | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 778 / 738 / 689 / 811 |
| LAVARUNE_K | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 855 / 817 / 824 / 852 |
| LAVARUNE_L | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 800 / 749 / 801 / 813 |
| LAVARUNF_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.15 / 99.15 / 99.15 / 99.15 | 0.85 / 0.85 / 0.85 / 0.85 | 786 / 658 / 641 / 708 |
| LAVARUNF_B | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 747 / 700 / 719 / 709 |
| LAVARUNF_C | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.90 / 99.90 / 99.90 / 99.90 | 0.10 / 0.10 / 0.10 / 0.10 | 758 / 728 / 727 / 788 |
| LAVARUNF_D | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.78 / 99.78 / 99.78 / 99.78 | 0.22 / 0.22 / 0.22 / 0.22 | 833 / 795 / 787 / 796 |
| LAVARUNF_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 773 / 736 / 753 / 784 |
| LAVARUNF_F | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 637 / 584 / 624 / 656 |
| LAVARUNF_G | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 803 / 752 / 794 / 807 |
| LAVARUNF_H | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 698 / 657 / 665 / 664 |
| LAVARUNF_I | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 825 / 787 / 855 / 827 |
| LAVARUNG_A | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.80 / 99.80 / 99.80 / 99.80 | 0.20 / 0.20 / 0.20 / 0.20 | 679 / 633 / 586 / 621 |
| LAVARUNG_B | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.68 / 99.68 / 99.68 / 99.68 | 0.32 / 0.32 / 0.32 / 0.32 | 637 / 661 / 627 / 738 |
| LAVARUNG_C | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 829 / 728 / 781 / 752 |
| LAVARUNG_D | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 780 / 810 / 760 / 779 |
| LAVARUNG_E | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 817 / 782 / 798 / 804 |
| LAVARUNG_F | 14/15 | `P P P P P P P P U P P P P P P` | 5 | 99.34 / 99.34 / 99.34 / 99.34 | 0.66 / 0.66 / 0.66 / 0.66 | 759 / 724 / 834 / 769 |
| ASHLAVA_M0000 | 14/15 | `P P P P P P P P U P P P P P P` | 3 | — | — | 0 / 0 / 0 / 0 |
| ASHLAVA_M0001 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 44 / 49 / 43 / 44 |
| ASHLAVA_M0010 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 70 / 64 / 78 / 74 |
| ASHLAVA_M0011 | 13/15 | `P P P P P P P P U F P P P P P` | 8 | — | — | 140 / 155 / 124 / 139 |
| ASHLAVA_M0100 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 46 / 53 / 53 / 66 |
| ASHLAVA_M0101 | 14/15 | `P P P P P P P P U P P P P P P` | 8 | — | — | 149 / 156 / 165 / 209 |
| ASHLAVA_M0110 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 134 / 132 / 130 / 128 |
| ASHLAVA_M0111 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 383 / 385 / 393 / 438 |
| ASHLAVA_M1000 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 54 / 36 / 43 / 25 |
| ASHLAVA_M1001 | 14/15 | `P P P P P P P P U P P P P P P` | 8 | — | — | 58 / 39 / 54 / 41 |
| ASHLAVA_M1010 | 14/15 | `P P P P P P P P U P P P P P P` | 8 | — | — | 259 / 193 / 205 / 205 |
| ASHLAVA_M1011 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 442 / 322 / 399 / 342 |
| ASHLAVA_M1100 | 13/15 | `P P P P P P P P U F P P P P P` | 8 | — | — | 219 / 137 / 185 / 191 |
| ASHLAVA_M1101 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 380 / 359 / 374 / 398 |
| ASHLAVA_M1110 | 14/15 | `P P P P P P P P U P P P P P P` | 9 | — | — | 516 / 395 / 463 / 464 |
| ASHLAVA_M1111 | 14/15 | `P P P P P P P P U P P P P P P` | 4 | 100.00 / 100.00 / 100.00 / 100.00 | 0.00 / 0.00 / 0.00 / 0.00 | 679 / 634 / 630 / 694 |
