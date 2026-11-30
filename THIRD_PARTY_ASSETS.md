# Third-Party Assets Provenance & Intake Ledger

> **Document**: `THIRD_PARTY_ASSETS.md`  
> **Project**: Project Ascendant (2.5D Isometric Hardcore ARPG MMO on Unreal Engine 5.8)  
> **Standard**: Provenance Intake Ledger (Modeled after Voidclad Provenance Protocol)  
> **Governing Policy**: Zero-Trust License Verification. Never infer license from repository name. UNKNOWN license is strictly blocked from production. Only copy assets after individual pack provenance is verified.

---

## 1. Audit Summary

| Metric | Count | Note |
| :--- | :---: | :--- |
| **Packs Audited** | **7** | Rà soát chi tiết từng pack/thư mục độc lập |
| **Packs Approved** | **4** | Đầy đủ bằng chứng CC0-1.0, không xung đột lore/kỹ thuật |
| **Packs Rejected** | **3** | 1 xung đột đề tài (súng), 1 thiếu chứng chỉ (UNKNOWN), 1 sai góc chiếu (90° Top-down) |
| **Packs Pending** | **0** | Đã thẩm định và phân loại toàn bộ 100% |
| **Assets Harvested** | **30** | Lưu tại `Content/Art/ThirdParty/CC0_Harvested/` kèm SHA-256 |
| **Art Gate Clearance** | **23 Approved / 7 Rejected** | Thẩm định độc lập: [`art-gate-report-batch-01.md`](production/qa/art-gate-report-batch-01.md) |

---

## 2. Quy Tắc Thẩm Định & Nhập Liệu (Intake Rules)

1. **Intake Ledger, Not License Replacement**: Tập tin này là sổ cái ghi nhận nguồn gốc và bằng chứng tại thời điểm kéo dữ liệu (Pull Time). Mọi asset phải lưu kèm thông tin giấy phép gốc.
2. **Pack-by-Pack Audit**: Không mặc định toàn bộ nội dung trong một repo là CC0. Phải kiểm tra file `LICENSE`, `pack.json` và header cụ thể của từng pack.
3. **Phân Biệt Code vs Media**: Giấy phép mã nguồn (như MIT/Apache-2.0) không áp dụng cho đồ họa (Media). Chỉ chấp nhận Media có giấy phép rõ ràng (ưu tiên tuyệt đối CC0-1.0 Universal).
4. **Quy Tắc UNKNOWN**: Bất kỳ tài nguyên nào có trạng thái bản quyền không rõ ràng (**UNKNOWN**) đều bị coi là **REJECTED** đối với môi trường production.
5. **SHA-256 Checksum**: Mỗi file tải về phải có mã băm SHA-256 đối soát để đảm bảo tính toàn vẹn dữ liệu.

---

## 3. Nhật Ký Thẩm Định Từng Gói (Pack-by-Pack Ledger)

### Pack 01: Dungeon Crawl Stone Soup — Items & Equipment
- **Asset/Pack Name**: `dcss-items-and-equipment`
- **Original URL**: https://crawl.develz.org/ / https://github.com/Papyszoo/CC0-Public-Domain-Sprites/tree/main/packs/dcss-items-and-equipment
- **Source Repository**: `Papyszoo/CC0-Public-Domain-Sprites`
- **Commit / Version**: `e27131731f89187b9842e9c6c95381a2e954aafd` (2026-08-16)
- **License**: **CC0 1.0 Universal (Public Domain Dedication)** — https://creativecommons.org/publicdomain/zero/1.0/
  - *Bằng chứng thẩm định*: File `pack.json` trong thư mục pack ghi rõ `"license": "CC0"`, `"creator": "Dungeon Crawl Stone Soup Team"`. Bản thân dự án DCSS phát hành toàn bộ tileset dưới phạm vi công cộng (CC0).
