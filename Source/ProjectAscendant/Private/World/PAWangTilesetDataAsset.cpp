// Copyright Project Ascendant. All Rights Reserved.

#include "World/PAWangTilesetDataAsset.h"
#include "PaperSprite.h"

TSoftObjectPtr<UPaperSprite> UPAWangTilesetDataAsset::GetSpriteForMask(int32 MaskIndex) const
{
	if (MaskIndex < 0 || MaskIndex >= static_cast<int32>(UE_ARRAY_COUNT(SpritesByMask)))
	{
		return {};
	}
	return SpritesByMask[MaskIndex];
}
