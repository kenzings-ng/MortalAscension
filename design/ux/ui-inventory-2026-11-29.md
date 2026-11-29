# Kiểm Kê Toàn Bộ UI/HUD Hiện Có — Mortal Ascension (2026-11-29)

> **Nhánh kiểm kê**: `docs/ui-redesign-audit`
> **Dự án**: Mortal Ascension (`ProjectAscendant.uproject`, Unreal Engine `5.8` / tham chiếu `5.8.2`, dev Windows gần nhất `5.8.4`)
> **Phạm vi**: Kiểm kê chỉ đọc toàn bộ UI/HUD trong mã nguồn C++, cấu hình `Config/*.ini`, asset `Content/`, lịch sử `production/PROGRESS.md` và đề xuất UI cũ (`origin/design/z1-ux-frontend-hud`).
> **Ghi chú phương pháp**: Kiểm kê dựa trên việc đọc trực tiếp mã nguồn, file cấu hình và tài liệu trong kho lưu trữ (không chạy lệnh shell). Mọi mục không thể quét toàn cục qua shell đều ghi rõ phạm vi đã kiểm tra và căn cứ đối chiếu.

---

## 1. Bảng Tổng Hợp Kiểm Kê

| Màn / Hệ thống UI | File chính | Cách dựng | Art | Số chỗ lệch | Mức độ |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **1. Đăng nhập / Đăng ký / Fast Playtest** | `Source/ProjectAscendant/Public/UI/PALoginWidget.h:31`<br>`Source/ProjectAscendant/Private/UI/PALoginWidget.cpp:234` | `UUserWidget` + **Slate C++ thuần** (`RebuildWidget()` bằng `SNew(...)`), KHÔNG dùng CommonUI | 100% Placeholder (`SBorder` khối màu, `FCoreStyle::GetDefaultFontStyle` Roboto, emoji Unicode `⚔`/`✦`/`⚡`) | 12 | **Lệch nặng** |
| **2. Chọn nhân vật** | `Source/ProjectAscendant/Public/UI/PACharacterSelectWidget.h:22`<br>`Source/ProjectAscendant/Private/UI/PACharacterSelectWidget.cpp:182`<br>`Source/ProjectAscendant/Private/UI/PACharacterSelectTypes.cpp:5` | `UUserWidget` + **Slate C++ thuần** (`RebuildWidget()`), KHÔNG dùng CommonUI | 100% Placeholder trong widget (chỉ có chữ/khối màu; dù `PACharacterSelectTypes.cpp` trỏ 3 `.uasset` spritesheet thật nhưng widget **không hề vẽ preview sprite**) | 13 | **Lệch nặng** |
| **3. HUD gameplay tổng** | `Source/ProjectAscendant/Public/UI/PAGameplayHUDWidget.h:44`<br>`Source/ProjectAscendant/Private/UI/PAGameplayHUDWidget.cpp:76` | `UUserWidget` + **UMG C++ programmatic** (`UWidgetTree` + `UCanvasPanel` + 1 `UTextBlock` prompt + 4 sub-widget rỗng; **chưa kiểm chứng runtime** vì `RootCanvas` được gán trong `NativeConstruct()` sau `RebuildWidget()`) | Placeholder tối giản (`PromptTextBlock` không style, chưa kiểm chứng runtime; 4 sub-widget con không dựng visual nào) | 11 | **Lệch nặng** |
| **4. HUD Vitals (Máu / Thể lực / Mana)** | `Source/ProjectAscendant/Public/UI/PAPlayerVitalsWidget.h:33`<br>`Source/ProjectAscendant/Public/UI/PAPlayerVitalsTypes.h:70` | `UUserWidget` **headless data-model + GAS delegates** (KHÔNG `RebuildWidget`, KHÔNG `WidgetTree`, KHÔNG có `WBP_*`) | **Không có visual / không có art** (vẽ rỗng hoàn toàn trên viewport) | 9 | **Thiếu hẳn** *(visual)* / **Lệch nặng** *(tổng thể)* |
| **5. HUD Boss** | `Source/ProjectAscendant/Public/UI/PABossHealthWidget.h:24`<br>`Source/ProjectAscendant/Public/UI/PABossHUDTypes.h:81` | `UUserWidget` **headless data-model + GAS delegates** (KHÔNG `RebuildWidget`, KHÔNG `WidgetTree`, KHÔNG có `WBP_*`) | **Không có visual / không có art** (vẽ rỗng hoàn toàn trên viewport) | 9 | **Thiếu hẳn** *(visual)* / **Lệch nặng** *(tổng thể)* |
| **6. Chữ sát thương nổi (FCT)** | `Source/ProjectAscendant/Public/UI/PAFloatingCombatTextComponent.h:27`<br>`Source/ProjectAscendant/Public/UI/PACombatTextTypes.h:155` | `UActorComponent` **headless object pool** (`FPACombatTextPool`, max 50), KHÔNG có widget/canvas renderer | **Không có visual / không có art** (chưa có bất kỳ lớp render hay lời gọi spawn nào từ combat) | 8 | **Thiếu hẳn** *(renderer & wiring)* |
| **7a. Menu Cửa hàng / Smuggler** | `Source/ProjectAscendant/Public/UI/PAMerchantShopWidget.h:32`<br>`Source/ProjectAscendant/Public/UI/PAShopForgeUITypes.h:148` | `UUserWidget` **headless data-model + RPC router** (`UPAServiceRequestComponent`), KHÔNG `RebuildWidget`/`WidgetTree`/`WBP_*` | **Không có visual / không có art** (vẽ rỗng hoàn toàn khi bấm `[F]`) | 12 | **Thiếu hẳn** *(visual)* / **Lệch nặng** *(logic thiếu nhiều tab/inventory)* |
| **7b. Menu Lò rèn** | `Source/ProjectAscendant/Public/UI/PABlacksmithForgeWidget.h:31`<br>`Source/ProjectAscendant/Public/UI/PAShopForgeUITypes.h:273` | `UUserWidget` **headless data-model + RPC router** (`UPAServiceRequestComponent`), KHÔNG `RebuildWidget`/`WidgetTree`/`WBP_*` | **Không có visual / không có art** (vẽ rỗng hoàn toàn khi bấm `[F]`) | 13 | **Thiếu hẳn** *(visual)* / **Lệch nặng** *(chỉ nối 1/12 RPC)* |
| **8. CommonUI & Cấu hình UI** | `ProjectAscendant.uproject:52`<br>`Source/ProjectAscendant/ProjectAscendant.Build.cs:25-35`<br>`Config/DefaultEngine.ini` | Plugin bật & module đã link, nhưng **0/7 widget** dùng `UCommon*` và **0 cấu hình** trong `Config/*.ini` | Không có font asset, không có CommonUI Input Data / Style | 6 | **Lệch nặng** |

> **Kết luận cốt lõi**: Trong 7 `UUserWidget` của `Source/`, chỉ có **2 màn đầu game** (`UPALoginWidget`, `UPACharacterSelectWidget`) dựng trực tiếp cây Slate trong `RebuildWidget()`. Đối với `UPAGameplayHUDWidget`, việc `PromptTextBlock` (gợi ý phím `[F]`) hay toàn bộ `RootCanvas` có hiện lên màn hình hay không **chưa kiểm chứng runtime**: `RootCanvas` được tạo và gán vào `WidgetTree->RootWidget` bên trong `NativeConstruct()` (`PAGameplayHUDWidget.cpp:41-63,78-88`), mà theo vòng đời `UUserWidget`, `NativeConstruct()` chạy **sau** `RebuildWidget()` đã lấy root Slate — do đó có nguy cơ cả `RootCanvas` (kể cả prompt lẫn 4 widget con) đều không hiện ra viewport. *(Nguyên nhân tiềm năng thứ hai này đặc biệt quan trọng: nếu chỉ thêm `WBP_*` cho 4 widget con mà không sửa cách dựng root của `UPAGameplayHUDWidget`, màn hình vẫn có thể không hiện gì.)* Toàn bộ 4 widget in-game (`UPAPlayerVitalsWidget`, `UPABossHealthWidget`, `UPAMerchantShopWidget`, `UPABlacksmithForgeWidget`) và `UPAFloatingCombatTextComponent` đều là **vỏ dữ liệu headless không có tầng hiển thị** (không có Slate/UMG `WidgetTree` trong C++ và không có Blueprint `WBP_*` nào trong `Content/`).

---

## 2. Kiểm Kê Chi Tiết Từng Màn

### 2.1 Màn Đăng Nhập / Đăng Ký / Fast Playtest

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PALoginWidget.h:31`: `class PROJECTASCENDANT_API UPALoginWidget : public UUserWidget` (enum `EPALoginViewMode` tại `PALoginWidget.h:17-22`: `Login`, `Register`, `FastPlaytest`).
  - `Source/ProjectAscendant/Private/UI/PALoginWidget.cpp:1-552`.
  - Backend mock liên kết: `Source/ProjectAscendant/Public/Account/PAAccountSubsystem.h:92` (`UPAAccountSubsystem : public UGameInstanceSubsystem`) và `Private/Account/PAAccountSubsystem.cpp:1-296`.
  - Asset UMG `WBP_LoginScreen`: **không tìm thấy** (theo kiểm kê git `Content/` không có `.uasset` UI hay `WBP_*`).
- **Cách dựng**: **Slate C++ thuần** trong `UPALoginWidget::RebuildWidget()` (`PALoginWidget.cpp:234-552`), dùng `SBorder`, `SBox`, `SVerticalBox`, `SHorizontalBox`, `STextBlock`, `SEditableTextBox`, `SCheckBox`, `SButton`. KHÔNG dùng CommonUI dù comment đầu class ghi sai *"Lớp cơ sở C++ cho giao diện CommonUI"* (`PALoginWidget.h:27`).
- **Ai tạo & thêm vào viewport**:
  - `APABasePlayerController::APABasePlayerController()` gán mặc định `LoginWidgetClass = UPALoginWidget::StaticClass()` (`Source/ProjectAscendant/Private/Controller/PABasePlayerController.cpp:42`).
  - `APABasePlayerController::BeginPlay()` tạo khi `IsLocalController()` và chưa `IsLoggedIn()`: `ActiveLoginWidget = CreateWidget<UPALoginWidget>(this, LoginWidgetClass); ActiveLoginWidget->AddToViewport(100);` (`PABasePlayerController.cpp:65-81`), đặt `FInputModeGameAndUI`, `bShowMouseCursor = true`.
  - Khi đăng nhập thành công (`HandleLoginSuccess`, `PALoginWidget.cpp:145-153`), widget tự gọi `OpenCharacterSelection()` (`PALoginWidget.cpp:155-182`) để `RemoveFromParent()` và thêm `UPACharacterSelectWidget` ở Z-order `100`.
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art**: 100% placeholder khối màu `SBorder` (`BorderBackgroundColor`) + nút `SButton` mặc định engine + ký tự Unicode (`⚔`, `✦`, `⚡`). Không có texture/sprite/material/VFX/SFX.
  - **Font & cỡ chữ** (`PALoginWidget.cpp:236-240`, toàn bộ dùng `FCoreStyle::GetDefaultFontStyle` — Roboto mặc định Engine):
    - `TitleFont`: `"Bold"`, `24` (`:236`)
    - `SubtitleFont`: `"Italic"`, `11` (`:237`)
    - `LabelFont`: `"Regular"`, `11` (`:238`)
    - `ButtonFont`: `"Bold"`, `12` (`:239`)
    - `StatusFont`: `"Regular"`, `10` (`:240`)
  - **Màu hard-code (`FLinearColor`)**:
    - Trạng thái lỗi: `FLinearColor(1.0f, 0.35f, 0.35f, 1.0f)` (`PALoginWidget.cpp:59`, ~`#FF5959`)
    - Trạng thái thành công: `FLinearColor(0.35f, 0.95f, 0.55f, 1.0f)` (`:59`, ~`#59F28C`)
    - `GoldColor`: `(0.85f, 0.72f, 0.38f, 1.0f)` (`:242`, ~`#D9B861`)
    - `SubtitleColor`: `(0.65f, 0.65f, 0.70f, 1.0f)` (`:243`, ~`#A6A6B3`)
    - `DarkBgColor`: `(0.05f, 0.06f, 0.08f, 0.94f)` (`:244`)
    - `CardBgColor`: `(0.09f, 0.10f, 0.13f, 0.90f)` (`:245`)
    - Nền che toàn màn: `(0.0f, 0.0f, 0.0f, 0.75f)` (`:435`)
    - Nút Đăng nhập: `(0.20f, 0.16f, 0.10f, 1.0f)` (`:303`)
    - Nút Đăng ký: nền `(0.12f, 0.18f, 0.22f, 1.0f)` (`:372`), chữ `(0.6f, 0.85f, 1.0f)` (`:378`)
    - Nút Fast Play & chữ tab Fast Play: nền `(0.18f, 0.14f, 0.22f, 1.0f)` (`:420`), chữ `(0.9f, 0.7f, 1.0f)` (`:426,517`)
    - Nền 3 nút tab: `(0.15f, 0.15f, 0.18f, 1.0f)` (`:479,495,511`)
    - *(Kiểm tra cách ly đỏ PK `#9E1A1A`: không dùng `#9E1A1A`.)*
  - **Chuỗi hiển thị cho người chơi** (`PALoginWidget.cpp` + `PAAccountSubsystem.cpp`):
    - Tiêu đề: `"PROJECT ASCENDANT"` (`PALoginWidget.cpp:452`) — **tên mã cũ**, lẫn tiếng Anh với phụ đề `"2.5D Isometric HD-2D Dark Fantasy Action RPG"` (`:463`).
    - Tab: `"Đăng Nhập"` (`:483`), `"Đăng Ký"` (`:499`), `"Fast Play"` (`:515`, lẫn Anh–Việt).
    - Pre-fill ô Login: `"player@ascendant.realm"` (`:263`), `"Ascendant2026!"` (`:280`), hint `"nhap.email@domain.com"` (`:264`).
    - Label/Checkbox/Button: `"Địa Chỉ Email:"` (`:254`), `"Mật Khẩu:"` (`:271`), `" Ghi nhớ phiên đăng nhập (Auto-Login)"` (`:291`), `"⚔  ĐĂNG NHẬP VÀO THẾ GIỚI  ⚔"` (`:307`), `"Địa Chỉ Email Mới:"` (`:322`), `"Mật Khẩu (Ít nhất 8 ký tự):"` (`:338`), `"Xác Nhận Mật Khẩu:"` (`:354`), `"✦  TẠO TÀI KHOẢN MỚI  ✦"` (`:376`), `"Chế độ kiểm thử nhanh (1-Click) dành cho Developer & QA..."` (`:391`), `"Tên Nhân Vật Dev:"` (`:401`), `"DevHero_01"` (`:410-411`), `"⚡  1-CLICK VÀO CHỌN NHÂN VẬT  ⚡"` (`:424`), `"Vui lòng đăng nhập hoặc chọn Fast Playtest để bắt đầu."` (`:544`).
    - Thông báo trạng thái runtime (cứng bằng `TEXT()`, chưa đi qua `NSLOCTEXT`): `PALoginWidget.cpp:28,68,74,89,95,100,117,123-124,147` và `PAAccountSubsystem.cpp:52,67,75,113,122,131,251`.
- **Test tự động liên quan**:
  - `ProjectAscendant.Account.AuthTokenHandshake` (`Source/ProjectAscendant/Private/Account/PAAccountTests.cpp:19-22`) — chỉ test `UPAAccountSubsystem`, KHÔNG test `UPALoginWidget`.
  - `ProjectAscendant.Integration.PlayableSlice` (`Source/ProjectAscendant/Private/Integration/PAPlayableSliceIntegrationTests.cpp:39-42`) — chỉ kiểm tra `UPAAccountSubsystem` & `SetupGameplayHUD`.
  - Test riêng cho `UPALoginWidget`: **không tìm thấy** (đã thử đọc `Private/UI/PALoginTests.cpp`, `Private/UI/PALoginWidgetTests.cpp`, `Private/Tests/PALoginTests.cpp`).