- **Commercial Redistribution**: **Allowed** (Miễn phí thương mại, không bắt buộc ghi công, được phép chỉnh sửa).
- **Date Audited**: 2026-09-25
- **Intended Use trong Project Ascendant**: Cung cấp sprite $32 \times 32\text{ px}$ chuẩn cho 21 Base Weapons (Kiếm, Rìu, Đao, Giáo, Trượng, Chùy) và Giáp (Bản giáp, Giáp xích, Giáp da, Ủng, Găng) trong hệ thống Itemization (`item-005`, `item-004`).
- **Status**: **APPROVED**
- **Harvested Files (18 assets)**:
  | File Name | Relpath | Size | SHA-256 Checksum |
  | :--- | :--- | :---: | :--- |
  | `dcss_broad_axe.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_broad_axe.png` | 413 B | `087a3c96567b2cbfc99dd86743404841131f81ba551abd690b660391743f7a4d` |
  | `dcss_blessed_blade.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_blessed_blade.png` | 733 B | `c34b93dbac5b5d813bd50628fd1d744deb4ce8688d1969788d4e298f4b670a39` |
  | `dcss_long_sword.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_long_sword.png` | 430 B | `1d2ee0b5e314dafe8f5f385207bf63110bfdc6d39fdf2cae8dc36f78a014e7ab` |
  | `dcss_greatsword.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_greatsword.png` | 568 B | `f280f6f55c8879b57d751448bfb58e177634e04d9ee42addad7e33c54b7467bf` |
  | `dcss_dagger.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_dagger.png` | 338 B | `da6fdcf11df898ab0780b97e8cfc34d2ae0a793c5973ada7b7749d6b711783f4` |
  | `dcss_spear.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_spear.png` | 456 B | `71fda4ac1741b0bdbc1e5a27ad35744b0e444866e685e5bbdba3159bbde990b1` |
  | `dcss_halberd.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_halberd.png` | 354 B | `cc96611f75b8d5d3d246c23da2a949029c76a643ab5d945e25c1aa26c95c1564` |
  | `dcss_quarterstaff.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_quarterstaff.png` | 422 B | `b539ff5b9605a1d83a93a13babb24bdfa2783d9710331c93595181a8b6a722cc` |
  | `dcss_mace.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_mace.png` | 444 B | `43771f02fd1e1a2fba23c29885cc0312c4e824a02acaf062f7549525c3c40ad9` |
  | `dcss_morningstar.png` | `Content/Art/ThirdParty/CC0_Harvested/Weapons/dcss_morningstar.png` | 546 B | `7a5ebb7ead0f681c9866aca312475566417891e6ae0e4187c8b039423bd216bc` |
  | `dcss_plate_mail.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_plate_mail.png` | 826 B | `31b23d7433683e0587f47a2ea3bee9405f235e08e7731715c580153ddaa0e188` |
  | `dcss_banded_mail.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_banded_mail.png` | 752 B | `cc6c9d35af2162a46f2ff613f99b16e035332391d50f4f92f735c9addd5eb08e` |
  | `dcss_chain_mail.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_chain_mail.png` | 1202 B | `3bc0f26408fe0ec0dff50659c1dba795553ef4d4064a842a1971aabc0f52741d` |
  | `dcss_leather_armour.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_leather_armour.png` | 656 B | `cab2595c6ab1df239601c02ec79cb8248b46830f831b6cf20e7b76594ce93eae` |
  | `dcss_robe.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_robe.png` | 451 B | `7989e17d11e035498bc0b671e0202efa94fe948908554cf2a8fa6a755ba83c34` |
  | `dcss_boots.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_boots.png` | 670 B | `aa5551a1eaf0ccdc6a1eae7df75b66ab3909826669a655e3e6497fad9e36e343` |
  | `dcss_gauntlets.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_gauntlets.png` | 1045 B | `9dccf44c56426f30192a6f9f701ae2c3417393ad02b8029bf6e76b73a4862ce1` |
  | `dcss_cloak.png` | `Content/Art/ThirdParty/CC0_Harvested/Armor/dcss_cloak.png` | 543 B | `57c505dcd93506c3709038964cae1e8286e00d32f5a09be5b1935d82ebf8b3f8` |

---

### Pack 02: Buch — Animated Potions
- **Asset/Pack Name**: `buch-animated-potions`
- **Original URL**: https://opengameart.org/content/colorful-potions-animated / https://github.com/Papyszoo/CC0-Public-Domain-Sprites/tree/main/packs/buch-animated-potions
- **Source Repository**: `Papyszoo/CC0-Public-Domain-Sprites`
- **Commit / Version**: `e27131731f89187b9842e9c6c95381a2e954aafd` (2026-08-16)
- **License**: **CC0 1.0 Universal**
  - *Bằng chứng thẩm định*: Tác giả Buch đăng tải trực tiếp trên OpenGameArt dưới giấy phép CC0. File `pack.json` xác nhận bản quyền.
