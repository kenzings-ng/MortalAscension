// Copyright Project Ascendant. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "PACharacterMovementComponent.generated.h"

/**
 * UPACharacterMovementComponent
 *
 * Đi bộ / chạy của người chơi (DECISIONS §13 "Nhân vật test: đi bộ mặc định, giữ Shift để chạy", 2026-11-30).
 * Cờ bWantsToWalk đi cùng từng saved move qua FLAG_Custom_0, nên client prediction, server và replay khi
 * bị sửa vị trí đều dùng cùng tốc độ của move đó (không RPC riêng, không replicate cờ).
 * Khi đi bộ, GetMaxSpeed nhân MaxWalkSpeed (đã gồm phạt Kiệt Sức) với kWalkSpeedMultiplier.
 * AI và Boss không bật cờ nên luôn đủ tốc độ.
 */
UCLASS()
class PROJECTASCENDANT_API UPACharacterMovementComponent : public UCharacterMovementComponent
{
	GENERATED_BODY()

public:
	/** Chỉ client điều khiển cục bộ (hoặc server với nhân vật của chính nó) đặt cờ này; server nhận qua compressed flags. */
	void SetWantsToWalk(bool bInWantsToWalk) { bWantsToWalk = bInWantsToWalk; }
	bool WantsToWalk() const { return bWantsToWalk; }

	virtual float GetMaxSpeed() const override;
	virtual FNetworkPredictionData_Client* GetPredictionData_Client() const override;

	/** Public để test round-trip compressed flags. */
	virtual void UpdateFromCompressedFlags(uint8 Flags) override;

	/** Replay saved moves ghi đè bWantsToWalk; giữ lại input hiện tại sau replay (giống bWantsToCrouch của engine). */
	virtual bool ClientUpdatePositionAfterServerUpdate() override;

private:
	bool bWantsToWalk = false;
};

/** Saved move mang thêm cờ đi bộ (FLAG_Custom_0). */
class PROJECTASCENDANT_API FPASavedMove_Character : public FSavedMove_Character
{
public:
	typedef FSavedMove_Character Super;

	bool bSavedWantsToWalk = false;

	virtual void Clear() override;
	virtual uint8 GetCompressedFlags() const override;
	virtual bool CanCombineWith(const FSavedMovePtr& NewMove, ACharacter* InCharacter, float MaxDelta) const override;
	virtual void SetMoveFor(ACharacter* C, float InDeltaTime, FVector const& NewAccel, FNetworkPredictionData_Client_Character& ClientData) override;
	virtual void PrepMoveFor(ACharacter* C) override;
};

class PROJECTASCENDANT_API FPANetworkPredictionData_Client_Character : public FNetworkPredictionData_Client_Character
{
public:
	typedef FNetworkPredictionData_Client_Character Super;

	explicit FPANetworkPredictionData_Client_Character(const UCharacterMovementComponent& ClientMovement);
	virtual FSavedMovePtr AllocateNewMove() override;
};