- **Chỗ LỆCH so với tài liệu**:
  1. **Tên game cũ**: Code hiển thị `"PROJECT ASCENDANT"` (`PALoginWidget.cpp:452`) ↔ N1 đổi tên game canon sang **Mortal Ascension** (`production/PROGRESS.md:1144`, `Config/DefaultGame.ini:2-3`).
  2. **Sai lớp cha CommonUI**: `UPALoginWidget : public UUserWidget` (`PALoginWidget.h:31`) ↔ `design/gdd/authentication-account-system.md:6` & `design/ux/interaction-patterns.md:18,23` yêu cầu CommonUI (`UCommonActivatableWidget`).
  3. **Dữ liệu pre-fill Login đăng nhập thất bại**: Widget điền sẵn `player@ascendant.realm` / `Ascendant2026!` (`PALoginWidget.cpp:263,280`) ↔ `PAAccountSubsystem.cpp:16-17` chỉ seed tài khoản mặc định `tester@ascendant.com` / `ascendant123`.
  4. **Mâu thuẫn độ dài mật khẩu tối thiểu**: Nhãn UI ghi `"Mật Khẩu (Ít nhất 8 ký tự):"` (`PALoginWidget.cpp:338`) ↔ `PAAccountSubsystem.cpp:248` và `authentication-account-system.md:38,162` quy định tối thiểu **6 ký tự**.
  5. **Thiếu nút con mắt xem trước mật khẩu**: `SEditableTextBox.IsPassword(true)` không có nút toggle (`PALoginWidget.cpp:281,347,363`) ↔ `authentication-account-system.md:33` yêu cầu *"có nút biểu tượng con mắt để xem trước mật khẩu"*.
  6. **Thiếu 3 nút preset `[Tester 1]`, `[Tester 2]`, `[Tester 3]` và nhãn nút**: Code chỉ có 1 ô nhập `DevHero_01` + 1 nút `"⚡ 1-CLICK VÀO CHỌN NHÂN VẬT ⚡"` đặt trong tab riêng (`PALoginWidget.cpp:384-429`) ↔ `authentication-account-system.md:41-44` yêu cầu 3 nút `[Tester 1]`, `[Tester 2]`, `[Tester 3]` + ô `Tên Tùy Chọn` + nút `Vào Game Ngay`.
  7. **Dev Fast Playtest không ẩn trong bản Shipping**: Không có `#if !UE_BUILD_SHIPPING` (`PALoginWidget.cpp:384-429,505-520`) ↔ `authentication-account-system.md:42` quy định chỉ dành cho Development/Playtest.
  8. **Cỡ chữ quá nhỏ so với chuẩn Accessibility**: Body/Label `10–11pt` (`PALoginWidget.cpp:237-240`) ↔ `design/accessibility-requirements.md:48` yêu cầu Menu Body Text **tối thiểu 24px @1080p**.
  9. **Thiếu style Dark Fantasy / Chamfer 45° / VFX / SFX**: Khối `SBorder` vuông phẳng, không viền vát góc 45°, không hậu cảnh khói sương & lửa tím, không âm thanh lật sách/chuông đồng (`PALoginWidget.cpp:432-551`) ↔ `authentication-account-system.md:25-28`, `design/art/art-bible.md:70`.
  10. **Tab đang chọn không đổi visual highlight**: `HandleSwitchTab` chỉ đổi visibility của 3 container, không đổi màu/trạng thái tab button (`PALoginWidget.cpp:216-232`) ↔ `interaction-patterns.md:56-60`.
  11. **Chuỗi map thực tế lệch GDD**: `Config/DefaultEngine.ini:9-11` vào thẳng `L_VerdantFrontier_Outpost` rồi vẽ `UPALoginWidget` đè lên map chơi ↔ `authentication-account-system.md:65` quy định `LoginMap → CharacterSelectMap → OpenWorldMap` (dù `Scripts/build_frontend_maps.py:133-134` tạo 2 map này nhưng chúng chưa được dùng làm `GameDefaultMap`).
  12. **Lẫn Anh–Việt ở nhãn UI & thiếu localization ở chuỗi lỗi**: Nhãn `"(Auto-Login)"` (`PALoginWidget.cpp:291`) và tab `"Fast Play"` (`:515`) đã dùng `NSLOCTEXT` nhưng vẫn lẫn Anh–Việt; riêng các chuỗi thông báo trạng thái/lỗi runtime (`PALoginWidget.cpp:28,68,74,89,95,100,117,123-124,147` và `PAAccountSubsystem.cpp:52,67,75,113,122,131,251`) viết cứng bằng `TEXT(...)`, chưa đi qua `NSLOCTEXT` ↔ `DECISIONS.md:265`.
- **Mức độ**: **Lệch nặng**.

---

### 2.2 Màn Chọn Nhân Vật

> **Phụ thuộc (ghi chú 2026-11-30)**: ngày 2026-11-29 chủ dự án đề xuất luồng chọn nghề mới: tạo nhân vật **không chọn nghề**, người chơi chọn nghề qua nhiệm vụ sau đoạn mở đầu. Quyết định này sẽ được ghi ở một PR tài liệu riêng (nhánh `docs/class-choice-quest-flow`), chưa push lúc viết ghi chú. Nếu được merge, màn này chỉ còn tạo nhân vật (tên, giới tính, ngoại hình) và liệt kê nhân vật đã có. Các mục dưới đây về thẻ class, Acolyte, biểu đồ radar và độ khó mô tả code hiện tại theo thiết kế cũ, phải xem lại theo luồng mới trước khi làm. Xem `production/plans/ui-direction-owner-choices-2026-11-29.md` mục 4.

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PACharacterSelectWidget.h:22`: `class PROJECTASCENDANT_API UPACharacterSelectWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PACharacterSelectWidget.cpp:1-491`.
  - `Source/ProjectAscendant/Public/UI/PACharacterSelectTypes.h:14,27,77` (`EPACharacterClass`, `FPACharacterClassInfo`, `FPACharacterClassRegistry`) và `Private/UI/PACharacterSelectTypes.cpp:1-92`.
- **Cách dựng**: **Slate C++ thuần** trong `UPACharacterSelectWidget::RebuildWidget()` (`PACharacterSelectWidget.cpp:182-491`), khung cố định `960×640` (`:205-206`), cột trái 3 card cứng (`Vanguard`, `Ranger`, `Arcanist`, rộng `300px`), cột phải panel chi tiết chỉ gồm `STextBlock`. KHÔNG dùng CommonUI.
- **Ai tạo & thêm vào viewport**:
  - `UPALoginWidget::OpenCharacterSelection()` tạo `CreateWidget<UPACharacterSelectWidget>(PC, TargetClass)` và gọi `CharSelectWidget->AddToViewport(100)` (`PALoginWidget.cpp:155-179`).
  - Xác nhận: `ConfirmSelectionAndEnterWorld()` (`PACharacterSelectWidget.cpp:61-98`) lưu `SelectedCharacterClass` vào `UPAAccountSubsystem`, gọi `RemoveFromParent()`, đặt `FInputModeGameOnly` (`bShowMouseCursor = true`), gọi `PABasePC->SetupGameplayHUD()`, và chỉ gọi `UGameplayStatics::OpenLevel(World, TargetGameWorldMapName)` (`L_VerdantFrontier_Outpost`) nếu không phải `NM_Client` và chưa ở map đích.
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art**: Trong widget hiển thị là **100% placeholder chữ & khối màu** (không có `SImage` hay preview sprite/paperdoll dù `FPACharacterClassInfo` có khai báo đường dẫn spritesheet thật tại `PACharacterSelectTypes.cpp:31,54,77`: `/Game/Art/Characters/Vanguard/Textures/T_Vanguard_Spritesheet`, `/Game/art/characters/ranger_pixel_spritesheet`, `/Game/art/characters/arcanist_pixel_spritesheet` — chú ý lẫn hoa thường `Art` vs `art`!). Cũng có emoji Unicode (`⚔`, `🏹`, `🔮`, `✦`).
  - **Font & cỡ chữ** (`PACharacterSelectWidget.cpp:184-191`, toàn bộ `FCoreStyle::GetDefaultFontStyle` Roboto):
    - `TitleFont` Bold `22` (`:184`), `SubtitleFont` Italic `11` (`:185`), `CardTitleFont` Bold `14` (`:186`), `CardSubFont` Regular `10` (`:187`), `HeaderFont` Bold `18` (`:188`), `BodyFont` Regular `11` (`:189`), `BoldBodyFont` Bold `11` (`:190`), `ButtonFont` Bold `13` (`:191`).
  - **Màu hard-code (`FLinearColor`)**:
    - `GoldColor` / `ActiveBorderColor`: `(0.85f, 0.72f, 0.38f, 1.0f)` (`PACharacterSelectWidget.cpp:153,193`)
    - `InactiveBorderColor`: `(0.20f, 0.22f, 0.28f, 0.7f)` (`:154,197`)
    - `SubtitleColor`: `(0.65f, 0.65f, 0.70f, 1.0f)` (`:194`)
    - `DarkBgColor`: `(0.04f, 0.05f, 0.07f, 0.95f)` (`:195`)
    - `CardBgColor`: `(0.08f, 0.09f, 0.12f, 0.90f)` (`:196`)
    - Nền ngoài: `(0.0f, 0.0f, 0.0f, 0.80f)` (`:202`)
    - Role accent xanh dương: `(0.5f, 0.8f, 1.0f)` (`:288,332,376,430`)
    - Tên Ranger xanh lá: `(0.4f, 0.9f, 0.6f)` (`:314`)
    - Tên Arcanist tím: `(0.85f, 0.55f, 1.0f)` (`:358`)
    - Lore trắng xám: `(0.85f, 0.85f, 0.88f)` (`:419`)
    - Weapon vàng kem: `(0.9f, 0.8f, 0.6f)` (`:439`)
    - Hộp chỉ số: nền `(0.05f, 0.06f, 0.08f, 0.85f)` (`:447`), chữ `(0.95f, 0.95f, 0.95f)` (`:453`)
    - Danh sách kỹ năng: `(0.80f, 0.85f, 0.90f)` (`:464`)
    - Nút vào game: `(0.24f, 0.18f, 0.08f, 1.0f)` (`:475`)
    - *(Không dùng `#9E1A1A`.)*
  - **Chuỗi hiển thị cho người chơi**:
    - Tiêu đề: `"CHỌN CHỨC NGHIỆP KHỞI ĐẦU"` (`PACharacterSelectWidget.cpp:220`).
    - Phụ đề: **`"4 Chức Nghiệp Nền Tảng (foundational-classes.md) — Định hình bản sắc chiến đấu và cây kỹ năng"`** (`:230`) — lộ tên file nội bộ `foundational-classes.md`, ghi `"4 Chức Nghiệp"` trong khi chỉ có 3 card, và nhắc `"cây kỹ năng"`!
    - 3 tên class tiếng Việt cũ, khác DECISIONS §2 (lệch N1) — xem `PACharacterSelectTypes.cpp:14,37,60` và `PACharacterSelectWidget.cpp:268,312,356` (`production/PROGRESS.md:1164` đã xếp các chuỗi này vào N7).
    - Chuỗi chỉ số lẫn Anh–Việt: `"Máu Tối Đa (Max HP): ... | Thể Lực (Stamina): ... | Nội Lực (Mana): ...\nThế Đứng (Posture): ... | Tốc Độ Chạy: ... cm/s"` (`:134`), `"Bộ Kỹ Năng Khởi Đầu (Starter Kit):"` (`:145`), `"[Slot %d] %s"` (`:148`).
    - Nút xác nhận: `"✦  BƯỚC VÀO THẾ GIỚI GAME (THỊ TRẤN TIỀN TRẠM)  ✦"` (`:479`) — dùng tên cũ `"THỊ TRẤN TIỀN TRẠM"` thay vì tên thành canon **Verdant Bastion**.
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.CharacterSelectTextures` (`Source/ProjectAscendant/Private/UI/PACharacterSelectTests.cpp:18-21`): kiểm tra 3 đường dẫn texture của Vanguard, Ranger, Arcanist tồn tại, khác nhau và có `TextureFilter::TF_Nearest`. KHÔNG test widget UI hay class thứ 4 `Acolyte`.
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn class nền tảng thứ 4 `Acolyte` (Tập Sự)**: `EPACharacterClass` chỉ có 3 giá trị (`PACharacterSelectTypes.h:14-19`) và `SelectNextClass`/`SelectPreviousClass` hard-code `TotalClasses = 3` (`PACharacterSelectWidget.cpp:43,51`) ↔ `DECISIONS.md:25,40-41` và `design/gdd/foundational-classes.md:42-52,407` quy định **4 class T1 nền tảng** (Vanguard, Ranger, Arcanist, **Acolyte**).
  2. **Phụ đề lộ tên file kỹ thuật & mâu thuẫn với chính UI**: `"4 Chức Nghiệp Nền Tảng (foundational-classes.md) — ... cây kỹ năng"` (`PACharacterSelectWidget.cpp:230`) ↔ vừa lệch số card thật (3), vừa lộ tên file `.md`, vừa nhắc *"cây kỹ năng"* (Talent Tree đã bị gỡ bỏ ở `DECISIONS.md:195`).
  3. **Tên tiếng Việt 3 class lệch DECISIONS §2 & N1**: Code vẫn dùng 3 tên class tiếng Việt cũ, khác DECISIONS §2 — xem `PACharacterSelectTypes.cpp:14,37,60` và `PACharacterSelectWidget.cpp:268,312,356` ↔ `DECISIONS.md:28,33,37,41,264` & `production/PROGRESS.md:1140,1164`: tên tiếng Anh là canon duy nhất, chú thích tiếng Việt chuẩn là `Vanguard` (Tiên Phong), `Ranger` (Xạ Thủ), `Arcanist` (Bí Thuật Sư), `Acolyte` (Tập Sự). Lưu ý `production/PROGRESS.md:1164` đã xếp các chuỗi hiển thị này vào N7.
  4. **Thiếu chọn giới tính Nam / Nữ**: Không có trường/nút chọn giới tính (`PACharacterSelectWidget.h`) ↔ `DECISIONS.md:325` (N5 lô 1, 2026-11-29) bắt buộc **mỗi class trong 16 class đều có bản nam và bản nữ**.
  5. **Không hiển thị 2D Paperdoll Sprite Preview & animation**: Chỉ hiện text (`PACharacterSelectWidget.cpp:384-485`) ↔ `foundational-classes.md:408` yêu cầu hiển thị nhân vật 2D Paperdoll mặc giáp/vũ khí T1 đang chạy animation đặc trưng.
  6. **Thiếu Biểu đồ Radar 5 trục & sao độ khó (1–5 sao)**: Chỉ in 2 dòng số nguyên (`PACharacterSelectWidget.cpp:133-141`) ↔ `foundational-classes.md:407,409` yêu cầu xếp hạng độ khó 1–5 sao trên card và biểu đồ Radar 5 trục (Sinh Tồn, Sát Thương, Cơ Động, Khống Chế, Hỗ Trợ).
  7. **Danh sách kỹ năng khởi đầu & vũ khí lệch GDD** *(trong `foundational-classes.md`, bộ khởi đầu gồm **2 chủ động (Q, E) + 1 nội tại (Passive 1)** tại `:71-74,89-92,106-109`; ô R/F là kỹ năng mở rộng học từ Sách Kỹ Năng tại `:75-77,93-95,110-112`; còn `"Thế Thủ & Perfect Parry"`, `"Nhịp Lướt Tật Phong"`, `"Quá Tải Ma Lực (Arcane Surge)"` là cơ chế độc quyền có trong GDD tại `:65,85,103`, không phải chỗ lệch)*:
     - **Vanguard**: Vũ khí `PACharacterSelectTypes.cpp:19` ghi `"Kiếm Sắt & Khiên Thép"` ↔ `foundational-classes.md:52` là `"Kiếm Sắt + Khiên Sắt Vuông"`. Về kỹ năng (`:25-30`): `"Khiên Kích (Shield Bash)"` (`:26`) **đúng GDD** (`:72`) và `"Thế Thủ & Perfect Parry"` (`:28`) khớp cơ chế độc quyền (`:65`); chỗ lệch là `:27` ghi `"Kiếm Khí Trảm (Blade Arc)"` (GDD `:73` là *"Trảm Vòng Cung (Blade Arc)"*), `:29` thêm `"Đòn Trừng Phạt (Posture Finisher)"` (không có trong Starter Kit `:71-74`), và thiếu Passive 1 *"Thế Đứng Kiên Định (Unyielding Stance)"* (`:74`).
     - **Ranger**: Vũ khí `PACharacterSelectTypes.cpp:42` ghi `"Cung Săn Tật Phong"` ↔ `foundational-classes.md:52` là `"Cung Săn Gỗ"`. Về kỹ năng (`:48-53`): `"Xuyên Tâm Tiễn (Piercing Shot)"` (`:49`) và `"Lưới Bẫy Chông (Caltrop Trap)"` (`:50`) **đúng** 2 chủ động khởi đầu GDD (`:90-91`), còn `"Nhịp Lướt Tật Phong (Dash Cancel)"` (`:51`) khớp cơ chế độc quyền *"Nhịp Lướt Tật Phong (Acrobatic Momentum)"* (`:85`, chỉ khác chú thích trong ngoặc); chỗ lệch là `:52` đưa `"Mưa Tên Tử Thần (Arrow Rain)"` (kỹ năng mở rộng ô R học từ sách ở `:93-94`) vào mục *"Starter Kit"* (`PACharacterSelectWidget.cpp:145`), và thiếu Passive 1 *"Bộ Pháp Nhanh Nhẹn (Fleetfoot)"* (`:92`).
     - **Arcanist**: Vũ khí `PACharacterSelectTypes.cpp:65` ghi `"Trượng Cổ Thuật Khắc Ấn"` ↔ `foundational-classes.md:52` là `"Trượng Gỗ Khắc Ấn"`. Về kỹ năng (`:71-76`): `"Quá Tải Ma Lực (Arcane Surge)"` (`:73`) **đúng** là cơ chế độc quyền có trong GDD (`:103`); chỗ lệch là `:72` ghi `"Xoáy Nghịch Ma Pháp (Gravity Singularity)"` (GDD `:107` là *"Xoáy Hút Ma Pháp (Gravity Pull)"*), `:74-75` ghi `"Trượng Kích Năng Lượng"` và `"Khiên Hộ Thể (Mana Shield)"` (lệch với Active 2 *"Sóng Đẩy Lùi (Force Wave)"* `:108` và Passive 1 *"Dòng Chảy Huyền Bí (Leyline Conduit)"* `:109`; GDD chỉ có Passive 3 mở rộng *"Hộ Thể Ma Đạo (Arcane Ward)"* ở `:114`).
  8. **Đường dẫn AnimBP & hoa thường `Content/Art` vs `Content/art` lẫn lộn**: Vanguard dùng `/Game/Art/Characters/Vanguard/...` (`PACharacterSelectTypes.cpp:31-32`), còn Ranger và Arcanist dùng `/Game/art/characters/...` và trỏ tạm vào `ABP_Vanguard` (`:54-55,77-78`).
  9. **Tên thành hiển thị cũ**: Nút ghi `"THỊ TRẤN TIỀN TRẠM"` (`PACharacterSelectWidget.cpp:479`) ↔ tên thành canon của vùng `Verdant Frontier` là **Verdant Bastion** (`DECISIONS.md:295`).
  10. **Thiếu hiển thị tên tài khoản & nút Quay lại / Đăng xuất**: Không có đường quay về màn Login (`PACharacterSelectWidget.cpp:212-488`).
  11. **Không kế thừa `UCommonActivatableWidget` & không hỗ trợ Gamepad/Focus routing**: `PACharacterSelectWidget.h:22` kế thừa `UUserWidget` (`interaction-patterns.md:23,129-135`).
  12. **Khung kích thước cứng `960×640` & cỡ chữ `10–14pt`**: Không responsive và nhỏ hơn mức 24px @1080p (`accessibility-requirements.md:48`).
  13. **Chỉ đồng bộ 3 class qua `Server_SetCharacterClass`**: `PABasePlayerController.cpp:112-132` và `PABaseCharacter.cpp:141-151` chưa nhận diện `Class.Line.Faith.Acolyte`.
- **Mức độ**: **Lệch nặng**.

---

### 2.3 HUD Gameplay Tổng

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PAGameplayHUDWidget.h:44`: `class PROJECTASCENDANT_API UPAGameplayHUDWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PAGameplayHUDWidget.cpp:1-316`.
- **Cách dựng**: **UMG C++ programmatic** qua `UWidgetTree` + `UCanvasPanel* RootCanvas` trong `EnsureChildWidgetsCreated()` (`PAGameplayHUDWidget.cpp:76-180`), được gọi từ `NativeConstruct()` (`:41-63`). **Chưa kiểm chứng runtime**: vì `RootCanvas` chỉ được tạo và gán `WidgetTree->RootWidget = RootCanvas` (`:78-88`) bên trong `NativeConstruct()` — chạy **sau** khi `UUserWidget::RebuildWidget()` đã lấy root Slate — có rủi ro toàn bộ `RootCanvas` (kể cả `PromptTextBlock` lẫn 4 widget con) không hiện lên viewport. Gắn 5 phần tử con vào `RootCanvas`:
  1. `VitalsWidget` (`UPAPlayerVitalsWidget`): `SetPosition(FVector2D(24.0f, 24.0f))`, `SetAutoSize(true)` — **anchor mặc định `(0,0)` = GÓC TRÊN TRÁI** (`:100-104`).
  2. `BossHealthWidget` (`UPABossHealthWidget`): anchor `(0.5, 0.0)`, alignment `(0.5, 0.0)`, position `(0, 32)`, `AutoSize(true)` (`:117-123`).
  3. `ShopWidget` (`UPAMerchantShopWidget`): anchor `(0.5, 0.5)`, alignment `(0.5, 0.5)`, `AutoSize(true)` (`:136-141`).
  4. `ForgeWidget` (`UPABlacksmithForgeWidget`): anchor `(0.5, 0.5)`, alignment `(0.5, 0.5)`, `AutoSize(true)` (`:154-159`).
  5. `PromptTextBlock` (`UTextBlock`): anchor `(0.5, 1.0)`, alignment `(0.5, 1.0)`, position `(0, -96)`, `AutoSize(true)` (`:171-177`).