- **Commercial Redistribution**: **Allowed**
- **Date Audited**: 2026-09-25
- **Intended Use trong Project Ascendant**: Làm icon bình hồi phục (Máu, Mana, Thể lực, Tẩy điểm) cho khay Quickbar Consumables (`item-001`).
- **Status**: **APPROVED**
- **Harvested Files (4 assets)**:
  | File Name | Relpath | Size | SHA-256 Checksum |
  | :--- | :--- | :---: | :--- |
  | `buch_health_potion.png` | `Content/Art/ThirdParty/CC0_Harvested/Consumables/buch_health_potion.png` | 3471 B | `1850d2ac674b46d867fc0542d023038343b9bf29da5df49b82eb55fc811757af` |
  | `buch_mana_potion.png` | `Content/Art/ThirdParty/CC0_Harvested/Consumables/buch_mana_potion.png` | 3565 B | `b3ef50cadfa65f1d3db4bd91dfa67f4e8e7cb2876741c2affa915dcfea40038c` |
  | `buch_stamina_potion.png` | `Content/Art/ThirdParty/CC0_Harvested/Consumables/buch_stamina_potion.png` | 3488 B | `cc89a30437dad834d1f6e3505f909c0808b3477216ae66dcd457b1a199fccd23` |
  | `buch_flask_round.png` | `Content/Art/ThirdParty/CC0_Harvested/Consumables/buch_flask_round.png` | 3321 B | `78a42c5c182bedd9430e25ea75334fa52f103d3d0f58e5fd6ca5bcb1fdaf0d29` |

---

### Pack 03: Project Cordon — Crafting Materials
- **Asset/Pack Name**: `doficia-project-cordon-materials`
- **Original URL**: https://github.com/doficia/project-cordon-sprites/tree/master/sprites/materials
- **Source Repository**: `doficia/project-cordon-sprites`
- **Commit / Version**: `aa879085c1cd3aea647bf4acb85f7953bc9373cd` (2018-10-14)
- **License**: **CC0 1.0 Universal**
  - *Bằng chứng thẩm định*: Tệp `LICENSE.md` tại root repository xác nhận đóng góp toàn bộ nội dung vào Public Domain.
- **Commercial Redistribution**: **Allowed**
- **Date Audited**: 2026-09-25
- **Intended Use trong Project Ascendant**: Làm icon phôi kim loại (Thỏi sắt, Quặng thô, Mảnh hắc diện thạch) cho Hệ thống Thợ rèn Blacksmithing (`item-003`).
- **Status**: **APPROVED**
- **Harvested Files (3 assets)**:
  | File Name | Relpath | Size | SHA-256 Checksum |
  | :--- | :--- | :---: | :--- |
  | `doficia_iron_ingot.png` | `Content/Art/ThirdParty/CC0_Harvested/Materials/doficia_iron_ingot.png` | 543 B | `abd32a026d6fa7582704d0c21ad350b096ed332c6aaf0afdfc5b28ce4dcea752` |
  | `doficia_iron_ore.png` | `Content/Art/ThirdParty/CC0_Harvested/Materials/doficia_iron_ore.png` | 1151 B | `279ade54ad8205fe822a56e93df0e9fdce7093b818f260904204b062014dea04` |
  | `doficia_obsidian_shard.png` | `Content/Art/ThirdParty/CC0_Harvested/Materials/doficia_obsidian_shard.png` | 4044 B | `93fe61cd5a63b25908b8ee9f72d7f740000b28d36027ced2c6745efa65e761b0` |

---

### Pack 04: Kenney — Game & UI Icons
- **Asset/Pack Name**: `kenney-game-icons`
- **Original URL**: https://kenney.nl/assets/game-icons / https://github.com/Papyszoo/CC0-Public-Domain-Sprites/tree/main/packs/kenney-game-icons
- **Source Repository**: `Papyszoo/CC0-Public-Domain-Sprites`
- **Commit / Version**: `e27131731f89187b9842e9c6c95381a2e954aafd` (2026-08-16)
- **License**: **CC0 1.0 Universal**
  - *Bằng chứng thẩm định*: Tệp `License.txt` trong pack xác nhận cấp phép bởi Kenney (kenney.nl) dưới chuẩn CC0 1.0.
- **Commercial Redistribution**: **Allowed**
- **Date Audited**: 2026-09-25
- **Intended Use trong Project Ascendant**: Nút bấm UI và thanh điều hướng cho Combat HUD (`presentation-ui`).
- **Status**: **APPROVED**
- **Harvested Files (5 assets)**:
  | File Name | Relpath | Size | SHA-256 Checksum |
  | :--- | :--- | :---: | :--- |
  | `kenney_button_A.png` | `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_button_A.png` | 15943 B | `1e000a513313651db35920569af754431fa3961b42099c27adfffdcc9b2a81dd` |
  | `kenney_button_B.png` | `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_button_B.png` | 15907 B | `231e4efa8445dcb0a70c28fc75f09590671f921262964d5b28765b750d46f236` |
  | `kenney_bars_horizontal.png` | `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_bars_horizontal.png` | 15220 B | `3b8529604d7c8a3a28aa39709b8838031c87062a8e5a5ee0087c7e9d0357a14d` |
  | `kenney_arrow_down.png` | `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_arrow_down.png` | 15328 B | `187df6603922dbde3db15f0f28033e2f7e74435a017095d56cf617bf4eee6c59` |
  | `kenney_audio_on.png` | `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_audio_on.png` | 15628 B | `aee49ff7b9151214178079eb860a341958ba54627c93d0b2636b05670a37a585` |

