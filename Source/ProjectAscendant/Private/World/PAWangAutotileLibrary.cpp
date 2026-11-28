// Copyright Project Ascendant. All Rights Reserved.

#include "World/PAWangAutotileLibrary.h"

int32 UPAWangAutotileLibrary::ComputeCornerMask(bool bTopLeft, bool bTopRight, bool bBottomLeft, bool bBottomRight)
{
	return 8 * bTopLeft + 4 * bTopRight + 2 * bBottomLeft + bBottomRight;
}

bool UPAWangAutotileLibrary::BuildCellMasks(int32 CellWidth, int32 CellHeight, const TArray<bool>& CornerFlags, TArray<int32>& OutMasks)
{
	OutMasks.Reset();
	if (CellWidth <= 0 || CellHeight <= 0)
	{
		return false;
	}

	const int64 CornerCount = (int64(CellWidth) + 1) * (int64(CellHeight) + 1);
	if (CornerCount != CornerFlags.Num())
	{
		return false;
	}

	const int32 Stride = CellWidth + 1;
	OutMasks.Reserve(CellWidth * CellHeight);
	for (int32 CellY = 0; CellY < CellHeight; ++CellY)
	{
		for (int32 CellX = 0; CellX < CellWidth; ++CellX)
		{
			const int32 TopLeft = CellY * Stride + CellX;
			const int32 BottomLeft = TopLeft + Stride;
			OutMasks.Add(ComputeCornerMask(CornerFlags[TopLeft], CornerFlags[TopLeft + 1],
				CornerFlags[BottomLeft], CornerFlags[BottomLeft + 1]));
		}
	}
	return true;
}