- **Ai tạo & thêm vào viewport**:
  - `APABasePlayerController::APABasePlayerController()` gán `GameplayHUDWidgetClass = UPAGameplayHUDWidget::StaticClass()` (`PABasePlayerController.cpp:43`).
  - `APABasePlayerController::SetupGameplayHUD()` (`PABasePlayerController.cpp:142-162`) tạo `CreateWidget<UPAGameplayHUDWidget>(this, GameplayHUDWidgetClass)` và gọi `ActiveGameplayHUDWidget->AddToViewport(10)` (chỉ trên `IsLocalController()`), rồi gọi `InitializeHUD(this, Cast<APABaseCharacter>(GetPawn()))`.
  - Được gọi tại: `BeginPlay()` (nếu đã logged in, `:85`), `OnPossess()` (`:95`), `AcknowledgePossession()` (`:104`), và `UPACharacterSelectWidget::ConfirmSelectionAndEnterWorld()` (`PACharacterSelectWidget.cpp:82`).
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art**: **Không có bất kỳ art, brush, nền, viền hay icon nào**. Phần tử duy nhất có khai báo widget hiển thị chữ là `PromptTextBlock` dùng font/màu mặc định của `UTextBlock` (Roboto trắng, không khung, không bóng đổ — và **chưa kiểm chứng runtime** do cách gán `RootCanvas` trong `NativeConstruct()`).
  - **Màu hard-code**: Không có `FLinearColor` nào được đặt trong `PAGameplayHUDWidget.cpp`.
  - **Font & cỡ chữ**: Không thiết lập (mặc định engine của `UTextBlock`).
  - **Chuỗi hiển thị cho người chơi** (được truyền từ `APABasePlayerController::PlayerTick()`, `PABasePlayerController.cpp:231-240`, toàn bộ `TEXT(...)` không qua `NSLOCTEXT`):
    - `"[F] Tương Tác"` (`:231`)
    - `"[F] Giao Dịch (Thương Nhân)"` (`:234`)
    - `"[F] Rèn / Sửa Đồ (Lò Rèn)"` (`:238`)
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.GameplayHUD` (`Source/ProjectAscendant/Private/UI/PAGameplayHUDTests.cpp:34-37`): kiểm tra AC-1..AC-5 (khởi tạo 4 sub-widget + `PromptTextBlock`, `ShowBossHUD`/`HideBossHUD`, `OpenShop`/`OpenForge` mutual exclusion, `SetInteractionPrompt`, actor Forge & Smuggler).
  - `ProjectAscendant.Integration.PlayableSlice` (`Source/ProjectAscendant/Private/Integration/PAPlayableSliceIntegrationTests.cpp:39-42`).
- **Chỗ LỆCH so với tài liệu**:
  1. **Rủi ro vòng đời `UUserWidget` khiến cả `RootCanvas` có thể không hiện (chưa kiểm chứng runtime)**: `RootCanvas` được tạo và gán vào `WidgetTree->RootWidget` bên trong `NativeConstruct()` (`PAGameplayHUDWidget.cpp:41-63,78-88`), chạy **sau** `RebuildWidget()`. Do đó, ngay cả `PromptTextBlock` lẫn 4 widget con có thể đều không vẽ lên viewport — chỉ gắn thêm `WBP_*` cho 4 widget con mà không sửa cách dựng root của `UPAGameplayHUDWidget` vẫn có thể không hiện gì.
  2. **Vị trí cụm Vitals sai góc màn hình**: Đặt tại `(24, 24)` với anchor mặc định `(0, 0)` = **GÓC TRÊN TRÁI** (`PAGameplayHUDWidget.cpp:100-104`) ↔ `design/gdd/combat-hud.md:16,46` quy định cụm Vitals nằm ở **Góc Dưới Trái** (`400×160px`).
  3. **Thiếu Action Deck 4 ô, 3 Passive Gems, Quickbar 4 ô & Class Resource HUD**: Không có slot hay sub-widget nào (`PAGameplayHUDWidget.h:150-174`) ↔ `combat-hud.md:54`, `foundational-classes.md:396-403`, `inventory-system.md:95-98`.
  4. **Thiếu tầng hiển thị Floating Combat Text**: `SpawnCombatText()` chỉ chuyển tiếp dữ liệu vào `UPAFloatingCombatTextComponent` (`PAGameplayHUDWidget.cpp:223-243`), không có canvas/widget nào vẽ các instance đang active lên màn hình ↔ `combat-hud.md:58-62`.
  5. **Thiếu hiệu ứng Post-Process / Overlay Vignette (Máu thấp & Kiệt sức)**: Không có widget/material overlay hay liên kết post-process (`PAGameplayHUDWidget.cpp`) ↔ `combat-hud.md:64-66,79`.
  6. **Prompt tương tác screen-space tĩnh, xung đột phím `E`/`F` & lệch bán kính tương tác**: Dùng `UTextBlock` phẳng ở đáy màn hình với phím cứng `[F]` (`PAGameplayHUDWidget.cpp:164-179`, `PABasePlayerController.cpp:231-240,268`) ↔ `interaction-patterns.md:38,97-104` yêu cầu 2.5D World-Space Billboard neo trên NPC với phím `[E]`/`[X]` tự đổi qua CommonUI. Tuy nhiên, đang có **xung đột phím chưa chốt**: code gán `E` và chuột phải cho Finisher (`PABasePlayerController.cpp:263-265`), trong khi `design/art/art-bible.md:100` ghi phím kết liễu là `[F]`, nên đổi tương tác sang `[E]` theo `merchant-economy.md:180` / `interaction-patterns.md:100` sẽ đụng trực tiếp phím Finisher. Ngoài ra, **bán kính tương tác cũng lệch giữa tài liệu**: `interaction-patterns.md:102` ghi `250 cm`, còn `merchant-economy.md:179`, `DECISIONS.md:217` và code (`PABasePlayerController.cpp:228`) dùng `300 cm`.
  7. **Không neo Safe Zone 16:9 cho Ultrawide**: Gắn trực tiếp vào `UCanvasPanel` toàn màn hình (`PAGameplayHUDWidget.cpp:83-179`) ↔ `combat-hud.md:115-116`.
  8. **Thiếu tùy chọn Accessibility (Toggle FCT, HUD Opacity 50–100%, Toggle Camera Shake)**: Không có thuộc tính hay hàm cấu hình nào (`PAGameplayHUDWidget.h`) ↔ `combat-hud.md:156-159`.
  9. **Không chuyển Input Mode / không chặn combat input khi mở Shop/Forge**: `OpenShop`/`OpenForge` chỉ bật `ESlateVisibility::Visible` (`PAGameplayHUDWidget.cpp:270-294`, `PABasePlayerController.cpp:540-575`) — bấm chuột trái, Space, E, WASD vẫn tiếp tục điều khiển/chém trong khi cửa sổ mở ↔ `interaction-patterns.md:23,42,129-135` yêu cầu `UCommonActivatableWidget` capture input và back-stack `Escape`/`B`.
  10. **Không dùng CommonUI**: Kế thừa `UUserWidget` (`PAGameplayHUDWidget.h:44`) ↔ `combat-hud.md:7,34,73`.
  11. **Chuỗi prompt ghi `"Rèn / Sửa Đồ (Lò Rèn)"` trong khi ForgeWidget không có chức năng Sửa Đồ**: `PABasePlayerController.cpp:238` ↔ `PABlacksmithForgeWidget.cpp:177-191`.
- **Mức độ**: **Lệch nặng**.

---

### 2.4 HUD Vitals (Máu / Thể lực / Mana)

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PAPlayerVitalsWidget.h:33`: `class PROJECTASCENDANT_API UPAPlayerVitalsWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PAPlayerVitalsWidget.cpp:1-167`.
  - `Source/ProjectAscendant/Public/UI/PAPlayerVitalsTypes.h:17,30,70` (`EPAStaminaBarState`, `FPAVitalsConfig`, `FPAVitalsModel`).
- **Cách dựng**: **UMG C++ headless thuần logic (data model + GAS delegate bridge)**. KHÔNG override `RebuildWidget()`, KHÔNG tạo bất kỳ `UProgressBar`/`UTextBlock`/`UImage` nào trong `WidgetTree`, KHÔNG có Blueprint `WBP_PlayerVitals` trong `Content/`. Chỉ phát 7 `BlueprintAssignable` delegates (`PAPlayerVitalsWidget.h:111-130`) nhưng **không có bất kỳ listener nào lắng nghe**.
- **Ai tạo & thêm vào viewport**:
  - Được `UPAGameplayHUDWidget::EnsureChildWidgetsCreated()` tạo và gắn vào `RootCanvas` tại `(24, 24)` (`PAGameplayHUDWidget.cpp:92-107`).
  - Liên kết GAS bởi `UPAGameplayHUDWidget::InitializeHUD()` gọi `VitalsWidget->BindToAttributeSet(AttributeSet, ASC)` (`PAGameplayHUDWidget.cpp:189-198`), lắng nghe 6 attribute (`Health`, `MaxHealth`, `Stamina`, `MaxStamina`, `Mana`, `MaxMana`) và tag `State.Exhausted` (`PAPlayerVitalsWidget.cpp:43-67`).
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art**: **Không có** (widget trống hoàn toàn).
  - **Màu hard-code**: Không có trong code (chỉ có mô tả màu trong comment/DisplayName: `Cyan-Green`, `Golden Flash`, `Grayed Lock` tại `PAPlayerVitalsTypes.h:12-21`).
  - **Font & cỡ chữ**: Không có.
  - **Chuỗi hiển thị**: Không có (chỉ có `UMETA(DisplayName)` tiếng Anh trong enum `EPAStaminaBarState` ở `PAPlayerVitalsTypes.h:19-21`).
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.PlayerVitals` (`Source/ProjectAscendant/Private/UI/PAPlayerVitalsTests.cpp:19-22`): kiểm tra thuần `FPAVitalsModel` (AC-1 phần trăm, AC-2 ghost bar 0.40s & interp 3.5, AC-3 Golden Flash 0.20s +15 Stamina & Exhausted, AC-4 Low Health <20% & BPM 60→100). KHÔNG test widget visual hay binding GAS thật.
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn tầng hiển thị (0 visual)**: Không có `WBP_PlayerVitals`, không thanh máu đỏ thẫm viền bạc, không thanh ghost bar đỏ sẫm, không thanh stamina ngọc bích, không icon khóa đỏ nhấp nháy khi Exhausted, không thanh mana lam ngọc (`PAPlayerVitalsWidget.cpp:1-167`) ↔ `combat-hud.md:46-53`.
  2. **Thiếu kích thước & vị trí chuẩn**: Không áp kích thước `400×160px`, bị đặt ở góc trên trái thay vì dưới trái (`PAGameplayHUDWidget.cpp:102`) ↔ `combat-hud.md:46-47`.
  3. **Hàm `TriggerPerfectDodge()` là code chết chưa nối với GAS/Dash và tự cộng Stamina tạm trên model hiển thị**: `FPAVitalsModel::TriggerPerfectDodge()` tự cộng `CurrentStamina + 15.0f` trong struct hiển thị UI (`PAPlayerVitalsTypes.h:192-201`) — hàm này chỉ là model hiển thị, không ghi vào GAS attribute và hiện **không có lời gọi nào trong runtime** (`PAGameplayAbility_Dash.cpp:1-472` không gọi `VitalsWidget->TriggerPerfectDodge()`). Khi nối thật với combat, Stamina cần đọc từ GAS attribute đồng bộ phía server (`DECISIONS.md:181`), còn hiệu ứng Golden Flash đi theo sự kiện Perfect Dodge (`combat-hud.md:51,86`).
  4. **Không lắng nghe `OnHealthChanged` để unbind trong `NativeDestruct()`**: `BindToAttributeSet` đăng ký 6 delegate + 1 tag event lên `InASC` (`PAPlayerVitalsWidget.cpp:43-67`), nhưng `UPAPlayerVitalsWidget` không override `NativeDestruct()` để gỡ binding và cũng không gỡ binding cũ nếu `InitializeHUD()` bị gọi nhiều lần (như khi `OnPossess` + `AcknowledgePossession` + `ConfirmSelectionAndEnterWorld` đều gọi `SetupGameplayHUD()`!).
  5. **Không hiển thị / không bind thanh Posture của người chơi**: `FPAVitalsModel` chỉ có Health, Stamina, Mana (`PAPlayerVitalsTypes.h:74-96`) trong khi `UAscendantAttributeSet` có `Posture`/`MaxPosture` (`AscendantAttributeSet.h:153-160`) ↔ `combat-hud.md:85`, `interaction-patterns.md:87-95`.
  6. **Không có Action Deck 4 ô, 3 Passive Gem dưới thanh HP, Class Resource indicator**: `PAPlayerVitalsWidget.h` không chứa ↔ `combat-hud.md:54`, `foundational-classes.md:396-403`.
  7. **Vignette Low-HP & Exhaustion chỉ là cờ boolean, không có shader/texture/SFX**: `bLowHealthVignetteActive`, `CurrentHeartbeatBPM`, `bExhaustionVignetteActive` (`PAPlayerVitalsTypes.h:107-115`) không nối tới PostProcess, `T_Vignette_Blood`, `SFX_LowHealth_Heartbeat`, `SFX_Exhaustion_Gasp` ↔ `combat-hud.md:64-66,146-150`.
  8. **Không kế thừa `UCommonUserWidget`**: `PAPlayerVitalsWidget.h:33` kế thừa `UUserWidget` ↔ `interaction-patterns.md:21,37`.
  9. **Xung đột nội bộ giữa các tài liệu về màu thanh HUD (Stamina, Mana, Ghost Bar, Posture)**: `combat-hud.md:49` chỉ ghi `Cyan-Green` (không có mã hex), còn `#1ED5C6` nằm ở `art-bible.md:83,93`; `art-bible.md:93`, `combat-hud.md:43,48-53` và `interaction-patterns.md:91-92` mâu thuẫn trên cả Stamina, Mana, Ghost Bar lẫn Posture (Z1 đã liệt kê mâu thuẫn này ở `origin/design/z1-ux-frontend-hud:design/ux/hud.md:215` Q1 — xem bảng tổng hợp *"Tài liệu nói khác nhau — cần chủ dự án chọn"* cuối mục 2.6).