---

### Pack 05: Project Cordon — Modern Firearms & Ballistics
- **Asset/Pack Name**: `doficia-project-cordon-weapons`
- **Original URL**: https://github.com/doficia/project-cordon-sprites/tree/master/sprites/weapons
- **Source Repository**: `doficia/project-cordon-sprites`
- **Commit / Version**: `aa879085c1cd3aea647bf4acb85f7953bc9373cd` (2018-10-14)
- **License**: CC0 1.0 Universal (Hợp lệ về mặt pháp lý)
- **Commercial Redistribution**: Allowed
- **Date Audited**: 2026-09-25
- **Intended Use**: Được rà soát cho kho vũ khí.
- **Status**: **REJECTED**
- **Lý do từ chối (Rejection Rationale)**:
  - *Xung đột cốt truyện & thẩm mỹ (Lore & Theme Clash)*: Pack chứa 112 sprites chủ yếu là súng đạn hiện đại / hậu tận thế (`ak47.png`, `awp.png`, `bazooka.png`, `bfg9000.png`), vi phạm nghiêm trọng định hướng Dark Fantasy RPG của `SPEC-ART-2026-09-23-V2`.
  - Không copy bất kỳ file nào từ pack này vào dự án.

---

### Pack 06: External Community Rip / Unverified Submission Sample
- **Asset/Pack Name**: `unverified-community-rip-sample`
- **Original URL**: N/A (Third-party forum / Reddit mirror)
- **Source Repository**: External Mirror
- **Commit / Version**: Unversioned
- **License**: **UNKNOWN**
- **Commercial Redistribution**: **Restricted / Unknown**
- **Date Audited**: 2026-09-25
- **Intended Use**: Kiểm thử quy tắc an toàn pháp lý.
- **Status**: **REJECTED**
- **Lý do từ chối (Rejection Rationale)**:
  - Vi phạm nguyên tắc Zero-Trust: Trạng thái bản quyền không được chứng minh rõ ràng bằng file license hoặc tuyên bố công quyền của tác giả gốc. Theo nguyên tắc, UNKNOWN bị từ chối triệt để khỏi pipeline sản xuất.

---

### Pack 07: Dungeon Crawl Stone Soup — Dungeon Environments
- **Asset/Pack Name**: `dcss-dungeon-environments`
- **Original URL**: https://github.com/Papyszoo/CC0-Public-Domain-Sprites/tree/main/packs/dcss-dungeon-environments
- **Source Repository**: `Papyszoo/CC0-Public-Domain-Sprites`
- **Commit / Version**: `e27131731f89187b9842e9c6c95381a2e954aafd` (2026-08-16)
- **License**: **CC0 1.0 Universal** (Xác thực hợp lệ)
- **Commercial Redistribution**: Allowed
- **Date Audited**: 2026-09-25 (Thẩm định kết luận: 2026-11-11)
- **Intended Use**: Nghiên cứu làm gạch nền hầm ngục phế tích (Catacombs).
- **Status**: **REJECTED**
- **Lý do từ chối (Rejection Rationale)**:
  - *Không tương thích góc chiếu kỹ thuật (Perspective Incompatibility)*: Pack sử dụng góc nhìn Top-down phẳng $90^\circ$ của roguelike cổ điển, hoàn toàn xung đột với camera Isometric $2.5\text{D}$ nghiêng $45^\circ$ và trục sắp xếp độ sâu `TranslucentSortAxis=(X=0.5, Y=0.5, Z=-0.707107)`.
  - Đã được thay thế hoàn toàn bởi hệ thống gạch nền $32 \times 32$ nguyên bản kèm Autotile Bitmask (`Content/Maps/PCG/Autotile_Terrain_32x32_Bitmask.json`) và quần xã PCG trong Giai đoạn 5. _(Ghi chú 2026-11-29: từ 2026-11-28 chuẩn tile môi trường mới là $64 \times 64$ Wang corner — DECISIONS §13, §5.3 bên dưới; bộ $32 \times 32$ giữ tới khi PCG chuyển sang bộ mới.)_

---

## 4. In-House Original Character Production Ledger (Phase 3 Vertical Slice)

Nhật ký ghi nhận nguồn gốc và xuất xứ của bộ art mẫu Vertical Slice theo yêu cầu `ROADMAP.md:103`:

