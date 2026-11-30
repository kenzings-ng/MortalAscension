// Copyright Project Ascendant. All Rights Reserved.

#include "Misc/AutomationTest.h"
#include "Character/PABaseCharacter.h"
#include "Character/PACharacterMovementComponent.h"
#include "Character/PAStoneGolemBoss.h"
#include "Controller/PAIsometricMovementMath.h"
#include "UI/PACharacterSelectTypes.h"

#if WITH_DEV_AUTOMATION_TESTS

/**
 * Đi bộ mặc định, giữ Shift để chạy (DECISIONS §13 "Nhân vật test", 2026-11-30):
 * - AC-1: nhân vật người chơi và Boss dùng UPACharacterMovementComponent.
 * - AC-2: GetMaxSpeed: chạy = MaxWalkSpeed; đi bộ = 45%; cộng dồn với phạt Kiệt Sức; chỉ khi đi trên mặt đất.
 * - AC-3: cờ đi bộ đi cùng saved move qua FLAG_Custom_0 (client -> server) và move khác cờ không gộp.
 * - AC-5: client tạo saved move kiểu FPASavedMove_Character (cờ thật sự được gửi); SetWalking bỏ qua nhân vật không do máy này điều khiển.
 * - AC-4: với cả 3 class T1, đi bộ nằm giữa 10 và 280 cm/s (hoạt ảnh Walk), chạy >= 280 (hoạt ảnh Run).
 */
IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPATestCharacterLocomotionTests,
	"ProjectAscendant.Character.TestCharacterLocomotion",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPATestCharacterLocomotionTests::RunTest(const FString& Parameters)
{
	// AC-1
	TestTrue(TEXT("AC-1: APABaseCharacter dùng UPACharacterMovementComponent"),
		Cast<UPACharacterMovementComponent>(GetDefault<APABaseCharacter>()->GetCharacterMovement()) != nullptr);
	TestTrue(TEXT("AC-1: APAStoneGolemBoss kế thừa UPACharacterMovementComponent"),
		Cast<UPACharacterMovementComponent>(GetDefault<APAStoneGolemBoss>()->GetCharacterMovement()) != nullptr);
	TestFalse(TEXT("AC-1: mặc định không đi bộ (AI/Boss đủ tốc độ)"), GetDefault<APABaseCharacter>()->WantsToWalk());

	// AC-2
	{
		UPACharacterMovementComponent* Move = NewObject<UPACharacterMovementComponent>();
		Move->MaxWalkSpeed = 520.0f;
		Move->MovementMode = MOVE_Walking;
		TestEqual(TEXT("AC-2: chạy = 520"), Move->GetMaxSpeed(), 520.0f);
		Move->SetWantsToWalk(true);
		TestEqual(TEXT("AC-2: đi bộ = 520 x 0.45 = 234"), Move->GetMaxSpeed(), 234.0f, 0.01f);
		Move->MaxWalkSpeed = UPAIsometricMovementMath::CalculateEffectiveMoveSpeed(520.0f, true);
		TestEqual(TEXT("AC-2: đi bộ + Kiệt Sức = 390 x 0.45 = 175.5"), Move->GetMaxSpeed(), 175.5f, 0.01f);
		Move->SetWantsToWalk(false);
		TestEqual(TEXT("AC-2: thả đi bộ, Kiệt Sức còn 390"), Move->GetMaxSpeed(), 390.0f, 0.01f);
		Move->SetWantsToWalk(true);
		Move->MovementMode = MOVE_Falling;
		TestEqual(TEXT("AC-2: đang rơi không áp hệ số đi bộ"), Move->GetMaxSpeed(), Move->MaxWalkSpeed, 0.01f);
	}

	// AC-3
	{
		FPASavedMove_Character Walking;
		Walking.bSavedWantsToWalk = true;
		TestTrue(TEXT("AC-3: move đi bộ gửi FLAG_Custom_0"), (Walking.GetCompressedFlags() & FSavedMove_Character::FLAG_Custom_0) != 0);
		FPASavedMove_Character Running;
		TestEqual(TEXT("AC-3: move chạy không có FLAG_Custom_0"), Running.GetCompressedFlags() & FSavedMove_Character::FLAG_Custom_0, 0);
		Walking.Clear();
		TestFalse(TEXT("AC-3: Clear xóa cờ đi bộ"), Walking.bSavedWantsToWalk);

		UPACharacterMovementComponent* Server = NewObject<UPACharacterMovementComponent>();
		Server->UpdateFromCompressedFlags(FSavedMove_Character::FLAG_Custom_0);
		TestTrue(TEXT("AC-3: server đọc FLAG_Custom_0 -> đi bộ"), Server->WantsToWalk());
		Server->UpdateFromCompressedFlags(0);
		TestFalse(TEXT("AC-3: server đọc cờ trống -> chạy"), Server->WantsToWalk());

		FPASavedMove_Character Old;
		Old.bSavedWantsToWalk = true;
		const FSavedMovePtr NewMove = MakeShared<FPASavedMove_Character>();
		TestFalse(TEXT("AC-3: move đi bộ và move chạy không được gộp"), Old.CanCombineWith(NewMove, nullptr, 1.0f));
	}

	// AC-5
	{
		UPACharacterMovementComponent* Move = NewObject<UPACharacterMovementComponent>();
		FNetworkPredictionData_Client_Character* ClientData = static_cast<FNetworkPredictionData_Client_Character*>(Move->GetPredictionData_Client());
		if (TestNotNull(TEXT("AC-5: có prediction data client"), ClientData))
		{
			const FSavedMovePtr Allocated = ClientData->AllocateNewMove();
			// Không có RTTI: so bảng hàm ảo với một FPASavedMove_Character mẫu để biết đúng kiểu trước khi ép kiểu.
			const FPASavedMove_Character Reference;
			const bool bIsPAMove = Allocated.IsValid()
				&& *reinterpret_cast<void* const*>(Allocated.Get()) == *reinterpret_cast<void* const*>(&Reference);
			if (TestTrue(TEXT("AC-5: AllocateNewMove trả FPASavedMove_Character"), bIsPAMove))
			{
				static_cast<FPASavedMove_Character*>(Allocated.Get())->bSavedWantsToWalk = true;
				TestTrue(TEXT("AC-5: move do client cấp phát gửi FLAG_Custom_0 khi đi bộ"),
					(Allocated->GetCompressedFlags() & FSavedMove_Character::FLAG_Custom_0) != 0);
			}
		}

		APABaseCharacter* NotLocal = NewObject<APABaseCharacter>();
		NotLocal->SetWalking(true);
		TestFalse(TEXT("AC-5: SetWalking bỏ qua nhân vật không điều khiển cục bộ"), NotLocal->WantsToWalk());
	}

	// AC-4
	const float RunThreshold = 280.0f; // UPAPaperZDAnimInstance::RunningSpeedThreshold
	for (const EPACharacterClass Class : {EPACharacterClass::Vanguard, EPACharacterClass::Ranger, EPACharacterClass::Arcanist})
	{
		const float ClassSpeed = FPACharacterClassRegistry::GetClassInfo(Class).MoveSpeed;
		UPACharacterMovementComponent* Move = NewObject<UPACharacterMovementComponent>();
		Move->MaxWalkSpeed = ClassSpeed;
		Move->MovementMode = MOVE_Walking;
		Move->SetWantsToWalk(true);
		const float Walk = Move->GetMaxSpeed();
		TestTrue(FString::Printf(TEXT("AC-4: class %d đi bộ %.1f cm/s trong (10, 280)"), static_cast<int32>(Class), Walk), Walk > 10.0f && Walk < RunThreshold);
		TestTrue(FString::Printf(TEXT("AC-4: class %d chạy %.0f cm/s >= 280"), static_cast<int32>(Class), ClassSpeed), ClassSpeed >= RunThreshold);
	}

	return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