- **Mức độ**: **Thiếu hẳn** *(tầng hiển thị)* / **Lệch nặng** *(tổng thể)*.

---

### 2.5 HUD Boss

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PABossHealthWidget.h:24`: `class PROJECTASCENDANT_API UPABossHealthWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PABossHealthWidget.cpp:1-216`.
  - `Source/ProjectAscendant/Public/UI/PABossHUDTypes.h:17,31,53,81` (`EPABossPostureState`, `FPABossPartStatus`, `FPABossHUDConfig`, `FPABossHUDModel`).
  - Nơi gọi hiển thị: `Source/ProjectAscendant/Private/Character/PAStoneGolemBoss.cpp:528-567`.
- **Cách dựng**: **UMG C++ headless thuần logic (data model + GAS delegate bridge)**. KHÔNG override `RebuildWidget()`, KHÔNG có `WidgetTree`, KHÔNG có `WBP_BossHealthBar` hay `WBP_ExecutionReticle` trong `Content/`. Phát 4 dynamic delegates (`OnBossStaggerStarted`, `OnBossStaggerEnded`, `OnBossPartBroken`, `OnBossPhaseChanged`, `PABossHealthWidget.h:132-142`) nhưng không có listener nào.
- **Ai tạo & thêm vào viewport**:
  - `UPAGameplayHUDWidget::EnsureChildWidgetsCreated()` tạo và gắn vào `RootCanvas` ở đỉnh giữa `(0.5, 0.0)`, offset `(0, 32)`, trạng thái ban đầu `Collapsed` (`PAGameplayHUDWidget.cpp:109-126`).
  - `APAStoneGolemBoss::SetTargetActor()` gọi `NewPC->GetGameplayHUDWidget()->ShowBossHUD(this, TEXT("Ancient Stone Golem"), 10, BossParts)` (`PAStoneGolemBoss.cpp:559-563`) và gọi `HideBossHUD()` khi đổi mục tiêu / leash / chết (`:544,578,637`).
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art**: **Không có** (vẽ rỗng hoàn toàn).
  - **Màu hard-code**: Không có trong code.
  - **Font & cỡ chữ**: Không có.
  - **Chuỗi hiển thị**: Tên boss truyền từ `PAStoneGolemBoss.cpp:562` là `"Ancient Stone Golem"` (hard-code tiếng Anh, không qua localization), level `10`, 4 `PartId`: `"Core"`, `"Horn"`, `"Arm_Left"`, `"Arm_Right"` (`PAStoneGolemBoss.cpp:561`).
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.BossHUD` (`Source/ProjectAscendant/Private/UI/PABossHUDTests.cpp:19-22`): kiểm tra thuần `FPABossHUDModel` (AC-1 vạch pha 75%/25%, AC-2 Posture nhấp nháy 4.0 Hz trong 3.0s, AC-3 BreakPart, AC-4 Execution Reticle visibility).
  - `ProjectAscendant.UI.GameplayHUD` (`PAGameplayHUDTests.cpp:68-89`): kiểm tra `ShowBossHUD`/`HideBossHUD` trên `UPAGameplayHUDWidget`.
  - `ProjectAscendant.Character.StoneGolemEncounter` (`PAStoneGolemEncounterTests.cpp:27-30`): test encounter logic (không test HUD rendering).
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn tầng hiển thị (0 visual)**: Không có `WBP_BossHealthBar` kích thước `900×45px`, không font La Mã cổ điển, không huy hiệu phân vùng, không vạch khấc 75%/25%, không thanh Posture vàng kim nổ sáng nhấp nháy đỏ 4.0 Hz, không icon bộ phận + gạch chéo đỏ, không `WBP_ExecutionReticle` (`T_Reticle_Execution`) ↔ `combat-hud.md:39-44,57,147`.
  2. **Lỗi kiến trúc Replication nghiêm trọng — KHÔNG hoạt động trên Dedicated Server**: `APAStoneGolemBoss::UpdateBossAI()` chỉ chạy khi `HasAuthority()` (`PAStoneGolemBoss.cpp:183-185`) và gọi thẳng `NewPC->GetGameplayHUDWidget()->ShowBossHUD(...)` (`:559-563`). Trên Dedicated Server, `ActiveGameplayHUDWidget` là `nullptr` vì chỉ tạo trên `IsLocalController()` (`PABasePlayerController.cpp:144`). Kết quả: remote client **không bao giờ nhận lệnh hiện/ẩn Boss HUD** ↔ `DECISIONS.md:181-186`.
  3. **Hơn nữa, chỉ hiện HUD cho 1 người chơi duy nhất (Top Threat)**: `SetTargetActor()` ẩn Boss HUD của người chơi cũ khi Boss đổi aggro (`PAStoneGolemBoss.cpp:536-548`) → trong Co-op/Raid, chỉ người giữ aggro mới thấy thanh máu Boss!
  4. **Chiếu `Socket_Execution` bằng `USkeletalMeshComponent` sai công nghệ**: `PABossHealthWidget.cpp:49-55` tìm `USkeletalMeshComponent` để lấy `Socket_Execution`, trong khi dự án là 2.5D HD-2D dùng Paper2D/PaperZD và Spine 4.3 (`DECISIONS.md:166`, `PAStoneGolemBoss.cpp:20-25,86-143`).
  5. **Danh sách bộ phận Boss không khớp GDD / DECISIONS**: `PAStoneGolemBoss.cpp:561` truyền `{"Core", "Horn", "Arm_Left", "Arm_Right"}` ↔ `combat-hud.md:44` chỉ nhắc Sừng và Đuôi, còn `design/gdd/stagger-system.md:59-62` (`Boss.Part.Horn`, `Boss.Part.Tail`, `Boss.Part.Armor`, `Boss.Part.Wings`), `blacksmithing-system.md:77` và `DECISIONS.md:223` chốt 4 bộ phận Boss là **Sừng (Horn), Vảy Đuôi (Tail), Giáp Ngực (Armor), Cánh (Wings)**. Ngoài ra, không có chỗ nào gọi `HandlePartBroken()` khi đánh gãy bộ phận. *(Lưu ý: theo `DECISIONS.md:262`, mọi thay đổi chạm tới danh sách bộ phận boss đã chốt ở §13 bắt buộc phải dừng và hỏi chủ dự án.)*
  6. **Thiếu hiệu ứng Dissolve & biểu ngữ chiến thắng khi Boss chết**: `PAStoneGolemBoss::HandleOutOfHealth()` gọi ngay `SetTargetActor(nullptr)` → `HideBossHUD()` (`PAStoneGolemBoss.cpp:637`) ↔ `combat-hud.md:117-118` yêu cầu Dissolve thành vệt sáng vàng và biểu ngữ *"THỦ LĨNH ĐÃ BỊ TIÊU DIỆT"*.
  7. **Không hiển thị icon Khiên Vỡ & không hỗ trợ Flash Suppression cho mù màu / nhạy cảm ánh sáng**: `art-bible.md:100` yêu cầu icon *Chiếc Khiên Vỡ* + gợi ý phím vàng; `accessibility-requirements.md:65` yêu cầu tùy chọn tắt chớp 4.0 Hz.
  8. **Không lắng nghe tag `State.Staggered` từ Boss ASC**: Chỉ tự bật `HandlePostureBroken()` khi `GetPosturePercent() >= 1.0f` ở `PABossHealthWidget.cpp:177` (lệ thuộc timing replicate số `Posture` thay vì tag).
  9. **Không kế thừa `UCommonUserWidget`**: `PABossHealthWidget.h:24` kế thừa `UUserWidget` ↔ `interaction-patterns.md:37`.
- *(Ghi chú xác minh thời lượng Stagger)*: Mã nguồn nhất quán dùng **3.0s** cho cửa sổ Stagger (`PAPostureSyncComponent.h:45` `kStaggerDuration = 3.0f`, `PAStaggerTypes.h:36`, `PABossHUDTypes.h:67`) và `FinisherDuration = 1.5f` (`PAGameplayAbility_Finisher.h:91`). Nhãn `"5.0s"` chỉ xuất hiện trong checklist chơi thử (`production/PLAYTEST_CHECKLIST.md:99`, `production/PROGRESS.md:687`); `combat-hud.md:43,88,167` cũng ghi 3.0s, nên không có mâu thuẫn Stagger 3.0s vs 5.0s giữa HUD và gameplay. Lưu ý `DECISIONS.md:196,210`: giá trị dash/combo/finisher trong code chưa coi là chốt cho tới khi chủ dự án chơi thử (chờ duyệt cảm giác chơi).
- **Mức độ**: **Thiếu hẳn** *(tầng hiển thị)* / **Lệch nặng** *(tổng thể)*.

---

### 2.6 Chữ Sát Thương Nổi (Floating Combat Text)

- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PAFloatingCombatTextComponent.h:27`: `class PROJECTASCENDANT_API UPAFloatingCombatTextComponent : public UActorComponent`.
  - `Source/ProjectAscendant/Private/UI/PAFloatingCombatTextComponent.cpp:1-50`.
  - `Source/ProjectAscendant/Public/UI/PACombatTextTypes.h:18,32,84,155` (`EPACombatTextType`, `FPACombatTextConfig`, `FPACombatTextInstance`, `FPACombatTextPool`).
- **Cách dựng**: **Headless `UActorComponent` chứa Object Pool thuần dữ liệu** (`MaxPoolSize = 50`, đạn đạo `V0.z = 180`, `g = -300`, golden-angle radial scatter `±25`, lifetime `0.60s` / `0.50s` cho `PERFECT!`, scale `1.0` / `1.5` / `0.85` / `1.2`). **KHÔNG có UMG Canvas renderer, KHÔNG có Slate widget, KHÔNG có `AHUD::DrawText` đọc `GetPool()` hoặc lắng nghe `OnCombatTextSpawned`.**
- **Ai tạo & gắn vào đâu**:
  - `APABasePlayerController::APABasePlayerController()` tạo subobject `FloatingCombatTextComponent` (`PABasePlayerController.cpp:46`).
  - `UPAGameplayHUDWidget::SpawnCombatText()` & `SpawnPerfectDodgeCallout()` chuyển tiếp lời gọi vào component này (`PAGameplayHUDWidget.cpp:223-243`), nhưng **trong toàn bộ combat (`PAGameplayAbility_MeleeAttack.cpp`, `PAGameplayAbility_Dash.cpp`, `PABaseCharacter.cpp`, `PAStoneGolemBoss.cpp`) chưa có lời gọi nào tới `SpawnCombatText` hay `SpawnPerfectDodgeCallout`**!
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**:
  - **Art / Màu / Font**: **Không có** — `FPACombatTextInstance` thậm chí không có trường màu sắc hay font (`PACombatTextTypes.h:84-131`), chỉ lưu `Type`, `Scale`, `Opacity`, `Text`, `WorldPosition`.
  - **Chuỗi hiển thị**: Số nguyên làm tròn `FString::Printf(TEXT("%d"), ...)` (`PACombatTextTypes.h:203`) và chuỗi cứng `"PERFECT!"` (`:197`).
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.FloatingCombatText` (`Source/ProjectAscendant/Private/UI/PAFloatingCombatTextTests.cpp:19-22`): kiểm tra thuần `FPACombatTextPool` (AC-1 scale 1.0/1.5/0.85/1.2, AC-2 đạn đạo & radial scatter, AC-3 `"PERFECT!"` 0.50s, AC-4 pool cap 50 & recycle, opacity fade).
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn lớp render ra màn hình**: Không có UMG/Slate widget chiếu `WorldPosition` sang 2D và vẽ chữ ↔ `combat-hud.md:58-62`, `interaction-patterns.md:39,106-117`.
  2. **Chưa được nối từ Combat/GAS/Dash**: Không có Client RPC hoặc GameplayCue nào bắn `SpawnCombatText` / `SpawnPerfectDodgeCallout` khi gây sát thương hay Perfect Dodge (`PAGameplayAbility_MeleeAttack.cpp:397-430`, `PAGameplayAbility_Dash.cpp`, `PABaseCharacter.cpp:481-489`).
  3. **Thiếu định nghĩa màu sắc & hiệu ứng thị giác theo loại (và các tài liệu thiết kế chưa thống nhất)**: Code không có trường màu/hiệu ứng nào (`PACombatTextTypes.h:84-131`). Đồng thời 3 tài liệu `combat-hud.md:59-62`, `interaction-patterns.md:110-114` và `art-bible.md:94` quy định khác nhau về màu/tỉ lệ chữ (đòn thường trắng/`#FFFFFF` vs `#E8ECEB`; crit vàng cam `1.5×` + Bounce vs `#FFD700` `130%`; posture vàng kim bay vào thanh Posture vs `#C0D0E0`; màu nguyên tố Fire/Dark/Frost & Healing chỉ có ở `interaction-patterns.md:112-113`) — xem bảng bên dưới.
  4. **Quỹ đạo Posture Damage giống hệt Normal Damage**: Code dùng chung đạn đạo parabol lên-xuống cho `PostureDamage` (`PACombatTextTypes.h:227-230,278-280`) ↔ `combat-hud.md:61` yêu cầu số Posture *"bay thẳng vào thanh Posture của mục tiêu"*.
  5. **Đơn vị `RadialOffsetRange = 25.0f` bị dùng làm vận tốc cm/s thay vì offset pixel**: `PACombatTextTypes.h:54,224-229` gán `OffsetX, OffsetY` vào `InitialVelocity` (cm/s) trong khi comment và `combat-hud.md:112` ghi `±25px`.
  6. **Chưa có tùy chọn Bật/Tắt FCT**: Không có cờ/setting `bEnableCombatText` ↔ `combat-hud.md:157`.
  7. **Pool size lệch giữa 2 tài liệu**: Code dùng `MaxPoolSize = 50` (`PACombatTextTypes.h:74`) ↔ `interaction-patterns.md:117` ghi `64` (còn lifetime `0.60s` khớp `combat-hud.md:105` nhưng khác `0.8s` của `interaction-patterns.md:116`).
  8. **Chưa có cỡ chữ tối thiểu 26px & viền tương phản**: `accessibility-requirements.md:51`.
- **Mức độ**: **Thiếu hẳn** *(renderer & combat wiring)*.

#### Tài liệu nói khác nhau — cần chủ dự án chọn (Màu thanh HUD & FCT)

> **Ghi chú**: Z1 đã liệt kê phần mâu thuẫn màu thanh HUD này tại `origin/design/z1-ux-frontend-hud:design/ux/hud.md:215` (Q1). Cần chủ dự án chọn một bảng màu thống nhất trước khi dựng visual HUD/FCT (và tuân thủ luật cách ly đỏ PK `#9E1A1A` tại `DECISIONS.md:329`, `itemization.md:595`).

| Thành phần HUD / FCT | `design/gdd/combat-hud.md` | `design/art/art-bible.md` | `design/ux/interaction-patterns.md` |
| :--- | :--- | :--- | :--- |
| **Thanh Máu (HP người chơi)** | Đỏ thẫm viền kim loại bạc (`:48`, không mã hex) | `#9E1A1A` dùng cho kẻ thù/Boss/PK (`:81,91`; bị cách ly khỏi HP người chơi theo `itemization.md:595`, `DECISIONS.md:329`) | Crimson Red `#C42021` (`:92`) |
| **Ghost Bar (bóng mờ HP)** | Đỏ sẫm (`:48`, không mã hex) | *(Không quy định)* | Cam nhạt / Amber (`:91`, không mã hex) |
| **Thanh Thể Lực (Stamina)** | Ngọc bích `Cyan-Green` (`:49`, không mã hex) | Spectral Cyan `#1ED5C6` (`:83,93`) | Amber `#D49B2A` (`:92`) |
| **Thanh Năng Lượng (Mana)** | Lam ngọc `Deep Blue` (`:53`, không mã hex) | Spectral Cyan `#1ED5C6` (`:83,93`, dùng chung với Stamina) | Cobalt Blue `#205FC4` (`:92`) |
| **Thanh Thế Đứng (Posture Boss)** | Vàng kim (`Gold`, `:43`, không mã hex) | Amber `#E6A122` (`:92`) | Stone Silver `#B0B4BC` (`:92`) |
| **FCT — Đòn thường** | Trắng viền đen (`:59`, không mã hex) | Sacred Bone White `#E8ECEB` (`:94`) | Pure White `#FFFFFF` (`:110`) |
| **FCT — Bạo kích (Crit)** | Vàng cam rực lửa, `1.5×` + Bounce (`:60`) | *(Không quy định riêng)* | Bright Gold / Amber `#FFD700`, `130%` scale (`:111`) |
| **FCT — Sát thương Posture** | Vàng kim nhỏ hơn, bay vào thanh Posture (`:61`) | *(Không quy định riêng)* | Light Slate `#C0D0E0`, quỹ đạo parabol chung (`:114,116`) |
| **FCT — Nguyên tố & Hồi máu** | *(Không quy định)* | *(Không quy định riêng cho FCT)* | Fire `#FF5500`, Dark `#8A2BE2`, Frost `#00FFFF`, Healing `#2ECC71` (`:112-113`) |

---

### 2.7 Menu Lò Rèn, Cửa Hàng / Smuggler & Luồng `UPAServiceRequestComponent`