### Pack 08: In-House Lower Body Master Rig — HeavyTank (`FB_Lower_HeavyTank_Set`)
- **Asset/Pack Name**: `FB_Lower_HeavyTank_Set`
- **Original Source**: In-House Original Production (`Scripts/generate_phase3_vertical_slice_art.py`)
- **License**: **Proprietary / In-House Original** (Project Ascendant IP)
- **Governing Spec**: `SPEC-ART-2026-09-23-V2` & `vanguard-mood-board.md`
- **Canvas & Form Factor**: $128 \times 128\text{ px}$, Lưới pixel $1:1$, Điểm neo chân $(64, 114)$, Khớp nối eo phẳng $Y = 80$ (0 pixel phía trên $Y = 80$).
- **Volume**: 105 frames (Idle 4f, Walk 6f, Run 6f, Dash 3f, HitStun 2f $\times 5$ hướng: S, SE, E, NE, N).
- **Art Gate Clearance**: **100% PASS** (0 pixel bán trong suốt, 0 frame trùng lặp, dải màu 4-tone ramp per material).
- **Status**: **APPROVED**

### Pack 09: In-House Upper Body Weapon Family — 1H.Blade Combat (`FB_Upper_1H_Blade_Combo`)
- **Asset/Pack Name**: `FB_Upper_1H_Blade_Combo`
- **Original Source**: In-House Original Production (`Scripts/generate_phase3_vertical_slice_art.py`)
- **License**: **Proprietary / In-House Original** (Project Ascendant IP)
- **Governing Spec**: `SPEC-ART-2026-09-23-V2` & `itemization.md` (Family 1: 1H Blades)
- **Canvas & Form Factor**: $128 \times 128\text{ px}$, Khớp nối eo tại $Y = 80$ (giới hạn dưới $Y \le 84$), Căn chỉnh socket tay phải $(96, 76)$, tay trái $(32, 76)$.
- **Volume**: 80 frames (Atk1 4f, Atk2 4f, Atk3 4f, Guard 4f $\times 5$ hướng).
- **Art Gate Clearance**: **100% PASS** (Vệt chém $120^\circ$, bổ xéo, đâm khiên và thế thủ vững chắc).
- **Status**: **APPROVED**

### Pack 10: In-House Vanguard Class Identity (`visual-006`)
- **Asset/Pack Name**: `Vanguard_Class_Identity_Set`
- **Original Source**: In-House Original Production (`Scripts/generate_phase3_vertical_slice_art.py`)
- **License**: **Proprietary / In-House Original** (Project Ascendant IP)
- **Governing Spec**: `SPEC-ART-2026-09-23-V2` & `character-visual-system.md`
- **Components**:
  - `FB_Vanguard_Idle`: 20 frames ($4\text{f} \times 5$ hướng).
  - `Crest_Vanguard_RedPlume`: 5 sprites ($32 \times 32\text{ px}$, snap tại `Socket_HelmCrest` $64, 40$).
  - `Tabard_Vanguard_CrimsonSash`: 5 sprites ($48 \times 64\text{ px}$, snap tại `Socket_Tabard` $64, 60$).
- **Art Gate Clearance**: **100% PASS**
- **Status**: **APPROVED**

---

## 5. Khai Báo Nội Dung AI (AI-Generated Content Disclosures)

*Tuân thủ quy định công bố nội dung AI của Steam (Valve Corporation) và Epic Games Store cho bản phát hành Alpha/Commercial:*

### 5.1. Nội Dung Tạo Sẵn Trước Khi Phát Hành (Pre-Generated Content)
- **Phạm vi sử dụng**:
  - Nghiên cứu ý niệm nhân vật sơ khởi (Concept exploration) và mood board phong cách nghệ thuật (`design/art/vanguard-mood-board.md`).
  - Hỗ trợ phác thảo dáng đứng cơ sở trước khi đưa vào Aseprite căn chỉnh thủ công từng điểm ảnh (Pixel Art Manual Refinement) để đảm bảo chuẩn 1:1 pixel grid và bảng màu 4-tone ramp.
  - **Ngoại lệ**: asset môi trường runtime của lô Verdant Frontier B01 (§5.3) do mô hình sinh rồi xử lý tự động, **không** qua chỉnh tay trong Aseprite.
- **Cam kết pháp lý & Bản quyền**:
  - Không sử dụng dữ liệu huấn luyện vi phạm bản quyền hoặc hình ảnh có watermark/sở hữu trí tuệ của bên thứ ba. Với lô §5.3, dự án không kiểm chứng được dữ liệu huấn luyện của mô hình bên thứ ba (OpenAI); điểm này nằm trong phần rà soát pháp lý còn chờ.
  - Toàn bộ sprite và flipbook runtime trong game đã qua cổng kiểm duyệt mỹ thuật tự động (100% Binary Alpha, không mixels, không nhiễu hạt) và kiểm tra pháp lý, **trừ lô §5.3**: lô này chỉ qua các kiểm tra liệt kê ở §5.3 (alpha nhị phân, không còn màu key `#FF00FF`, ≤32 màu, kích thước tile; không có kiểm mixel hay nhiễu hạt), và rà soát pháp lý còn chờ.

