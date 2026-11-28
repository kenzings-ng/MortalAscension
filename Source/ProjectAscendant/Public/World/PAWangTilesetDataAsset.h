// Copyright Project Ascendant. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "Engine/DataAsset.h"
#include "UObject/SoftObjectPtr.h"
#include "PAWangTilesetDataAsset.generated.h"

class UPaperSprite;

/** One ordered material pair from a 64x64 Wang corner tileset. */
UCLASS(BlueprintType)
class PROJECTASCENDANT_API UPAWangTilesetDataAsset : public UPrimaryDataAsset
{
	GENERATED_BODY()

public:
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Tileset")
	int32 TileSize = 64;

	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Tileset")
	FName MaterialA;

	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Tileset")
	FName MaterialB;

	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Tileset")
	TArray<TSoftObjectPtr<UPaperSprite>> BaseVariantsA;

	UPROPERTY(EditAnywhere, BlueprintReadOnly, Category = "Tileset")
	TArray<TSoftObjectPtr<UPaperSprite>> BaseVariantsB;

	UPROPERTY(EditAnywhere, Category = "Tileset")
	TSoftObjectPtr<UPaperSprite> SpritesByMask[16];

	UFUNCTION(BlueprintPure, Category = "Tileset")
	TSoftObjectPtr<UPaperSprite> GetSpriteForMask(int32 MaskIndex) const;
};