#### A. Luồng mở menu & định tuyến `UPAServiceRequestComponent`
- **File chính**:
  - `Source/ProjectAscendant/Public/Network/PAServiceRequestComponent.h:47` (`class PROJECTASCENDANT_API UPAServiceRequestComponent : public UActorComponent`, `SetIsReplicatedByDefault(true)` tại `PAServiceRequestComponent.cpp:16`).
  - `Source/ProjectAscendant/Private/Network/PAServiceRequestComponent.cpp:1-355`.
  - Gắn vào `APABasePlayerController` (`PABasePlayerController.cpp:45`).
- **Luồng mở menu hiện tại (`APABasePlayerController`)**:
  1. Mỗi frame trong `PlayerTick()`, nếu chưa mở cửa sổ, quét `FindBestInteractableActor(300.0f)` (`PABasePlayerController.cpp:228,589-626`) tìm Actor gần nhất có `UPAMerchantComponent` hoặc `UPABlacksmithComponent` và hiện `PromptTextBlock` (`:231-245`).
  2. Người chơi bấm phím **`F`** (`SetupInputComponent()`, `PABasePlayerController.cpp:268`) → `HandleInteract()` (`:506-578`):
     - Kiểm tra `State.InCombat` và `Merchant->ValidateInteraction(...)` / `Forge->ValidateInteraction(...)` (bán kính `300 cm`, `:534-576`).
     - Gọi `ActiveGameplayHUDWidget->OpenShop(Merchant, Inv, Wallet, PlayerKarma, ServiceRequestComponent)` (`:544-550`) hoặc `ActiveGameplayHUDWidget->OpenForge(Forge, Inv, Wallet, ServiceRequestComponent)` (`:568-573`).
  3. Trong `PlayerTick()`, nếu cửa sổ đang mở và khoảng cách `> 500.0f` cm hoặc `IsActorInCombat()` (`:214-223`), hoặc người chơi bấm **`Escape`** (`:271`) / bấm lại **`F`** (`:513-517`) → `HandleCloseInteractiveWindows()`.
  4. Khi giao dịch, widget gửi `Server_Request*` trên `UPAServiceRequestComponent` (kèm `RequestId = AllocateRequestId()`, chỉ 1 request in-flight mỗi lần) → server gọi `ServerHandle*` trên NPC component (kiểm tra authority, quyền sở hữu Inventory/Wallet, khoảng cách ≤300cm, `!State.InCombat`) → phản hồi `Client_ConfirmMerchantRequest` / `Client_ConfirmForgeRequest` → widget mới cập nhật model và bắn `OnTransactionCompleted` / `OnTransactionRejected` (`PAMerchantShopWidget.cpp:83-117,226-290`, `PABlacksmithForgeWidget.cpp:85-99,184-189`, `PAServiceRequestComponent.cpp:71-355`).

#### B. Cửa Hàng / Thương Nhân (`UPAMerchantShopWidget`)
- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PAMerchantShopWidget.h:32`: `class PROJECTASCENDANT_API UPAMerchantShopWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PAMerchantShopWidget.cpp:1-290`.
  - `Source/ProjectAscendant/Public/UI/PAShopForgeUITypes.h:18,31,148` (`EPAShopTab`, `FPAShopItemEntry`, `FPAShopUIModel`).
- **Cách dựng**: **UMG C++ headless data-model + RPC bridge**. KHÔNG `RebuildWidget()`, KHÔNG `WidgetTree`, KHÔNG có `WBP_*`.
- **Ai tạo & thêm vào viewport**: `UPAGameplayHUDWidget::EnsureChildWidgetsCreated()` tạo và gắn vào `RootCanvas` ở giữa `(0.5, 0.5)`, `Collapsed` (`PAGameplayHUDWidget.cpp:128-144`); hiển thị khi `OpenShop()` (`:257-275`).
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**: **Không có visual, không có màu, không có font, không có chuỗi hiển thị UI** (chỉ có `UMETA(DisplayName)` tiếng Anh `"Buy"`, `"Sell"`, `"Buyback"` tại `PAShopForgeUITypes.h:20-22` và `DisplayName` lấy từ `UItemStaticDataAsset::ItemName` tại `PAMerchantShopWidget.cpp:159`).
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.ShopForgeUI` (`Source/ProjectAscendant/Private/UI/PAShopForgeUITests.cpp:19-22`) — kiểm tra thuần `FPAShopUIModel` (Buy/Sell/Buyback, Karma surcharge +20%, Gold & SkillShards affordability, Buyback FIFO cap 10).
  - `ProjectAscendant.Network.ServiceRouting.PlayerControllerOwnsRouter` (`Source/ProjectAscendant/Private/Network/PAServiceRoutingTests.cpp:128-131`).
  - `ProjectAscendant.Network.ServiceRouting.ShopWidgetWaitsForConfirmation` (`PAServiceRoutingTests.cpp:148-151`).
  - `ProjectAscendant.Network.ServiceRouting.ShopBuybackWithoutUidRejectedLocally` (`PAServiceRoutingTests.cpp:314-317`).
  - `ProjectAscendant.UI.GameplayHUD` (`PAGameplayHUDTests.cpp:91-117,161-199`).
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn tầng hiển thị (0 visual)**: Không có giao diện 2 cột (Catalog NPC trái | Ba lô 6 cột phải), không tab, không header tên NPC/Tier/đếm ngược restock `"Hàng mới trong: MM:SS"`, không footer Vàng/Tàn Trang/ô trống, không tooltip so sánh, không toast lỗi 3s, không ô `"Hết hàng"` xám ↔ `merchant-economy.md:132,337-340,353-369`.
  2. **`InitializeShop()` KHÔNG nạp `Model.InventoryItems` từ `PlayerInv`**: `PAMerchantShopWidget.cpp:123-178` chỉ duyệt `MerchantComp->GetCatalog()` mà không hề đọc các ô đồ trong `PlayerInv` → tab Bán luôn trống ở runtime! (Test chỉ chạy được nhờ `friend struct FPAMerchantShopWidgetTestAccess` tự bơm dữ liệu giả, `PAMerchantShopWidget.h:134-135`.)
  3. **Thiếu hàm `ExecuteSellAllJunk()` ở widget**: `UPAServiceRequestComponent` đã có `Server_RequestMerchantSellAllJunk` (`PAServiceRequestComponent.h:83`) nhưng `UPAMerchantShopWidget` không có nút/hàm gọi ↔ `merchant-economy.md:353-369`, `inventory-system.md:103,262`.
  4. **Thiếu 2 tab GDD**: `EPAShopTab` chỉ có `Buy`, `Sell`, `Buyback` (`PAShopForgeUITypes.h:18-23`) ↔ `merchant-economy.md:355` có thêm `[Sửa chữa]` và `[Chuộc tội]` (Karma Bailout cho Tier 3).
  5. **Mua lại (Buyback) chỉ mua phần tử cuối (LIFO), không chọn được dòng**: `ExecuteBuyback()` luôn lấy `LastIndex = Model.BuybackItems.Num() - 1` (`PAMerchantShopWidget.cpp:269-270`) thay vì dòng người chơi chọn ↔ `merchant-economy.md:141-144`.
  6. **Lỗi `ItemData = nullptr` & Catalog không đồng bộ ở `APAWanderingSmuggler`**: `InitializeFixedCatalog()` (`PAWanderingSmuggler.cpp:118-126`) và `EnsureDefaultRotatingPool()` (`:146-153`) luôn để `ItemData = nullptr`, nên **tên hàng Smuggler rỗng ngay cả trên server/standalone**, không chỉ ở client từ xa. Đồng thời, `APAWanderingSmuggler::BeginPlay()` chỉ nạp catalog khi `HasAuthority()` (`PAWanderingSmuggler.cpp:32-38`) và `UPAMerchantComponent::Catalog` không `Replicated` (`PAMerchantComponent.h:149`), khiến client kết nối Dedicated Server thấy danh sách rỗng hoàn toàn.
  7. **`Karma` không replicate và không áp dụng phụ phí/từ chối đúng bậc Tier**: `PABaseCharacter::Karma` không `Replicated` (`PABaseCharacter.h:235-240`); `InitializeShop()` áp phụ phí `+20%` cho mọi `PlayerKarma < -50` bất kể Merchant là Tier 1 (phải từ chối với câu thoại Liên Minh), Tier 2 (+20%), hay Tier 3 (không phụ phí) (`PAMerchantShopWidget.cpp:169-170`) ↔ `merchant-economy.md:91,244-264,288`.
  8. **Phụ phí Karma tính sai khi món hàng mua bằng `SkillShards`**: `FPAShopUIModel::ApplyKarmaSurcharge` áp `+20%` lên `PriceGold` của mọi mục kể cả mục `CurrencyType == SkillShards` (`PAShopForgeUITypes.h:234-244`), còn `ExecuteBuyback()` chỉ kiểm tra `Model.PlayerGold` (`PAMerchantShopWidget.cpp:279`).
  9. **Thiếu thông tin độ hiếm, tồn kho tối đa, cố định vs xoay vòng, và đồng hồ Restock trong `FPAShopItemEntry`/`FPAShopUIModel`**: `PAShopForgeUITypes.h:31-67` không có `Rarity`, `bIsRotating`, `NextRestockSeconds`, `FreeInventorySlots`, `MerchantTier` ↔ `merchant-economy.md:356-369`.
  10. **Comment mã nguồn của Smuggler còn nhắc Lửa Trại (lệch N4)**: `PAWanderingSmuggler.h:21-22` ghi *"xuất hiện tại các Lửa Trại hoang dã (Ashen Wilderness)"* ↔ `DECISIONS.md:299,303` bỏ hẳn Lửa Trại, Smuggler xuất hiện ngẫu nhiên ở bất kỳ đâu.
  11. **Xung đột phím tương tác `[E]`/`[F]` và lệch bán kính tương tác**: Code gán phím `[F]` cho tương tác (`PABasePlayerController.cpp:268`) còn phím `[E]` và chuột phải cho Finisher (`:263-265`), trong khi `design/art/art-bible.md:100` ghi phím kết liễu là `[F]` — vì vậy chuyển tương tác sang `[E]` theo `merchant-economy.md:180` và `interaction-patterns.md:100` sẽ đụng phím Finisher. Ngoài ra, `interaction-patterns.md:102` ghi bán kính `250 cm`, khác với `300 cm` ở `merchant-economy.md:179`, `DECISIONS.md:217` và code (`PABasePlayerController.cpp:228`).
  12. **Không kế thừa `UCommonActivatableWidget` & không khóa input game**: `PAMerchantShopWidget.h:32` kế thừa `UUserWidget`.
- **Mức độ**: **Thiếu hẳn** *(tầng hiển thị)* / **Lệch nặng** *(logic thiếu nhiều tính năng)*.

#### C. Menu Lò Rèn (`UPABlacksmithForgeWidget`)
- **File / Asset & Lớp cha**:
  - `Source/ProjectAscendant/Public/UI/PABlacksmithForgeWidget.h:31`: `class PROJECTASCENDANT_API UPABlacksmithForgeWidget : public UUserWidget`.
  - `Source/ProjectAscendant/Private/UI/PABlacksmithForgeWidget.cpp:1-204`.
  - `Source/ProjectAscendant/Public/UI/PAShopForgeUITypes.h:75,111,273` (`FPAForgeSlotEntry`, `FPAStatDeltaPreview`, `FPAForgeUIModel`).
  - Actor lò rèn: `Source/ProjectAscendant/Public/Crafting/PABlacksmithForge.h:24` (`ForgeDisplayName = TEXT("Tier 1 Outpost Forge")` tại `:43`), `Private/Crafting/PABlacksmithForge.cpp:1-28`.
- **Cách dựng**: **UMG C++ headless data-model + Hold-to-Craft 0.80s + RPC bridge**. KHÔNG `RebuildWidget()`, KHÔNG `WidgetTree`, KHÔNG có `WBP_*`.
- **Ai tạo & thêm vào viewport**: `UPAGameplayHUDWidget::EnsureChildWidgetsCreated()` tạo và gắn vào `RootCanvas` ở giữa `(0.5, 0.5)`, `Collapsed` (`PAGameplayHUDWidget.cpp:146-162`); hiển thị khi `OpenForge()` (`:277-295`).
- **Art, Màu Hard-code, Font & Chuỗi hiển thị**: **Không có visual, không có màu, không có font**; chuỗi duy nhất trong model là `FPAStatDeltaPreview::GetPreviewText()` định dạng `"%s: %d -> %d (%s%d)"` (`PAShopForgeUITypes.h:130`, chưa bao giờ được `PABlacksmithForgeWidget` điền) và `APABlacksmithForge::ForgeDisplayName = TEXT("Tier 1 Outpost Forge")` (`PABlacksmithForge.h:43`).
- **Test tự động liên quan**:
  - `ProjectAscendant.UI.ShopForgeUI` (`PAShopForgeUITests.cpp:200-350`): kiểm tra thuần `FPAForgeUIModel` (material sufficiency, stat delta preview, ward toggle, 0.8s hold-to-craft, proximity 300/500cm & combat auto-close).
  - `ProjectAscendant.Network.ServiceRouting.ForgeWidgetWaitsForConfirmation` (`PAServiceRoutingTests.cpp:238-241`).
  - `ProjectAscendant.UI.GameplayHUD` (`PAGameplayHUDTests.cpp:91-117,146-160`).
- **Chỗ LỆCH so với tài liệu**:
  1. **Thiếu hẳn tầng hiển thị (0 visual)**: Không có giao diện Đe Rèn (trái 5+ tab, giữa ô trang bị trung tâm + vệ tinh nguyên liệu xanh/đỏ + ô Đá Bảo Hộ + tỷ lệ `%` cỡ lớn + bảng so sánh chỉ số + nút `"Tiến Hành Tôi Luyện"` giữ 0.8s, phải lưới hành trang) ↔ `blacksmithing-system.md:366-380`.
  2. **Chỉ nối DUY NHẤT 1/12 RPC lò rèn**: `PABlacksmithForgeWidget.cpp:188` chỉ gọi `Server_RequestForgeEnhance`. Toàn bộ 11 nghiệp vụ còn lại đã có trên `UPAServiceRequestComponent` (`Repair`, `Salvage`, `UnlockSocket`, `SocketGem`, `UnsocketGem`, `ForgeBossSoul`, `ForgeBossSoulWithFourParts`, `ExpandBackpack`, `RepairByUID`, `ReforgeAffixByUID`, `AddSocketByUID` tại `PAServiceRequestComponent.h:94-139`) **chưa hề được expose trên widget** ↔ `blacksmithing-system.md:367-372`, `itemization.md:367`.
  3. **Hard-code chi phí cường hóa & để rỗng nguyên liệu/stat preview**: `SetTargetEquipmentSlot()` viết cứng `Model.GoldCost = 100;` và `Model.MaterialSlots.Reset();` (không gọi `FPABlacksmithFormulas::GetEnhancementCost`, không đếm `iron_ore` trong túi đồ, không tính `StatPreviews`, không tính `%` tỷ lệ thành công theo cấp `+N`) (`PABlacksmithForgeWidget.cpp:154-160`) ↔ `blacksmithing-system.md:375-378`.
  4. **Thiếu thông tin Bậc Lò Rèn (Tier 1/2/3), tỷ lệ thành công `%`, độ hiếm, cấp `+N`, độ bền, số lỗ ngọc và Tàn Trang trong `FPAForgeUIModel`**: `PAShopForgeUITypes.h:273-342` không có các trường này ↔ `blacksmithing-system.md:40-44,367-378`.
  5. **Không có modal xác nhận phân rã 2 lớp (giữ 1.5s) cho đồ Legendary / `≥ +4`**: Không tồn tại ↔ `blacksmithing-system.md:292-295`.
  6. **Không có thông báo từ chối Tier 1 & kiểm tra giới hạn Tier trước khi giữ nút**: Không hiển thị câu *"Ngọn lửa tiền trạm quá yếu..."* (`blacksmithing-system.md:270-272`).
  7. **Không có màn Chế Tác Thần Binh Boss Soul (4 bộ phận riêng biệt + 5.000 Gold + đầu ra theo Class)**: Thiếu hẳn ở UI dù backend Y5 đã có `Server_RequestForgeBossSoulWithFourParts` (`PAServiceRequestComponent.h:115-125`) ↔ `DECISIONS.md:223`, `blacksmithing-system.md:75-82`.
  8. **Không có màn Mở Rộng Túi Đồ (30→40→50→60) và trạng thái khóa `"Đã đạt sức chứa tối đa (60/60 Ô)"`**: Thiếu hẳn ↔ `blacksmithing-system.md:288-290,371`.
  9. **Không đồng bộ `Model.bIsOpen` khi `UPAGameplayHUDWidget::OpenForge()` gọi**: `OpenForge()` chỉ gọi `InitializeForge()` và `SetVisibility(Visible)`, không gọi `Model.Open()`, nên `UpdateProximityState()` kiểm tra `if (bIsOpen)` sẽ không kích hoạt `OnForgeAutoClose` (`PAGameplayHUDWidget.cpp:290-294`, `PAShopForgeUITypes.h:454`). *(Hiện auto-close đang chạy bên `PABasePlayerController::PlayerTick()` tại `:205-223`.)*
  10. **Comment bậc lò rèn trong `PABlacksmithTypes.h:15` lệch N4**: Ghi *"Tier 2 (Wilderness Forge): Rừng sâu hoang dã"* ↔ `DECISIONS.md:298` chốt **Lò rèn Tier 2 đặt trong thành Torchward (Safe Zone)**, chỉ Tier 3 ngoài hoang dã Forbidden Sanctum.
  11. **`BindSavedItemInventory` cho 3 RPC `*ByUID` (Repair/Reforge/AddSocket) chưa nối**: `PAServiceRequestComponent.h:67-68` ghi rõ chưa có production code nào sở hữu `TArray<FPASavedItemInstance>` và gọi `BindSavedItemInventory`.
  12. **Tên hiển thị Lò Rèn hard-code tiếng Anh**: `ForgeDisplayName = TEXT("Tier 1 Outpost Forge")` (`PABlacksmithForge.h:43`, không qua `FText`/localization).
  13. **Không kế thừa `UCommonActivatableWidget` & không khóa input game**: `PABlacksmithForgeWidget.h:31` kế thừa `UUserWidget`.