### 5.2. Nội Dung Tạo Trực Tiếp Khi Chơi Game (Live / Runtime-Generated Content)
- **Hoàn toàn KHÔNG CÓ (NONE)**:
  - Game không tích hợp bất kỳ mô hình AI sinh mẫu trực tiếp (LLM, diffusion, runtime procedural audio/visual AI) nào trong client hoặc dedicated server.
  - Mọi cơ chế chiến đấu, cây kỹ năng, xác suất rơi đồ, trạng thái boss và chuyển động môi trường được điều khiển 100% bởi mã nguồn C++, Gameplay Ability System (GAS), Behavior Tree và PCG Graphs tiền định.

### 5.3. Lô AI Môi Trường — Verdant Frontier B01 (2026-11-28)
- **Trạng thái**: Chủ dự án duyệt cả 4 nhóm ngày 2026-11-28 (trả lời "Duyệt cả 4 nhóm" trong phiên Claude Code sau khi xem trang [`Art_Gallery/verdant_frontier_env_b01_review.html`](Art_Gallery/verdant_frontier_env_b01_review.html); DECISIONS §13 "Môi trường — tile 64×64").
- **Giấy phép / quyền sở hữu**: không phải asset của bên thứ ba và không kèm license ngoài. Đây là đầu ra của mô hình OpenAI do chủ dự án tạo bằng tài khoản của mình; quyền sử dụng đầu ra theo điều khoản của OpenAI, **chưa được rà soát pháp lý**. Chủ dự án chấp nhận ngày 2026-11-28 đưa lô vào `Content/` để phát triển với trạng thái **chờ rà soát pháp lý**; bắt buộc rà soát xong trước bản thương mại (cùng lúc với khai báo AI cho Steam / Epic Games Store).
- **Công cụ sinh ảnh**: Codex CLI `image_gen` (OpenAI; đăng nhập tài khoản ChatGPT của chủ dự án, không dùng API key). Điều phối bằng skill mã nguồn mở `agent-sprite-forge` (MIT) — `generate2dmap`, `generate2dmedia`.
- **Xử lý sau khi sinh** (tự động, không vẽ tay):
  - **Tile nền**: ảnh sinh `terrain_base/source/generated.png` (1086×1448) được chuyển thành `terrain_base/atlas.png` (768×1024, bảng 20 màu trong `terrain_base/provenance.json`) bằng ba lệnh inline: tạo atlas (thu nhỏ nearest theo hàng vật liệu, trộn mép, ánh xạ độ sáng sang ramp 5 màu) và cắt thử; một lần sửa mép bị FAIL (`qa-duplicate-edge-trial.txt`); rồi lần sửa mép cuối, ghi `seams.json` và `extract_terrain_tiles.py --strict-qc` cắt ra 12 tile. Ba lệnh này không được lưu thành file; đã khôi phục nguyên văn từ transcript phiên Codex vào `terrain_base/make_atlas.recovered.txt`. **Chạy lại ba lệnh trên `source/generated.png` cho ra `atlas.png` 0 pixel khác, `seams.json` và `provenance.json` giống hệt, 12/12 tile trùng từng pixel** (kiểm 2026-11-28). Thư mục `terrain_base/` không có route plan hay route log; ảnh sinh được nhập qua biên nhận `source/job.json`.
  - **Props rừng, props ven đường và cầu**: cắt từ sheet sinh, đưa về nearest-neighbor, giảm màu, tách nền key thành alpha nhị phân (`extract_prop_pack.py`).
  - **Cả 4 bộ chuyển tiếp Wang được dựng bằng script**, không cắt thẳng từ ảnh sinh: phần vật liệu thuần là tile nền; đường biên là hình toán học (cung tròn cộng nhiễu sin); chỉ một dải dọc đường biên được lấy mẫu từ ảnh sinh rồi đưa về bảng màu. Dải rộng khoảng 11 px (nửa rộng 5.5 px) với cỏ↔đất, đá↔cỏ; khoảng 21 px (nửa rộng 10.5 px) với đá↔đất; khoảng 15 px với cỏ↔nước v2 (dò từ một đoạn bờ trong ảnh sinh). Reviewer đo trên các tile không thuần: phần lấy từ ảnh sinh trung bình khoảng 14% diện tích (tối đa 24%) với hai bộ đầu và 23% (tối đa 38%) với đá↔đất. Script dựng: `terrain_transitions/build.py` (cỏ↔đất, đá↔cỏ), `terrain_transitions/grass_water_v2/prepare.py` (cỏ↔nước v2), `terrain_transitions/cobble_dirt/build_cobble_dirt.recovered.txt` (đá↔đất; khôi phục từ log phiên Codex). Reviewer đã chạy lại cả 4 công thức và ra 64 tile **trùng từng bit** với asset trong repo.
  - **Ảnh sinh của đợt chuyển tiếp đầu** (cỏ↔đất, đá↔cỏ): `terrain_transitions/prepare.py` chỉ viết prompt, ảnh hướng dẫn bố cục và một kế hoạch route chạy `--dry-run`. Route CLI thất bại (`grass_dirt/route.log`, PROVIDER_ERROR) và lần gọi đầu bị từ chối vì quá 5 ảnh tham chiếu (`*/host-attempt-1.log` là ghi chú agent tự viết lại lỗi đó, không phải log do công cụ sinh). Ảnh thật được sinh bằng `image_gen` trong phiên Codex với `host-prompt.txt` và 3 ảnh tham chiếu (`reference-layout.png`, `<vật liệu>-references.png`), rồi nhập qua `cli_media.py adopt` (`*/source/job.json`). Lệnh tạo các sheet `*-references.png` và `host-prompt.txt` được khôi phục nguyên văn vào `terrain_transitions/make_host_references.recovered.txt`.
