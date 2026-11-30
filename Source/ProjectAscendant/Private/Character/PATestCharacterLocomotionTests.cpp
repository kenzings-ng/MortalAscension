// Copyright Project Ascendant. All Rights Reserved.

#include "Misc/AutomationTest.h"
#include "Character/PABaseCharacter.h"
#include "Controller/PAIsometricMovementMath.h"
#include "UI/PACharacterSelectTypes.h"

#if WITH_DEV_AUTOMATION_TESTS

/**
 * Nhân vật test (DECISIONS §13 "Nhân vật test", 2026-11-30):
 * - AC-1: chọn hoạt ảnh thân theo trạng thái, ưu tiên Death > Hurt > Dash > Attack > Run/Walk > Idle.
 * - AC-2: đi bộ mặc định (45% tốc độ class) nằm dưới ngưỡng hoạt ảnh chạy 280 cm/s; chạy (Shift) nằm trên, với cả 3 class.
 * Hình nhân vật chờ lô art mới (agent-sprite-forge + Codex, duyệt theo lô); flipbook proxy vẫn rỗng nên Tick không bật.
 */
IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPATestCharacterLocomotionTests,
	"ProjectAscendant.Character.TestCharacterLocomotion",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPATestCharacterLocomotionTests::RunTest(const FString& Parameters)
{
	using V = EPALocomotionVisual;
	const float Run = 280.0f;

	// AC-1
	TestEqual(TEXT("AC-1: đứng yên -> Idle"), APABaseCharacter::SelectLocomotionVisual(0.0f, Run, false, false, false, false), V::Idle);
	TestEqual(TEXT("AC-1: 10 cm/s vẫn là Idle"), APABaseCharacter::SelectLocomotionVisual(10.0f, Run, false, false, false, false), V::Idle);
	TestEqual(TEXT("AC-1: 234 cm/s -> Walk"), APABaseCharacter::SelectLocomotionVisual(234.0f, Run, false, false, false, false), V::Walk);
	TestEqual(TEXT("AC-1: 280 cm/s -> Run"), APABaseCharacter::SelectLocomotionVisual(280.0f, Run, false, false, false, false), V::Run);
	TestEqual(TEXT("AC-1: đang đánh khi chạy -> Attack"), APABaseCharacter::SelectLocomotionVisual(520.0f, Run, true, false, false, false), V::Attack);
	TestEqual(TEXT("AC-1: lướt thắng đánh -> Dash"), APABaseCharacter::SelectLocomotionVisual(900.0f, Run, true, true, false, false), V::Dash);
	TestEqual(TEXT("AC-1: trúng đòn thắng lướt -> Hurt"), APABaseCharacter::SelectLocomotionVisual(0.0f, Run, true, true, true, false), V::Hurt);
	TestEqual(TEXT("AC-1: chết thắng mọi trạng thái -> Death"), APABaseCharacter::SelectLocomotionVisual(0.0f, Run, true, true, true, true), V::Death);

	// AC-2
	for (const EPACharacterClass Class : {EPACharacterClass::Vanguard, EPACharacterClass::Ranger, EPACharacterClass::Arcanist})
	{
		const float ClassSpeed = FPACharacterClassRegistry::GetClassInfo(Class).MoveSpeed;
		const float WalkSpeed = ClassSpeed * UPAIsometricMovementMath::kWalkSpeedMultiplier;
		TestTrue(FString::Printf(TEXT("AC-2: class %d đi bộ %.0f cm/s > 10 (có hoạt ảnh đi)"), static_cast<int32>(Class), WalkSpeed), WalkSpeed > 10.0f);
		TestTrue(FString::Printf(TEXT("AC-2: class %d đi bộ %.0f cm/s < 280 (không lẫn hoạt ảnh chạy)"), static_cast<int32>(Class), WalkSpeed), WalkSpeed < Run);
		TestTrue(FString::Printf(TEXT("AC-2: class %d chạy %.0f cm/s >= 280"), static_cast<int32>(Class), ClassSpeed), ClassSpeed >= Run);
		TestTrue(FString::Printf(TEXT("AC-2: class %d kiệt sức khi chạy %.0f cm/s vẫn >= 280"), static_cast<int32>(Class), ClassSpeed),
			UPAIsometricMovementMath::CalculateEffectiveMoveSpeed(ClassSpeed, true) >= Run);
	}

	return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