- **Mức độ**: **Thiếu hẳn** *(tầng hiển thị)* / **Lệch nặng** *(logic thiếu 11/12 nghiệp vụ)*.

---

### 2.8 CommonUI & Cấu Hình Dự Án (`ProjectAscendant.uproject`, `Build.cs`, `Config/*.ini`)

- **Plugin & Module**:
  - `ProjectAscendant.uproject:52-53`: `"Name": "CommonUI", "Enabled": true` (đã bật từ Z2 PR #33, `production/PROGRESS.md:563`).
  - `Source/ProjectAscendant/ProjectAscendant.Build.cs:25-26,32-35`: Public linked `"UMG"`, `"CommonUI"`; Private linked `"Slate"`, `"SlateCore"`.
- **Kiểm tra `Config/*.ini`** (đã đọc 5 file cấu hình hiện có trong `Config/`):
  - `Config/DefaultEngine.ini` (68 dòng):
    - `GlobalDefaultGameMode=/Script/ProjectAscendant.PAGameModeBase` (`:8`)
    - `EditorStartupMap` / `GameDefaultMap` / `ServerDefaultMap` đều là `/Game/Maps/L_VerdantFrontier_Outpost.L_VerdantFrontier_Outpost` (`:9-11`) — **chưa dùng `LoginMap`**.
    - Iris Replication bật (`:20-25`), `TranslucentSortPolicy=SortAlongAxis` (`:61-62`).
    - **KHÔNG TÌM THẤY** (đã đọc toàn bộ 68 dòng `Config/DefaultEngine.ini`): `CommonUI`, `CommonUISettings`, `GameViewportClientClassName` (`/Script/CommonUI.CommonGameViewportClient`), `UserInterfaceSettings`, `ApplicationScale`, `UIScaleRule`, `DPICurve`, `UIScaleCurve`, `DefaultHUD`, `Font`.
  - `Config/DefaultGame.ini` (8 dòng): chỉ có `ProjectName=Mortal Ascension`, `ProjectDisplayedTitle=NSLOCTEXT("Game", "GameTitle", "Mortal Ascension")` (`:2-3`) và `GameplayCueNotifyPaths=/Game` (`:8`). **KHÔNG TÌM THẤY** cấu hình CommonUI/DPI/Font.
  - `Config/DefaultInput.ini` (91 dòng): `DefaultPlayerInputClass=/Script/EnhancedInput.EnhancedPlayerInput` (`:86`), `DefaultInputComponentClass=/Script/EnhancedInput.EnhancedInputComponent` (`:87`), `DefaultViewportMouseCaptureMode=NoCapture` (`:81`), `DefaultViewportMouseLockMode=LockOnCapture` (`:82`), `DefaultTouchInterface=/Engine/MobileResources/HUD/DefaultVirtualJoysticks.DefaultVirtualJoysticks` (`:88`, mặc định engine, `bAlwaysShowTouchInterface=False` ở `:74`). **KHÔNG TÌM THẤY** CommonUI input data hay UI action mapping.
  - `Config/DefaultGameplayTags.ini` (34 dòng): chỉ có tag `Class.Line.*`, `State.*`, `Zone.*`, `Cooldown.Dash`, `Ability.Block.Dash` (không có tag UI/Input).
  - `Config/DefaultEditorPerProjectUserSettings.ini` (4 dòng): chỉ cấu hình PIE (`PlayNumberOfClients=2`, `PlayNetMode=PIE_Client` tại `:2-4`), **KHÔNG có** cấu hình CommonUI/UI.
  - Các file `Config/DefaultEditor.ini`, `Config/DefaultScalability.ini`, `Config/DefaultGameUserSettings.ini`, `Config/DefaultDeviceProfiles.ini`: **không tồn tại** trong `Config/`.
- **Kiểm tra lớp cha của toàn bộ 7 Widget UI trong `Source/ProjectAscendant/Public/UI/`**:
  1. `PALoginWidget.h:31`: `UPALoginWidget : public UUserWidget`
  2. `PACharacterSelectWidget.h:22`: `UPACharacterSelectWidget : public UUserWidget`
  3. `PAGameplayHUDWidget.h:44`: `UPAGameplayHUDWidget : public UUserWidget`
  4. `PAPlayerVitalsWidget.h:33`: `UPAPlayerVitalsWidget : public UUserWidget`
  5. `PABossHealthWidget.h:24`: `UPABossHealthWidget : public UUserWidget`
  6. `PAMerchantShopWidget.h:32`: `UPAMerchantShopWidget : public UUserWidget`
  7. `PABlacksmithForgeWidget.h:31`: `UPABlacksmithForgeWidget : public UUserWidget`
  - **Kết quả**: **0/7** widget kế thừa `UCommonActivatableWidget` hay `UCommonUserWidget`; **0** `UCommonButtonBase`, **0** `UCommonActivatableWidgetContainer`, **0** `UCommonUIInputData` / `CommonUIActionRouter`.
- **Chỗ LỆCH**: Trái trực tiếp với `design/ux/interaction-patterns.md:18-24`, `design/gdd/combat-hud.md:7,34,114`, `design/gdd/authentication-account-system.md:6` và mục tiêu Z2 (`production/plans/playable-slice-and-approvals-2026-10-10.md:41` — bật CommonUI `TR-hud-001`).
- **Mức độ**: **Lệch nặng**.

---

### 2.9 Các UI Khác Trong `Source/`, `Plugins/` và Asset UI Trong `Content/`

- **Phạm vi kiểm tra không chạy shell**:
  - Do ràng buộc không chạy lệnh shell (không thể chạy `grep` toàn cục `UUserWidget|SCompoundWidget|SNew(|WBP_|UMG|AHUD|DrawText|Canvas` trên toàn `Source/` & `Plugins/`), báo cáo đối chiếu từ:
    1. Đọc trực tiếp toàn bộ 7 cặp file UI trong `Source/ProjectAscendant/{Public,Private}/UI/`, `PABasePlayerController.*`, `PAGameModeBase.*`, `PABaseCharacter.*`, `PAStoneGolemBoss.*`, `PAServiceRequestComponent.*`, `PAAccountSubsystem.*`.
    2. Bằng chứng rà soát độc lập của reviewer trong `production/PROGRESS.md:1266` (PR #73, ngày 2026-11-28): xác nhận rõ toàn bộ `Source/` chỉ có đúng **7 lớp `UUserWidget`**.
    3. `APAGameModeBase` (`Source/ProjectAscendant/Private/Game/PAGameModeBase.cpp:13-17`) chỉ gán `DefaultPawnClass` và `PlayerControllerClass`, **không gán `HUDClass` custom** nào kế thừa `AHUD`.
    4. Theo `git ls-files Content`: **không có `.uasset` UI, không có `WBP_*`, không có font asset** trong cả `Content/Art/` lẫn `Content/art/`.
    5. Thư mục `Plugins/`: **không tìm thấy bằng chứng UI custom** (không có công cụ liệt kê/grep shell để quét `Plugins/`; các plugin khai báo trong `ProjectAscendant.uproject:18-63` là plugin Engine và `PaperZD`, `SpinePlugin`).
- **Asset UI hiện có trong `Content/`**:
  - Chỉ có **5 file PNG** thuộc Pack 04 (`kenney-game-icons`, CC0 1.0 Universal, APPROVED) tại `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/` (nguồn gốc: `THIRD_PARTY_ASSETS.md:111-129`; thẩm định Art Gate: `production/qa/art-gate-report-batch-01.md:24,51-53`):
    1. `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_button_A.png` (15,943 B)
    2. `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_button_B.png` (15,907 B)
    3. `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_bars_horizontal.png` (15,220 B)
    4. `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_arrow_down.png` (15,328 B)
    5. `Content/Art/ThirdParty/CC0_Harvested/UI_Icons/kenney_audio_on.png` (15,628 B)
  - **Code có nạp chúng không?**: **KHÔNG.** Toàn bộ 7 widget UI, `PABasePlayerController` và `PAGameModeBase` đều không tham chiếu bất kỳ file nào trong `UI_Icons/` hay `CC0_Harvested/`. Hơn nữa, 5 PNG này chưa được import thành `.uasset`, và báo cáo `art-gate-report-batch-01.md:53` ghi chúng là **vector `100×100 px`**, lệch chuẩn pixel-art `32×32` / `Nearest` của `pixel-asset-specifications.md:94-95`.
  - **Asset khác ngoài `UI_Icons` liên quan UI**:
    - `Content/Art/ThirdParty/CC0_Harvested/{Weapons,Armor}/`: 18 icon DCSS `32×32` CC0 đã APPROVED (`THIRD_PARTY_ASSETS.md:35-66`, `art-gate-report-batch-01.md:39-49`), chưa nối vào UI.
    - `Art_Gallery/vanguard_design_sheet_16x16.png` (`PROGRESS.md:937`): icon 16×16 tham khảo minimap/HUD (nằm ở `Art_Gallery/`, chưa import vào `Content/`).
- **Di sản lạc hậu theo N4 / N5 trong code liên quan trực tiếp UI/dữ liệu hiển thị**:
  - `PAWanderingSmuggler.h:21-22`: comment vẫn ghi *"Lửa Trại hoang dã (Ashen Wilderness)"* (trái N4 `DECISIONS.md:299,303`).
  - `PAInventoryComponent.h:28,174,231-233`: vẫn giữ `OverflowStash` (*"Hòm Đệm Lửa Trại (20 ô)"*) đã bị bỏ theo N4 (`DECISIONS.md:302`, `inventory-system.md:5`).
  - `PABlacksmithTypes.h:15`: comment vẫn ghi *"Tier 2 (Wilderness Forge): Rừng sâu hoang dã"* thay vì trong thành Torchward (`DECISIONS.md:298`).
  - `PAPaperdollTypes.h:55`: `EPAMasterRig::Monk` vẫn có `UMETA(DisplayName = "Khí Công (Monk)")` — từ `"Khí Công"` bị cấm theo N3/N5 (`DECISIONS.md:276,335`, phải đổi thành `"Tín Đồ (Faith)"`).
  - `PAPaperdollTypes.h:140,143`: comment bảng màu độ hiếm dùng `#E8ECEB` / `#A855F7` (`itemization.md:605,608`) lệch với `inventory-system.md:36,39` (`#D1D5DB` / `#8B5CF6`, được chốt ở `DECISIONS.md:245`).

---

## 3. Lịch Sử Dựng UI Hiện Tại Trong `production/PROGRESS.md`

| Mục trong `PROGRESS.md` | PR / Commit merge | Nội dung UI/HUD được dựng hoặc sửa |
| :--- | :--- | :--- |
| §2.2 & §2.3 (`PROGRESS.md:147,164-176,234-237,291-304,335-345`) | **PR #2** (`493a442`) | Các model & test nền (`BossHUD`, `FloatingCombatText`, `PlayerVitals`, `ShopForgeUI`); chuẩn hóa công thức phụ phí số nguyên trong `PAShopForgeUITypes.h`; import `.uasset` spritesheet Ranger/Arcanist & thêm `PACharacterSelectTests.cpp`. |
| §2.7 mục X11b (`PROGRESS.md:428`) | **PR #23** (`9705f81`) | Định tuyến Shop/Forge RPC qua `UPAServiceRequestComponent`; `UPAMerchantShopWidget` và `UPABlacksmithForgeWidget` chờ `Client_Confirm*` từ server; thêm `PAServiceRoutingTests.cpp`. |
| Mục 4 — **Bước Z2** (`PROGRESS.md:558-576`) | **PR #33** (`e4c8b942`) | Bật plugin `CommonUI` trong `.uproject` & `Build.cs`; băm mật khẩu SHA-1 + salt trong `UPAAccountSubsystem`; tạo `Scripts/build_frontend_maps.py` (`LoginMap`, `CharacterSelectMap`). **Không dựng `WBP_LoginScreen` hay chuyển widget sang CommonUI.** |
| Mục 5 — **Bước Z3** (`PROGRESS.md:579-614`) | **PR #36** | Tạo `UPAGameplayHUDWidget` (nhúng 4 sub-widget headless + `PromptTextBlock` vào `RootCanvas`), `APABlacksmithForge`, bind phím `F`/`Escape` và auto-close `>500cm`/`InCombat` trên `APABasePlayerController`, đặt Smuggler & Forge vào `L_VerdantFrontier_Outpost`, thêm `PAGameplayHUDTests.cpp`. |
| Mục 6 — **Bước Z3b** (`PROGRESS.md:617-660`) | **PR #37** | Nối `APAStoneGolemBoss` gọi `ShowBossHUD` / `HideBossHUD` trên controller của mục tiêu aggro. |
| Mục 7 — **Bước Z4** (`PROGRESS.md:664-691`) | **PR #38** (`e535ada`) | Sửa `UPACharacterSelectWidget::ConfirmSelectionAndEnterWorld()` gọi `SetupGameplayHUD()` và bỏ `OpenLevel` khi `NM_Client` hoặc đã ở map đích; thêm `PAPlayableSliceIntegrationTests.cpp` & `PLAYTEST_CHECKLIST.md`. |
| Mục 28 (`PROGRESS.md:1257-1270`) | **PR #73** (`68cf6106`) | Sửa lỗi biên dịch Windows/MSVC C4458 trong `PABlacksmithForgeWidget.cpp:144` (đổi biến local `Slot` → `Entry`); reviewer xác nhận có đúng 7 `UUserWidget` trong `Source/`. |

---

## 4. Những Gì GDD Yêu Cầu Nhưng Code Chưa Có

| # | Tính năng / Màn hình UI | Nguồn GDD / Quyết định | Trạng thái trong code hiện tại |
| :---: | :--- | :--- | :--- |
| 1 | **Màn hình Kho Đồ & Paperdoll (`[I]` / `[Tab]`)**: 2D Paperdoll 8 hướng + 6 (hoặc 9) ô trang bị + lưới 30→60 ô + 5 tab lọc + Auto-Sort `[R]`, Lock `[L]`, Junk `[J]` + Tooltip so sánh xanh/đỏ | `design/gdd/inventory-system.md:258-263`<br>`design/gdd/itemization.md:283-334` | **Chưa có widget nào** (chỉ có backend `UPAInventoryComponent` & `UPAPaperdollComponent`) |
| 2 | **Màn hình Grimoire / Thư Viện Kỹ Năng & Respec (`[K]`)**: giao diện sách da 2 trang, kéo-thả 4 Active (`Q/E/R/F`) + 3 Passive (`P1-P3`), nâng cấp Lv 1–5 (giảm 40% Foundational, hộp thoại sách trùng), respec ở bất kỳ đâu | `design/gdd/skill-progression-system.md:92-111,208-210,251-252`<br>`DECISIONS.md:195,301` | **Chưa có widget nào** |
| 3 | **Màn hình Đổi Class & Thăng Chức (Citadel-only)**: đổi Foundational / hoán đổi Chính↔Phụ (Quy tắc A1), xem cây 16 class & dùng Quyển Trục Thăng Chức | `design/gdd/foundational-classes.md:57,163-164,445-448`<br>`DECISIONS.md:58,301` | **Chưa có widget nào** (`UPAClassProgressionComponent` mới ở tầng logic) |
| 4 | **Khay Kỹ Năng 4 Ô (Action Deck `Q/E/R/F`) + 3 Passive Gem + Khay Tiêu Hao 4 Ô (Quickbar `1-4`)**: kim quét hồi chiêu `MIC_CooldownSweep`, overlay thiếu Mana/Stamina, viền sáng Lv 5 | `design/gdd/combat-hud.md:54`<br>`design/ux/interaction-patterns.md:76-85`<br>`design/gdd/foundational-classes.md:401-403`<br>`design/gdd/inventory-system.md:95-98` | **Chưa có widget nào** |
| 5 | **Cụm Tài Nguyên Riêng Theo Class trên HUD**: thanh phụ Block + lóe vàng Parry 0.15s (Vanguard), icon Giày Cánh xanh (Ranger), 3 cầu ma thuật trên thanh Mana (Arcanist), Vòng Hoa Sen đếm 20s ICD (Acolyte) | `design/gdd/foundational-classes.md:396-400` | **Chưa có** |
| 6 | **Tâm Ngắm Tử Huyệt (`WBP_ExecutionReticle`)**: chiếu 3D→2D vòng tròn đỏ xoay quanh ngực Boss + icon phím đổi theo KBM/Gamepad | `design/gdd/combat-hud.md:57,78,147`<br>`design/art/art-bible.md:100` | Chỉ có 2 trường `bExecutionReticleVisible`/`ReticleScreenPosition` trong `FPABossHUDModel`, **chưa có visual widget** |
| 7 | **Hiệu ứng Viền Màn Hình (Post-Process Vignette)**: viền máu đỏ thẫm đập 60–100 BPM khi HP `<20%` (`T_Vignette_Blood`, `SFX_LowHealth_Heartbeat`) và khử bão hòa 50% khi `State.Exhausted` (`SFX_Exhaustion_Gasp`) | `design/gdd/combat-hud.md:64-66,146-150` | Chỉ có cờ boolean trong `FPAVitalsModel`, **chưa có post-process/overlay/SFX** |
| 8 | **Menu Cài Đặt & Trợ Năng (Settings / Accessibility) & Hệ thống Back-Stack (`[ESC]`/`[B]`)**: tắt/bật FCT, tắt/bật rung màn hình (0–100%), HUD Opacity 50–100%, UI Scale 80–150%, Flash Suppression (tắt chớp 4 Hz), chế độ mù màu Protanopia/Deuteranopia/Tritanopia, 6 thanh âm lượng, Phụ đề (32/42px), đổi phím KBM/Gamepad, đóng modal theo stack | `design/gdd/combat-hud.md:156-159`<br>`design/accessibility-requirements.md:30,48-100,116`<br>`design/ux/interaction-patterns.md:24,134-135` | **Chưa có màn hình nào** (hiện `Escape` chỉ đóng Shop/Forge) |
| 9 | **Chọn Giới Tính Nam / Nữ & Class Acolyte + Preview 2D + Radar 5 Trục**: tại màn Chọn Nhân Vật | `DECISIONS.md:325` (N5)<br>`design/gdd/foundational-classes.md:405-410` | **Chưa có** |
| 10 | **Biểu ngữ / Thông báo ngữ cảnh & Hệ thống hàng đợi**: `"THỦ LĨNH ĐÃ BỊ TIÊU DIỆT"` + Dissolve thanh máu Boss, `"Kỹ Năng Mới Đã Mở Khóa"`, gãy bộ phận, viền vàng Safe Zone Tòa Thành, hộp thoại NPC & xác nhận phá hủy (`Modal Dialog`) | `design/gdd/combat-hud.md:117-118`<br>`design/gdd/skill-progression-system.md:244`<br>`design/ux/interaction-patterns.md:40-42`<br>`design/gdd/merchant-economy.md:288` | **Chưa có** |
| 11 | **Biểu tượng Trạng Thái Buff/Debuff (`Status Effect Icon`) & Đầu Lâu Trắng cho PK Wanted**: icon hiệu ứng kèm radial timer + biểu tượng đầu lâu trắng cạnh thanh máu PK | `design/ux/interaction-patterns.md:40`<br>`design/art/art-bible.md:101` | **Chưa có** |
| 12 | **Gợi ý Tương Tác 2.5D World-Space & Biểu Tượng Trên Đầu NPC**: Billboard 2.5D tự sắp xếp chiều sâu + túi tiền vàng (T1), túi tiền `?` (T2), đầu lâu vàng (T3) | `design/ux/interaction-patterns.md:38,97-104`<br>`design/gdd/merchant-economy.md:334-336` | **Chưa có** (hiện chỉ là 1 `UTextBlock` screen-space ở đáy màn hình) |
| 13 | **Tooltip Chi Tiết & So Sánh Trang Bị + Mã Hóa Kép Mù Màu**: 2 panel cạnh nhau, số La Mã `[I]`–`[V]`, hình học `● ◆ ▲ ⬟ ★`, iLvl, Affixes, Sockets, độ bền | `design/ux/interaction-patterns.md:43,119-127`<br>`design/gdd/itemization.md:649-666` | **Chưa có** |
| 14 | **Toàn bộ 11 nghiệp vụ Lò Rèn & 2 tab Shop còn thiếu**: Sửa đồ, Phân rã (kèm modal 2 lớp giữ 1.5s), Đục lỗ/Khảm/Tháo ngọc, Rèn Boss Soul 4 bộ phận + 5.000 Gold, Mở rộng túi 30→60, Tẩy Affix; Bán tất cả rác, Sửa đồ tại Shop, Chuộc tội Karma Bailout (T3), thanh đếm ngược Restock | `design/gdd/blacksmithing-system.md:270-296,366-380`<br>`design/gdd/merchant-economy.md:353-369`<br>`design/gdd/itemization.md:367` | **Chưa có ở tầng UI** |
| 15 | **Icon Loot 2D trên Minimap (`> 25m` LOD) & Combat Visual Audio Ring**: định vị đồ rơi xa và hướng đòn Boss cho người khiếm thính | `design/gdd/itemization.md:644`<br>`design/accessibility-requirements.md:86-87` | **Chưa có** (chưa có Minimap UI) |

### 4.1 Câu Hỏi Mở (Chưa Có Nguồn GDD)

- **Menu Tạm Dừng (Pause Menu)**: Hiện **chưa có nguồn GDD** — `production/plans/playable-slice-and-approvals-2026-10-10.md:40` nêu rõ *"Menu tạm dừng chưa có nguồn GDD → ghi thành câu hỏi mở"*, và `origin/design/z1-ux-frontend-hud:design/ux/hud.md:222` (Q8) cũng đã loại khỏi Z1. Tài liệu hiện có chỉ mới nhắc tạm dừng trong Safe Zone khi chơi một mình (`design/accessibility-requirements.md:123`) và cơ chế Back-Stack `[ESC]`/`[B]` để đóng modal (`design/ux/interaction-patterns.md:24,134-135`). Cần chủ dự án/GDD quyết định phạm vi Menu Tạm Dừng trước khi thiết kế.

---

## 5. Ràng Buộc Kỹ Thuật Cho Việc Làm Lại UI

### 5.1 Phiên bản Engine & Biên dịch đa nền tảng
- **Engine**: Dự án ghim `EngineAssociation: "5.8"` (`ProjectAscendant.uproject:3`), tài liệu tham chiếu ghi **Unreal Engine 5.8.2** (`docs/engine-reference/unreal/VERSION.md:5,16`), thực tế máy Windows gần nhất build trên **UE 5.8.4 + MSVC 14.44** (`production/PROGRESS.md:1260,1415`), còn nhiều tài liệu UX/GDD cũ vẫn ghi `UE 5.7` (`interaction-patterns.md:7`, `art-bible.md:5`). Mọi API CommonUI/UMG/Slate cần kiểm chứng trên UE 5.8.
- **Cảnh báo biên dịch MSVC `/we4458`**: Trên Windows, UBT coi lỗi shadow biến thành viên là lỗi cứng (như sự cố `Slot` che `UWidget::Slot` ở `PABlacksmithForgeWidget.cpp:144`, PR #73 — `PROGRESS.md:1260`). Khi viết lớp con `UUserWidget`/`UCommonActivatableWidget`, tránh đặt biến local tên `Slot`, `Visibility`, `Padding`, v.v.

### 5.2 Quy chuẩn Pixel Art & Import Texture UI
Theo `design/art/pixel-asset-specifications.md:28,34-39,92-99`, `design/art/art-bible.md:70,114,120-136` và `DECISIONS.md:245,273,311,329`:
- **Thẩm quyền**: `pixel-art-asset-standard.md` áp dụng cho môi trường; **`art-bible.md` vẫn là chuẩn cho nhân vật, icon và UI** (`DECISIONS.md:311`).
- **Thông số pixel đã có trong chuẩn hiện hành**:
  - `Filter = Nearest` (`TF_Nearest`), **không mipmap** (`pixel-asset-specifications.md:37`, `art-bible.md` §8; trong UE tương ứng `MipGenSettings = TMGS_NO_MIPMAPS` — tên enum do bản kiểm kê thêm, tài liệu chỉ ghi "Nearest, không mipmap").
  - PPU `1.0`; atlas tối đa `2048×2048` (`pixel-asset-specifications.md:28,36`, `DECISIONS.md:273`).
- **Gợi ý mượn từ pipeline môi trường, chưa phải chuẩn UI** *(trích từ `pixel-asset-specifications.md:50-54` §0.1 "Tile & prop môi trường", không phải yêu cầu bắt buộc cho texture UI)*:
  - Tắt Virtual Texture Streaming (nếu bật, UE sẽ tự đổi mipmap về `Simple Average`), `LODGroup = Pixels2D`, `Compression = UserInterface2D (RGBA)`, alpha nhị phân (`0` hoặc `255`), không để sót màu key `#FF00FF`, và tránh kết thúc tên file bằng `_1001`..`_1999` (tránh importer gộp nhầm UDIM).
- **Kích thước & ngân sách màu icon UI**:
  - Native `32×32 px` (vũ khí/giáp/thuốc/quặng: `16–24` màu) hoặc `40×40 px` (đại kiếm/trượng lớn); icon `16×16 px` tối đa `16` màu.
  - Xuất sang UI bằng **Nearest Neighbor 8× → `256×256 px`** hoặc **2× → `64×64 px`** cho ô kho đồ.
- **Bảng màu độ hiếm & Luật Cách Ly Đỏ PK (BẮT BUỘC)**:
  - Khung độ hiếm trang bị `2px` đã được chốt theo bảng màu `inventory-system.md:36-40` (`DECISIONS.md:245`): Common `#D1D5DB`, Uncommon `#10B981`, Rare `#3B82F6`, Epic `#8B5CF6`, Legendary `#F59E0B` *(`itemization.md:605,608` hiện vẫn ghi `#E8ECEB` / `#A855F7` và cần đồng bộ theo `inventory-system.md` §1)*.
  - Thang Sách Kỹ Năng / Quyển Trục tách biệt 4 bậc: `Normal`, `Rare`, `Epic`, `Mythic` (`DECISIONS.md:88-93`).
  - **🛑 Cách ly màu Đỏ PK `#9E1A1A`** (`itemization.md:595`, `DECISIONS.md:329`): chỉ dành độc quyền cho sát khí PK Wanted, thanh máu quái/Boss và decal cảnh báo Boss. **TUYỆT ĐỐI KHÔNG dùng `#9E1A1A` (hay `#EF4444` cho item)** cho độ hiếm vật phẩm, thanh máu người chơi, icon bình máu, nút thông thường hay trang phục nhân vật.

### 5.3 Độ Phân Giải, DPI Scale & Safe Zone
- **Thực trạng**: `Config/DefaultEngine.ini` hiện **KHÔNG có** mục `[/Script/Engine.UserInterfaceSettings]` (`ApplicationScale`, `UIScaleRule`, `UIScaleCurve`/`DPICurve`) — dự án đang dùng đường cong DPI mặc định của Engine.
- **Nhu cầu thực tế**:
  - Script chơi thử (`run_game.sh`, `PROGRESS.md:670-671`) chạy ở **1280×720**, **1920×1080**, và chế độ 2 client song song **960×540** — với khung cứng `960×640` hiện tại của `UPACharacterSelectWidget` (`PACharacterSelectWidget.cpp:205-206`), cửa sổ `960×540` bị cắt mất đáy và mất nút vào game!
  - Các yêu cầu hiện có trong tài liệu: hỗ trợ **UI Scale 80–150%** (`design/accessibility-requirements.md:116`; mục `:30` chỉ ghi `"up to 150%"`), cỡ chữ tối thiểu **24px** (menu) / **22px** (HUD) / **26px** (FCT) / **32px** (phụ đề) ở 1080p (`accessibility-requirements.md:48-51`), và bọc HUD trong **Safe Zone 16:9** cho màn hình 21:9 / 32:9 (`combat-hud.md:115-116`). *(Đề xuất — chờ chủ dự án / ADR: bổ sung `UIScaleCurve` chuẩn 1080p vào `Config/DefaultEngine.ini`.)*

### 5.4 Kiến Trúc CommonUI & Input Routing
- **Thực trạng**: `Config/DefaultEngine.ini` chưa khai báo `CommonGameViewportClient` hay `CommonUISettings`; `0/7` widget dùng CommonUI. Đồng thời, `APABasePlayerController` hiện đọc thẳng `IsInputKeyDown(W/A/S/D)` trong `PlayerTick()` (`PABasePlayerController.cpp:171-175`) và bind raw keys (`LMB`, `RMB`, `SpaceBar`, `E`, `F`, `Escape`, `:255-272`), nên mở cửa sổ Shop/Forge hiện không chặn phím chiến đấu.
- **Đề xuất — chờ chủ dự án / ADR** *(để CommonUI vận hành đầy đủ KBM ↔ Gamepad hot-swap trong 1 frame, Focus memory, Back-stack `Esc`/`B` trên UE 5.8)*:
  1. Bổ sung vào `Config/DefaultEngine.ini`: `[/Script/Engine.Engine] GameViewportClientClassName=/Script/CommonUI.CommonGameViewportClient` và cấu hình `[/Script/CommonUI.CommonUISettings]` (tạo `UCommonUIInputData` + `CommonInputBaseControllerData` cho KBM/Xbox/PS).
  2. Chuyển màn hình/modal (`Login`, `CharacterSelect`, `Shop`, `Forge`, `Inventory`, `Grimoire`, `Settings`) sang kế thừa **`UCommonActivatableWidget`** đặt trong các stack `UCommonActivatableWidgetStack` *(ví dụ tách tầng HUD / Menu / Modal — tên layer chỉ là ví dụ, chưa có trong tài liệu dự án)*; các widget chỉ đọc (`PlayerVitals`, `BossHealthBar`) kế thừa **`UCommonUserWidget`**; nút/ô đồ kế thừa **`UCommonButtonBase`** (`interaction-patterns.md:20-24`).
  3. Refactor raw polling / raw key bind ở `APABasePlayerController` sang cơ chế input routing tương thích CommonUI `GetDesiredInputConfig()` (`ECommonInputMode::Menu` vs `Game`), tránh xuyên phím chém/lướt ra thế giới khi mở modal.

### 5.5 Replication — HUD Đọc Dữ Liệu Từ Đâu & Lỗ Hổng Cần Xem Xét
- **Nguồn dữ liệu chuẩn (100% Server-Authoritative, Iris Replication — `DECISIONS.md:181-185`)**:
  - **Vitals người chơi**: `UAscendantAttributeSet` (`Health`, `MaxHealth`, `Mana`, `MaxMana`, `Stamina`, `MaxStamina`, `Posture`, `MaxPosture` dùng `GAMEPLAYATTRIBUTE_REPNOTIFY`, `AscendantAttributeSet.h:103-160`) + `UAbilitySystemComponent` chế độ **`Mixed`** (`PABaseCharacter.cpp:84`) — UI bind delegate `GetGameplayAttributeValueChangeDelegate` & `RegisterGameplayTagEvent` (cần unbind trong `NativeDestruct()` và chống double-bind).
  - **Boss HP & Posture**: `UAscendantAttributeSet` của Boss + ASC chế độ **`Minimal`** (`PAStoneGolemBoss.cpp:37`) — client nhận Attributes, GameplayTags và GameplayCues (không nhận GE spec).
  - **Túi đồ & Ví tiền**: `UPAInventoryComponent` (`FPAInventoryItemList` FastArray, `CurrentMaxSlots`, `OnInventorySlotUpdated`, `PAInventoryComponent.h:202-229`) và `UPACurrencyComponent` (`FPACurrencyList` FastArray, `OnCurrencyBalanceChanged`, `PACurrencyComponent.h:94-103`).
  - **Giao dịch Shop / Forge**: `UPAServiceRequestComponent` (replicated trên `APABasePlayerController`, `Server_Request*` → `Client_Confirm*`, `PAServiceRequestComponent.h:76-158`).
  - **Tiến trình Dual-Class**: `UPAClassProgressionComponent` (`PrimaryClassTag`, `SecondaryClassTag` replicated — `PROGRESS.md:962-964`).
- **6 Lỗ hổng Replication hiện có trong code** *(các hướng khắc phục kèm theo là **Đề xuất — chờ chủ dự án / ADR**)*:
  1. **Boss HUD không hiện trên Dedicated Server**: `APAStoneGolemBoss::SetTargetActor()` gọi `ShowBossHUD()` phía Server (`PAStoneGolemBoss.cpp:183-185,559-563`) nơi không có HUD — *(Đề xuất — chờ chủ dự án / ADR: chuyển sang Client RPC hoặc cơ chế Proximity/Encounter Replication trên client, và hiển thị cho mọi người chơi tham chiến thay vì chỉ top threat)*.
  2. **Karma & Outlaw không replicate**: `APABaseCharacter::Karma` & `bIsOutlaw` (`PABaseCharacter.h:235-240`, `PABaseCharacter.cpp:343-350`) thiếu `Replicated` → HUD Outlaw / phụ phí Shop không đọc được Karma thật phía client — *(Đề xuất — chờ chủ dự án / ADR: bật replication cho hai trường này)*.
  3. **Catalog Thương nhân không replicate & `ItemData = nullptr`**: `APAWanderingSmuggler::InitializeFixedCatalog()` / `EnsureDefaultRotatingPool()` luôn để `ItemData = nullptr` (`PAWanderingSmuggler.cpp:118-126,146-153`, khiến tên hàng rỗng ngay cả trên server/standalone); đồng thời `UPAMerchantComponent::Catalog` (`PAMerchantComponent.h:149`) không replicate và `BeginPlay()` chỉ chạy trên Server (`PAWanderingSmuggler.cpp:32-38`) — *(Đề xuất — chờ chủ dự án / ADR: gắn DataAsset thật + replicate Catalog/RestockTimer hoặc đồng bộ danh mục 2 phía kèm replicate tồn kho/rotating indices)*.
  4. **Floating Combat Text chưa có cầu nối Server → Client**: Sát thương chạy hoàn toàn trên Server (`PAGameplayAbility_MeleeAttack.cpp:302-430`) — *(Đề xuất — chờ chủ dự án / ADR: bổ sung Client RPC hoặc GameplayCue gửi sự kiện damage/crit/posture/Perfect Dodge về `APABasePlayerController`)*.
  5. **Execution Reticle không tương thích Paper2D/Spine**: `PABossHealthWidget.cpp:49-55` dò `USkeletalMeshComponent::Socket_Execution` — *(Đề xuất — chờ chủ dự án / ADR: chiếu từ socket Paper2D/Spine hoặc offset chuẩn trên Boss Actor)*.
  6. **Saved-Item Inventory cho 3 RPC `*ByUID` chưa gắn**: `UPAServiceRequestComponent::BindSavedItemInventory()` chưa có caller production (`PAServiceRequestComponent.h:67-68`) — *(Đề xuất — chờ chủ dự án / ADR: xác định chủ sở hữu `TArray<FPASavedItemInstance>` và gọi `BindSavedItemInventory` khi hoàn thiện hệ thống item instance)*.

---

## 6. Nhánh Đang Mở Và Đề Xuất UI Cũ

### 6.1 Nhánh local `fix/forge-widget-slot-shadow`
- **Sự thật git**: Nhánh local có 2 commit: `da293b96` (đổi tên biến local `Slot` trong `PABlacksmithForgeWidget` vì lỗi C4458 MSVC) và `e890fe25` (ghi `PROGRESS.md` mục 28).
- **Đối chiếu `production/PROGRESS.md` mục 28 (`:1257-1270`)**: Xác nhận PR #73 đã được squash-merge vào `main` ngày 2026-11-28 tại commit `68cf6106` (`68cf61060c3fe4b905e95fa6c3d686ca333f9b94`), Win64 build PASS 0 lỗi, 89/89 automation tests PASS.
- **Đối chiếu mã nguồn hiện tại**: Đọc trực tiếp `Source/ProjectAscendant/Private/UI/PABlacksmithForgeWidget.cpp:144` xác nhận biến cục bộ đã là `const FPAInventoryItemEntry* Entry = InventoryRef->GetItemAtSlot(SlotIndex);` (không còn shadowing `UWidget::Slot`). Như vậy nhánh local `fix/forge-widget-slot-shadow` **đã vào `main` hoàn chỉnh** và không chứa thay đổi UI nào chưa merge.

### 6.2 Nhánh chưa merge `origin/design/z1-ux-frontend-hud` (Đề xuất Z1)
- **Sự thật git**: Nhánh CHƯA merge, commit cuối ngày 2026-10-10 gồm 2 commit:
  - `6787fbd5`: *"Z1 UX specs for login, register, character select, HUD, shop, forge"*
  - `854509ae`: *"Z1 static HTML mockup for 6 screens (awaiting owner approval)"*
  - Gồm 7 file (+1.844 dòng): `origin/design/z1-ux-frontend-hud:design/ux/{login,register,character-select,hud,merchant-shop,blacksmith-forge}.md` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html`.
- **Kiểm tra trạng thái duyệt Z1 trong kế hoạch & `PROGRESS.md`**:
  - Kế hoạch `production/plans/playable-slice-and-approvals-2026-10-10.md:40-41,68,73` đặt điểm dừng bắt buộc: **🛑 Chủ dự án duyệt thẩm mỹ mockup Z1 trước khi làm Z2** (*"Khi mockup được duyệt: Z2 → Z3 → Z4 (🛑 chơi thử) → Z5"*).
  - Kiểm tra toàn bộ `production/PROGRESS.md` (từ §2.9 `:514` đến hết mục 40 `:1498`, gồm cả PR #88): **không thấy bằng chứng duyệt Z1** và cũng không có PR merge Z1 nào. Trên thực tế, các bước Z2 (PR #33), Z3 (PR #36), Z3b (PR #37), Z4 (PR #38) và Z5 (PR #39) đều đã triển khai và merge vượt qua trạm duyệt Z1 mà không dựng giao diện theo Z1.

#### Tóm tắt đề xuất Z1 cho từng màn & so sánh với code hiện tại

| Màn | Z1 đề xuất gì (trích từ nhánh `origin/design/z1-ux-frontend-hud`) | So với code hiện tại |
| :--- | :--- | :--- |
| **Login** | `origin/design/z1-ux-frontend-hud:design/ux/login.md:50-101`: `WBP_LoginScreen` (`UCommonActivatableWidget`), card 480px vát góc 45°, nền `#121316` viền `#E6A122`, khói + lửa tím `#6A1B9A`, ô Password có nút mắt, khối Dev Playtest `[Tester 1/2/3]` + tên tùy chọn + `Vào Game Ngay` ẩn ở Shipping, KBM + Gamepad + Bound Action Bar, body ≥24px. | Code là Slate `UUserWidget` khung 540px vuông, font 10–12pt, không nút mắt, không `[Tester 1/2/3]`, không ẩn Shipping, pre-fill sai tài khoản seed. |
| **Register** | `origin/design/z1-ux-frontend-hud:design/ux/register.md:44-108`: tab Register chung khung, kiểm tra live `✓/✕` ≥6 ký tự, nút mắt 2 ô mật khẩu, lỗi inline theo từng trường, liên kết "Đăng nhập bằng email này" khi trùng, đăng ký xong quay về tab Login và điền sẵn Email. | Code ghi nhầm nhãn "ít nhất 8 ký tự", không có live check `✓/✕`, không nút mắt, lỗi chỉ dồn vào 1 dòng status đáy, không điền sẵn Email khi quay lại tab Login. |
| **Character Select** | `origin/design/z1-ux-frontend-hud:design/ux/character-select.md:44-116`: Cột trái 40% hiện đủ cây 16 class (4 T1 chọn được + 12 T2–T4 có icon khóa & điều kiện mở), cột phải 60% hiện preview sprite 5 hướng, 4 thanh chỉ số + MoveSpeed, `KeyAbilities`, thanh action có Đăng xuất + "VÀO THẾ GIỚI", bảng thông số đủ 4 T1 (gồm Acolyte). | Code chỉ có 3 T1 (thiếu Acolyte, không có cây 16 class), không có preview sprite, không thanh chỉ số, không nút Đăng xuất, khung cứng 960×640, tên class tiếng Việt cũ. |
| **Combat HUD & Boss HUD** | `origin/design/z1-ux-frontend-hud:design/ux/hud.md:58-130,146-200`: Ngân sách hiển thị ≤8% khám phá / ≤15% đánh Boss, Safe Zone 16:9; Boss bar đỉnh giữa `900×45` có vạch 75%/25% + Posture + icon bộ phận; Player Vitals dưới trái `400×160` (thêm Posture người chơi); Action Deck 4 ô (`Q/E/R/F`) + Quickbar 4 ô (`1-4`) dưới phải; Execution Reticle; FCT; Vignette Low-HP/Exhausted; hàng đợi thông báo; Flash Suppression & HUD Opacity 50–100%. | Code chỉ có `UPAGameplayHUDWidget` với 1 `UTextBlock` `[F]` (chưa kiểm chứng runtime); `UPAPlayerVitalsWidget`, `UPABossHealthWidget` và `UPAFloatingCombatTextComponent` hoàn toàn không có visual; Vitals đặt nhầm góc trên trái; không có Action Deck, Quickbar, Reticle, Vignette, Accessibility. |
| **Merchant Shop** | `origin/design/z1-ux-frontend-hud:design/ux/merchant-shop.md:44-173`: Modal `UCommonActivatableWidget` 2 cột (Catalog cố định + xoay vòng kèm thanh Restock `MM:SS` \| Ba lô 6 cột có viền màu + hình học độ hiếm, khóa `🔒`, rác `R`, nút `"BÁN TẤT CẢ RÁC"`), 5 tab (gồm Sửa chữa & Chuộc tội T3), footer Vàng + Tàn Trang + ô trống, bảng thông báo lỗi cho toàn bộ `EPATransactionError`, khóa spinner chờ X11b. | Code là widget headless 0 visual; `InitializeShop()` không nạp `InventoryItems`; chỉ có 3 tab; không có `ExecuteSellAllJunk`; Buyback chỉ lấy LIFO không chọn được dòng; không có Restock/Tier/Rarity. |
| **Blacksmith Forge** | `origin/design/z1-ux-frontend-hud:design/ux/blacksmith-forge.md:44-167`: Modal `UCommonActivatableWidget` 3 cột (6 tab dịch vụ dọc có khóa theo Tier \| Đe rèn quỹ đạo: ô đồ giữa, vệ tinh nguyên liệu `✓/✕`, ô Ward khóa đến +7, `%` ≥48px, delta chỉ số, dòng hậu quả thất bại, nút giữ 0.8s \| Ba lô lọc bên phải); phân rã đồ quý giữ 1.5s; liệt kê đầy đủ khoảng trống C++. | Code là widget headless 0 visual; chỉ gọi 1/12 RPC (`Enhance`); hard-code `GoldCost = 100`; không điền `MaterialSlots` và `StatPreviews`; không có các tab Sửa/Phân rã/Khảm ngọc/Boss Soul/Mở rộng túi. |
| **Mockup HTML** | `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:1-631`: Trang xem trước tĩnh cho cả 6 màn, token màu `art-bible` + `interaction-patterns` + 5 độ hiếm `inventory-system §1` (kèm hình học), góc vát 45° (`--chamfer: 14px`), cặp font `Cormorant SC` + `Be Vietnam Pro`, 23 SVG icon. | Code chưa áp dụng bất kỳ token màu, font, hình học hay bố cục nào của mockup này. |

#### Phần nào của Z1 CÒN DÙNG ĐƯỢC vs ĐÃ LỖI THỜI

- **Phần CÒN DÙNG ĐƯỢC (nên tái sử dụng làm nền khi thiết kế lại)**:
  - Kiến trúc khung thị giác Dark Fantasy vát góc 45°, bộ nút Primary/Secondary/Destructive đúng `interaction-patterns.md:50-61` (`origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:21-25`).
  - Bảng màu 5 độ hiếm + hình học mã hóa kép cho người mù màu khớp Y6 (`inventory-system.md §1`: `#D1D5DB`, `#10B981`, `#3B82F6`, `#8B5CF6`, `#F59E0B`).
  - Bố cục thông tin (IA) của cả 6 màn, đặc biệt: ngân sách thị giác 8%/15% và Safe Zone 16:9 của HUD (`origin/design/z1-ux-frontend-hud:design/ux/hud.md:85,148`), bố cục 2 cột Shop kèm bảng ánh xạ lỗi `EPATransactionError` (`origin/design/z1-ux-frontend-hud:design/ux/merchant-shop.md:114-121`), bố cục 3 cột Forge với giữ 0.8s / phân rã 1.5s (`origin/design/z1-ux-frontend-hud:design/ux/blacksmith-forge.md:44-118`), và danh sách C++ gap chính xác ở từng file spec.
  - Chuẩn trợ năng (cỡ chữ, Flash Suppression, `tabular-nums`, KBM + Gamepad checklist, CommonUI `UCommonActivatableWidget`).
  - Thông số cửa sổ Stagger **3.0s** (`origin/design/z1-ux-frontend-hud:design/ux/hud.md:33,101,103,121,141,207`, `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:520`) khớp đúng code runtime (`PAPostureSyncComponent.h:45` `kStaggerDuration = 3.0f`, `PAStaggerTypes.h:36`, `PABossHUDTypes.h:67`; `FinisherDuration = 1.5f` tại `PAGameplayAbility_Finisher.h:91`; nhãn `"5.0s"` chỉ ở checklist chơi thử `PLAYTEST_CHECKLIST.md:99` / `PROGRESS.md:687`, `combat-hud.md:43,88,167` cũng ghi 3.0s; giá trị vẫn chờ duyệt cảm giác chơi theo `DECISIONS.md:196,210`).
  - Gợi ý cặp font `Cormorant SC` + `Be Vietnam Pro` hỗ trợ đủ dấu tiếng Việt (`origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:4,43-44`) — còn chờ chủ dự án duyệt.

- **Phần ĐÃ LỖI THỜI / VI PHẠM (cần sửa trước khi trình duyệt lại)**:
  1. **Vi phạm luật cách ly màu Đỏ PK `#9E1A1A`** (`DECISIONS.md:329`, `itemization.md:595`): `origin/design/z1-ux-frontend-hud:design/ux/hud.md:215` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:13,175-176,188,449,493,497,510,539,556` dùng `--crimson: #9E1A1A` cho thanh HP người chơi, ghost bar, vignette máu thấp, tâm ngắm Execution Reticle, icon trái tim HP và icon bình máu! *(Đề xuất — chờ chủ dự án / ADR: cần đổi sang sắc màu khác tách biệt hẳn với `#9E1A1A` sau khi chủ dự án chốt bảng màu thống nhất ở mục 2.6; `interaction-patterns.md:92` có phương án `#C42021` cho thanh HP nhưng chưa phải quyết định cuối cùng.)*
  2. **Còn nhắc Lửa Trại (vi phạm N4, `DECISIONS.md:299`)**: `origin/design/z1-ux-frontend-hud:design/ux/merchant-shop.md:6` ghi *"nghỉ tại Sanctuary / Lửa Trại giữa các chuyến dã ngoại"*.
  3. **Sai vị trí Lò Rèn Tier 2 (lệch N4, `DECISIONS.md:298`)**: `origin/design/z1-ux-frontend-hud:design/ux/blacksmith-forge.md:20` đặt lò Tier 2 ngoài hoang dã (*"Ở lò dã ngoại (Tier 2/3) có thể bị quái tấn công"*) — nay `DECISIONS.md:298` dời Tier 2 vào trong thành an toàn **Torchward**, chỉ Tier 3 ở ngoài hoang dã Forbidden Sanctum. *(Lưu ý: tên `"Thợ Rèn Dã Ngoại (Field Forge)"` tại `origin/design/z1-ux-frontend-hud:design/ux/blacksmith-forge.md:110` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:616` KHÔNG phải tên cũ vi phạm N4 — đây vẫn là tên hiện hành của lò Tier 2 trong `blacksmithing-system.md:13,43,116`, chỉ đang là câu hỏi mở chưa chốt đổi ở `PROGRESS.md:1466`.)*
  4. **Thiếu chọn Giới Tính Nam / Nữ (vi phạm N5, `DECISIONS.md:325`)**: `origin/design/z1-ux-frontend-hud:design/ux/character-select.md:44-116` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:411-470` không có nút chọn giới tính cho nhân vật.
  5. **Tên game & tên thành cũ (vi phạm N1 & N4)**: `origin/design/z1-ux-frontend-hud:design/ux/login.md:57,84` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:358,389` ghi `"PROJECT ASCENDANT"`, và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:338` ghi `"Project Ascendant — Giao diện mở đầu & trong game"` thay vì **Mortal Ascension** (tiêu đề dòng 1 `"Ascendant UI Mockups"` không tính là sai vì Ascendant là tên canon của nhóm người chơi, `DECISIONS.md:280`); `origin/design/z1-ux-frontend-hud:design/ux/character-select.md:113` ghi `"Tiền Trạm Verdant"` thay vì thành **Verdant Bastion** (`DECISIONS.md:295`).
  6. **Boss Soul thiếu phí 5.000 Gold & HUD Boss chỉ có 2 bộ phận (lệch Y5, `DECISIONS.md:223`)**: `origin/design/z1-ux-frontend-hud:design/ux/blacksmith-forge.md:80` thiếu phí **5.000 Gold** và đầu ra theo class; `origin/design/z1-ux-frontend-hud:design/ux/hud.md:63,220` và `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:481` chỉ hiển thị 2 bộ phận (`Sừng`, `Đuôi`) thay vì 4 bộ phận.
  7. **Giá Bản Đồ Mật Cảnh lệch Y4**: `origin/design/z1-ux-frontend-hud:design/ux/merchant-shop.md:55` & `origin/design/z1-ux-frontend-hud:design/ux/mockups/ascendant-ui-mockups.html:545` ghi `12 Tàn Trang` ↔ code Y4 (`PAWanderingSmuggler.cpp:157`) đặt **50 Tàn Trang**.
  8. **Một số chi tiết đã cũ so với PR Z2/Z3/Z3b & xung đột phím/bán kính**: câu hỏi map `L_FrontEnd` (`origin/design/z1-ux-frontend-hud:design/ux/login.md:223`, `origin/design/z1-ux-frontend-hud:design/ux/character-select.md:187` — Z2 đã dựng 2 map `LoginMap` & `CharacterSelectMap`); cảnh báo lưu mật khẩu rõ ở stub (`origin/design/z1-ux-frontend-hud:design/ux/login.md:172`, `origin/design/z1-ux-frontend-hud:design/ux/register.md:110` — Z2 đã hash SHA-1 + salt); ghi chú M6 Boss chưa nối (`origin/design/z1-ux-frontend-hud:design/ux/hud.md:198` — Z3b đã nối); phím tương tác `[E]` ở `origin/design/z1-ux-frontend-hud:design/ux/merchant-shop.md:30` đụng trực tiếp phím Finisher `E` đang bind ở `PABasePlayerController.cpp:263-265` (trong khi tương tác đang bind `[F]` ở `:268`, còn `art-bible.md:100` lại ghi `[F]` cho kết liễu; ngoài ra `interaction-patterns.md:102` ghi bán kính tương tác `250 cm` lệch `300 cm` của `merchant-economy.md:179`, `DECISIONS.md:217` và code `:228`); vũ khí Acolyte ở `origin/design/z1-ux-frontend-hud:design/ux/character-select.md:96` thiếu `/ Relic` (`DECISIONS.md:133`).
