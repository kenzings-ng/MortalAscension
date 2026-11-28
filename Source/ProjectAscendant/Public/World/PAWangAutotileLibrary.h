// Copyright Project Ascendant. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "Kismet/BlueprintFunctionLibrary.h"
#include "PAWangAutotileLibrary.generated.h"

UCLASS()
class PROJECTASCENDANT_API UPAWangAutotileLibrary : public UBlueprintFunctionLibrary
{
	GENERATED_BODY()

public:
	/** False selects material A, true selects material B. */
	UFUNCTION(BlueprintPure, Category = "World|Wang Autotile")
	static int32 ComputeCornerMask(bool bTopLeft, bool bTopRight, bool bBottomLeft, bool bBottomRight);

	/** Both arrays are row-major from top left. Invalid dimensions or corner counts clear OutMasks. */
	UFUNCTION(BlueprintPure, Category = "World|Wang Autotile")
	static bool BuildCellMasks(int32 CellWidth, int32 CellHeight, const TArray<bool>& CornerFlags, TArray<int32>& OutMasks);
};
