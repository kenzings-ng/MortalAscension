// Copyright Project Ascendant. All Rights Reserved.

#include "Misc/AutomationTest.h"
#include "PaperSprite.h"
#include "UObject/UObjectGlobals.h"
#include "World/PAWangAutotileLibrary.h"
#include "World/PAWangTilesetDataAsset.h"

#if WITH_DEV_AUTOMATION_TESTS

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPAWangCornerMaskTest, "ProjectAscendant.World.WangAutotile.CornerBits",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPAWangCornerMaskTest::RunTest(const FString& Parameters)
{
	for (int32 Expected = 0; Expected < 16; ++Expected)
	{
		const int32 Actual = UPAWangAutotileLibrary::ComputeCornerMask(
			(Expected & 8) != 0, (Expected & 4) != 0, (Expected & 2) != 0, (Expected & 1) != 0);
		TestEqual(FString::Printf(TEXT("Corner combination %d"), Expected), Actual, Expected);
	}
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPAWangGridTest, "ProjectAscendant.World.WangAutotile.CellMasks",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPAWangGridTest::RunTest(const FString& Parameters)
{
	TArray<bool> Corners;
	TArray<int32> Masks;
	for (bool bMaterialB : {false, true})
	{
		Corners.Init(bMaterialB, 12);
		TestTrue(TEXT("Uniform grid accepted"), UPAWangAutotileLibrary::BuildCellMasks(3, 2, Corners, Masks));
		TArray<int32> Expected;
		Expected.Init(bMaterialB ? 15 : 0, 6);
		TestTrue(TEXT("Every cell uses the pure material mask"), Masks == Expected);
	}

	Corners = {
		true, false, false, true,
		false, true, false, true,
		true, true, false, false
	};
	TestTrue(TEXT("Mixed grid accepted"), UPAWangAutotileLibrary::BuildCellMasks(3, 2, Corners, Masks));
	const TArray<int32> ExpectedMixed = {9, 2, 5, 7, 10, 4};
	TestTrue(TEXT("Shared corners give the six row-major masks"), Masks == ExpectedMixed);
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPAWangInvalidGridTest, "ProjectAscendant.World.WangAutotile.InvalidGrid",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPAWangInvalidGridTest::RunTest(const FString& Parameters)
{
	const TArray<bool> Corners = {false, false, false, false, false, false};
	const FIntPoint InvalidSizes[] = {
		{0, 5}, {5, 0}, {-1, 2}, {2, -1}, {1, 1}, {2, 2}, {MAX_int32, MAX_int32}
	};
	for (const FIntPoint& Size : InvalidSizes)
	{
		TArray<int32> Masks = {15};
		TestFalse(TEXT("Invalid grid rejected"), UPAWangAutotileLibrary::BuildCellMasks(Size.X, Size.Y, Corners, Masks));
		TestTrue(TEXT("Previous result cleared"), Masks.IsEmpty());
	}
	return true;
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPAWangSpriteLookupTest, "ProjectAscendant.World.WangAutotile.SpriteLookup",
	EAutomationTestFlags_ApplicationContextMask | EAutomationTestFlags::ProductFilter)

bool FPAWangSpriteLookupTest::RunTest(const FString& Parameters)
{
	UPAWangTilesetDataAsset* Tileset = NewObject<UPAWangTilesetDataAsset>();
	TestEqual(TEXT("B01 tile size"), Tileset->TileSize, 64);
	TestTrue(TEXT("Unassigned sprite is null"), Tileset->GetSpriteForMask(7).IsNull());
	for (int32 MaskIndex = 0; MaskIndex < 16; ++MaskIndex)
	{
		Tileset->SpritesByMask[MaskIndex] = NewObject<UPaperSprite>();
	}
	for (int32 MaskIndex = 0; MaskIndex < 16; ++MaskIndex)
	{
		TestTrue(TEXT("Lookup preserves mask index"), Tileset->GetSpriteForMask(MaskIndex) == Tileset->SpritesByMask[MaskIndex]);
	}
	TestTrue(TEXT("Negative mask is null"), Tileset->GetSpriteForMask(-1).IsNull());
	TestTrue(TEXT("Mask beyond 15 is null"), Tileset->GetSpriteForMask(16).IsNull());
	return true;
}

#endif // WITH_DEV_AUTOMATION_TESTS