- **Tham chiếu đưa vào mô hình**: theo các file route/prompt còn lưu, chỉ là ảnh do chính lô này sinh ra trước đó (tile nền, sheet tham chiếu ghép từ tile nền, atlas chuyển tiếp, bài thử props `env_props_test/source.png` kèm prompt trong `env_props_test/sheet.json`); không dùng art của bên thứ ba hay art legacy của repo. **Ngoại lệ không xác minh được**: với bộ cầu và props ven đường (`bridge_road/`), kế hoạch dry-run `bridge_road/source/route-plan.json` ghi 2 ảnh tham chiếu dưới dạng bản sao tạm (`tmp/forge-cli-<run>/reference-*.png`) không được lưu, và prompt `bridge_road/source/prompt.txt` nói tới "two attached game assets"; prompt điều phối `prompts/bridge_road.txt` chỉ gợi ý vài ảnh của lô làm ví dụ. Ảnh cuối được nhập qua `adopt` (`bridge_road/source/adopt.log`); không còn bằng chứng ảnh tham chiếu nào đã thực sự được gửi.
- **Nội dung**: 12 tile nền, 64 tile chuyển tiếp Wang (cỏ↔đất, cỏ↔nước, đá↔cỏ, đá↔đất), 16 props rừng, 7 mảnh cầu, 8 props ven đường — 107 PNG.
- **Vị trí**: ảnh sinh gốc, prompt và QA ở `Art_Gallery/ai_batches/verdant_frontier_env_b01/` (route/log đầy đủ với props rừng; bộ cầu và đợt chuyển tiếp đầu có kế hoạch route, log lỗi và biên nhận adopt; tile nền và bộ đá↔đất chỉ có biên nhận/provenance và lệnh khôi phục `*.recovered.txt`, không có log route/strict-qc riêng); asset runtime ở `Content/Art/Environment/Sprites/VerdantFrontier/`; SHA-256 từng file ở `Content/Art/Environment/metadata/verdant_frontier_b01.json`.
- **Kiểm tra**: `Tools/Aseprite/environment_art_gate.py` (alpha nhị phân, không còn màu nền key `#FF00FF`, ≤32 màu, tile 64×64); import Paper2D được kiểm từng asset bằng `Scripts/import_verdant_frontier_env.py` (bằng chứng ở `Tests/evidence/vf-b01-*`).

### 5.5. Lô AI Mẫu Chuẩn — Ashen Wilderness master samples (2026-11-29)
- **Trạng thái**: Chủ dự án duyệt 5 mẫu ngày 2026-11-29 (trả lời "Duyệt 5 mẫu" sau khi xem trang duyệt `review.html` của lô); là mẫu chuẩn theo `design/art/pixel-art-asset-standard.md` (DECISIONS §13 "Chuẩn pixel art cho asset môi trường — v1.0"). Chưa import vào Unreal.
- **Giấy phép / quyền sở hữu**: như §5.3 — đầu ra mô hình OpenAI do chủ dự án tạo bằng tài khoản của mình, **chờ rà soát pháp lý** trước bản thương mại.
- **Công cụ**: Codex CLI (Windows) với image generation tích hợp; làm sạch bằng script Python (gộp đốm màu 1–2 pixel, alpha nhị phân, ép về bảng màu lõi 20 màu); Aseprite MCP `aseprite-ai-artist` 0.8.4 chỉ được gọi `preflight` (extension mất kết nối) nên **chưa có lượt chỉnh tay trong Aseprite**.
- **Quy trình**: mỗi mẫu 3 silhouette ứng viên → chọn một → tô mảng màu bằng bảng lõi → lượt cluster (cả 5 mẫu trượt lượt đầu, đã sửa; bản bị loại giữ trong `*/rejected/`) → xuất PNG RGBA alpha nhị phân, pivot chạm đất → test silhouette đen, thu nhỏ, cảnh chung trên nền xám và nền tối → tự chấm checklist 15 mục (13–14/15).
- **Nội dung**: `MA_ENV_ASH_DEADTREE_A_L`, `MA_ENV_ASH_ROCK_A_M`, `MA_ENV_ASH_DEADGRASS_A_S`, `MA_ENV_ASH_STUMP_A_M`, `MA_PROP_ASH_RUINPILLAR_A_L` — 5 PNG.
- **Vị trí**: ảnh sinh gốc, prompt, silhouette ứng viên, bản bị loại, script và trang duyệt ở `Art_Gallery/ai_batches/ashen_master_samples/`; bản xuất, manifest, bảng màu Ashen đã chốt và ảnh cảnh thử ở `design/art/approved-samples/ashen/`.
- **Chưa kiểm**: chỉnh tay trong Aseprite, kiểm tra trong UE5.8 ở khoảng cách camera gameplay.

