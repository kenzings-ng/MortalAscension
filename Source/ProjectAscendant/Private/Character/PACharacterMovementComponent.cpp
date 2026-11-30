// Copyright Project Ascendant. All Rights Reserved.

#include "Character/PACharacterMovementComponent.h"
#include "Controller/PAIsometricMovementMath.h"
#include "GameFramework/Character.h"

float UPACharacterMovementComponent::GetMaxSpeed() const
{
	const float MaxSpeed = Super::GetMaxSpeed();
	if (bWantsToWalk && (MovementMode == MOVE_Walking || MovementMode == MOVE_NavWalking))
	{
		return MaxSpeed * UPAIsometricMovementMath::kWalkSpeedMultiplier;
	}
	return MaxSpeed;
}

void UPACharacterMovementComponent::UpdateFromCompressedFlags(uint8 Flags)
{
	Super::UpdateFromCompressedFlags(Flags);
	bWantsToWalk = (Flags & FSavedMove_Character::FLAG_Custom_0) != 0;
}

bool UPACharacterMovementComponent::ClientUpdatePositionAfterServerUpdate()
{
	const bool bRealWantsToWalk = bWantsToWalk;
	const bool bResult = Super::ClientUpdatePositionAfterServerUpdate();
	bWantsToWalk = bRealWantsToWalk;
	return bResult;
}

FNetworkPredictionData_Client* UPACharacterMovementComponent::GetPredictionData_Client() const
{
	if (!ClientPredictionData)
	{
		UPACharacterMovementComponent* MutableThis = const_cast<UPACharacterMovementComponent*>(this);
		MutableThis->ClientPredictionData = new FPANetworkPredictionData_Client_Character(*this);
	}
	return ClientPredictionData;
}

void FPASavedMove_Character::Clear()
{
	Super::Clear();
	bSavedWantsToWalk = false;
}

uint8 FPASavedMove_Character::GetCompressedFlags() const
{
	uint8 Result = Super::GetCompressedFlags();
	if (bSavedWantsToWalk)
	{
		Result |= FLAG_Custom_0;
	}
	return Result;
}

bool FPASavedMove_Character::CanCombineWith(const FSavedMovePtr& NewMove, ACharacter* InCharacter, float MaxDelta) const
{
	if (bSavedWantsToWalk != static_cast<const FPASavedMove_Character*>(NewMove.Get())->bSavedWantsToWalk)
	{
		return false;
	}
	return Super::CanCombineWith(NewMove, InCharacter, MaxDelta);
}

void FPASavedMove_Character::SetMoveFor(ACharacter* C, float InDeltaTime, FVector const& NewAccel, FNetworkPredictionData_Client_Character& ClientData)
{
	Super::SetMoveFor(C, InDeltaTime, NewAccel, ClientData);
	if (const UPACharacterMovementComponent* Move = C ? Cast<UPACharacterMovementComponent>(C->GetCharacterMovement()) : nullptr)
	{
		bSavedWantsToWalk = Move->WantsToWalk();
	}
}

void FPASavedMove_Character::PrepMoveFor(ACharacter* C)
{
	Super::PrepMoveFor(C);
	if (UPACharacterMovementComponent* Move = C ? Cast<UPACharacterMovementComponent>(C->GetCharacterMovement()) : nullptr)
	{
		Move->SetWantsToWalk(bSavedWantsToWalk);
	}
}

FPANetworkPredictionData_Client_Character::FPANetworkPredictionData_Client_Character(const UCharacterMovementComponent& ClientMovement)
	: Super(ClientMovement)
{
}

FSavedMovePtr FPANetworkPredictionData_Client_Character::AllocateNewMove()
{
	return FSavedMovePtr(new FPASavedMove_Character());
}