### 5.6. Lô AI Môi Trường — Ashen Wilderness ASH-B03 (2026-11-29 / 2026-11-30)
- **Trạng thái**: chủ dự án duyệt toàn bộ phần không phải dung nham ngày 2026-11-29 ("những cái khác ổn nhưng còn dung nham nhìn xấu xấu kiểu gì đó"); dung nham làm lại hai lần (kiểu C rồi bản v3 nóng chảy, động 4 khung) và được duyệt ngày 2026-11-30 cùng cách đặt tên khung `_F01`–`_F04` ("Duyệt cả hai"). 54 tile đất cháy xém sửa sau ngày 2026-11-29 (bỏ vệt nứt dọc thẳng hàng) được duyệt riêng ngày 2026-11-30 ("Duyệt bản đã sửa (Recommended)"). DECISIONS §13 khối "Lô Ashen Wilderness ASH-B03 — duyệt lô và dung nham". Làm theo `design/art/pixel-art-asset-standard.md` và 5 mẫu chuẩn ở §5.5; thay lô B02 (không merge).
- **Giấy phép / quyền sở hữu**: như §5.3 — đầu ra mô hình OpenAI do chủ dự án tạo bằng tài khoản của mình, **chờ rà soát pháp lý** trước bản thương mại.
- **Công cụ**: Codex CLI (Windows) với image generation tích hợp cho ảnh gốc asset đứng và tham chiếu chất liệu; tile mặt đất, bộ Wang và dung nham v3 dựng bằng script Python trong lô (`scripts/`, `lava_v3/*.py`), ép về bảng màu Ashen đã chốt (kèm dải dung nham `lava_ramp` duyệt ngày 2026-11-30). **Không có lượt chỉnh tay hay validate trong Aseprite**: MCP `aseprite-ai-artist` kết nối được ở `preflight` nhưng mở file cần quyền mà phiên Codex tắt (lô chính), và extension mất kết nối khi làm dung nham v3.
- **Nội dung**: 114 tile tĩnh 64×64 (60 Base, 6 Variation, 48 Wang: tro↔đất cháy, bazan↔tro, bazan↔đất cháy) + 81 tile dung nham động × 4 khung = 324 PNG (63 tile nền dung nham, 2 tile biến thể, bộ Wang tro↔dung nham 16 mặt nạ) + 29 asset đứng (gồm 5 mẫu chuẩn) — 467 PNG; trong UE thêm 81 PaperFlipbook `FB_*` (180 ms/khung).
- **Kiểm tra trong lô** (offline, ghi ở `REPORT.md`, `lava_v3/REPORT.md`): ghép mép mọi cặp hợp lệ (dung nham: 13.160 cặp trên cả 4 khung), lặp F04→F01, không đốm 1–2 px, prop không đè dung nham/viền, checklist 15 mục ≥ 13/15 cho mọi asset (mục 9 — camera UE — chưa kiểm ở bước offline).
- **Vị trí**: ảnh sinh gốc, brief, script, QA và trang duyệt ở `Art_Gallery/ai_batches/ashen_wilderness_env_b03/` (thư mục `Rejected/` — dung nham v1, kiểu C, các ứng viên bị loại của từng asset và các vòng tile cũ — giữ ngoài repo, ở thư mục làm việc của lô); asset runtime ở `Content/Art/Environment/Sprites/AshenWilderness/`; SHA-256 từng file ở `Content/Art/Environment/metadata/ashen_wilderness_b03.json`; import Paper2D kiểm bằng `Scripts/import_ashen_wilderness_b03.py` (bằng chứng `Tests/evidence/ash-b03-*`).
