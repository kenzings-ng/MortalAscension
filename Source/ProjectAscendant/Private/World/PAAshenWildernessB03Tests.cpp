// Copyright Project Ascendant. All Rights Reserved.

#include "Misc/AutomationTest.h"

#if WITH_EDITOR && WITH_DEV_AUTOMATION_TESTS

#include "Dom/JsonObject.h"
#include "Engine/Texture2D.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "PaperFlipbook.h"
#include "PaperSprite.h"
#include "Serialization/JsonSerializer.h"

namespace
{
template <typename T>
T* LoadAshenAsset(const FString& Folder, const FString& AssetName)
{
	const FString Path = FString::Printf(TEXT("/Game/Art/Environment/AshenWilderness/%s/%s.%s"),
		*Folder, *AssetName, *AssetName);
	return LoadObject<T>(nullptr, *Path);
}
}

IMPLEMENT_SIMPLE_AUTOMATION_TEST(
	FPAAshenWildernessB03Test, "ProjectAscendant.World.AshenWildernessB03",
	EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter)

bool FPAAshenWildernessB03Test::RunTest(const FString& Parameters)
{
	const FString Path = FPaths::ProjectContentDir() / TEXT("Art/Environment/metadata/ashen_wilderness_b03.json");
	FString Text;
	TSharedPtr<FJsonObject> Batch;
	if (!TestTrue(TEXT("Read B03 metadata"), FFileHelper::LoadFileToString(Text, *Path)) ||
		!TestTrue(TEXT("Parse B03 metadata"), FJsonSerializer::Deserialize(TJsonReaderFactory<>::Create(Text), Batch) && Batch.IsValid()))
	{
		return false;
	}

	TMap<FString, FString> Folders;
	TMap<FString, UPaperSprite*> Sprites;
	int32 Standing = 0;
	for (const auto& Value : Batch->GetArrayField(TEXT("assets")))
	{
		const auto Row = Value->AsObject();
		if (!TestTrue(TEXT("Asset metadata is an object"), Row.IsValid()))
		{
			continue;
		}
		const FString Name = Row->GetStringField(TEXT("name"));
		const FString Folder = FPaths::GetPath(Row->GetStringField(TEXT("file")));
		const bool bStanding = Row->GetStringField(TEXT("kind")) == TEXT("standing");
		Standing += bStanding ? 1 : 0;
		TestEqual(Name + TEXT(" standing folder"), Folder == TEXT("Standing"), bStanding);
		Folders.Add(Name, Folder);
		auto* Sprite = LoadAshenAsset<UPaperSprite>(Folder, TEXT("SP_") + Name);
		auto* Texture = LoadAshenAsset<UTexture2D>(Folder, TEXT("T_") + Name);
		Sprites.Add(Name, Sprite);
		const bool bSpriteLoaded = TestNotNull(Name + TEXT(" sprite"), Sprite);
		const bool bTextureLoaded = TestNotNull(Name + TEXT(" texture"), Texture);
		const auto& Size = Row->GetArrayField(TEXT("size"));
		if (!TestEqual(Name + TEXT(" size fields"), Size.Num(), 2))
		{
			continue;
		}
		const FIntPoint Pixels(static_cast<int32>(Size[0]->AsNumber()), static_cast<int32>(Size[1]->AsNumber()));
		if (bTextureLoaded)
		{
			TestEqual(Name + TEXT(" texture size"), Texture->GetImportedSize(), Pixels);
			TestTrue(Name + TEXT(" Nearest"), Texture->Filter == TF_Nearest);
			TestTrue(Name + TEXT(" no mipmaps"), Texture->MipGenSettings == TMGS_NoMipmaps);
			TestFalse(Name + TEXT(" no virtual texture streaming"), Texture->VirtualTextureStreaming != 0);
			TestTrue(Name + TEXT(" Pixels2D LOD group"), Texture->LODGroup == TEXTUREGROUP_Pixels2D);
		}
		if (bSpriteLoaded)
		{
			TestEqual(Name + TEXT(" sprite size"), Sprite->GetSourceSize(), FVector2D(Pixels.X, Pixels.Y));
			TestTrue(Name + TEXT(" sprite source"), Sprite->GetSourceTexture() == Texture);
			TestTrue(Name + TEXT(" PPU 1.0"), FMath::IsNearlyEqual(Sprite->GetPixelsPerUnrealUnit(), 1.f));
			FVector2D CustomPivot = FVector2D::ZeroVector;
			const ESpritePivotMode::Type Mode = Sprite->GetPivotMode(CustomPivot);
			if (bStanding)
			{
				const auto& Anchor = Row->GetArrayField(TEXT("anchor_px"));
				TestTrue(Name + TEXT(" custom ground pivot"), Mode == ESpritePivotMode::Custom);
				if (TestEqual(Name + TEXT(" anchor fields"), Anchor.Num(), 2))
				{
					TestEqual(Name + TEXT(" pivot = anchor_px"), CustomPivot,
						FVector2D(Anchor[0]->AsNumber(), Anchor[1]->AsNumber()));
				}
			}
			else
			{
				TestTrue(Name + TEXT(" centre pivot"), Mode == ESpritePivotMode::Center_Center);
			}
		}
	}
	TestEqual(TEXT("Distinct B03 assets"), Sprites.Num(), 467);
	TestEqual(TEXT("Standing asset count"), Standing, 29);

	TSet<FString> Animations;
	for (const auto& Value : Batch->GetArrayField(TEXT("animated_tiles")))
	{
		const auto Clip = Value->AsObject();
		if (!TestTrue(TEXT("Animation metadata is an object"), Clip.IsValid()))
		{
			continue;
		}
		const FString Base = Clip->GetStringField(TEXT("base_name"));
		Animations.Add(Base);
		const auto& Frames = Clip->GetArrayField(TEXT("frames"));
		TestEqual(Base + TEXT(" frame duration (ms)"), Clip->GetNumberField(TEXT("frame_ms")), 180.0);
		if (!TestEqual(Base + TEXT(" metadata frames"), Frames.Num(), 4))
		{
			continue;
		}
		const FString* Folder = Folders.Find(Base + TEXT("_F01"));
		if (!TestNotNull(Base + TEXT(" first frame metadata"), Folder))
		{
			continue;
		}
		auto* Book = LoadAshenAsset<UPaperFlipbook>(*Folder, TEXT("FB_") + Base);
		if (!TestNotNull(Base + TEXT(" flipbook"), Book))
		{
			continue;
		}
		TestTrue(Base + TEXT(" FPS"), FMath::IsNearlyEqual(Book->GetFramesPerSecond(), 1000.f / 180.f, 1.e-5f));
		if (!TestEqual(Base + TEXT(" key frames"), Book->GetNumKeyFrames(), 4))
		{
			continue;
		}
		for (int32 I = 0; I < 4; ++I)
		{
			const FString Name = Base + FString::Printf(TEXT("_F%02d"), I + 1);
			const auto& Key = Book->GetKeyFrameChecked(I);
			TestEqual(Name + TEXT(" metadata order"), Frames[I]->AsString(), Name);
			const UPaperSprite* Expected = Sprites.FindRef(Name);
			TestTrue(Name + TEXT(" key sprite"), Expected && Key.Sprite.Get() == Expected);
			TestEqual(Name + TEXT(" frame run"), Key.FrameRun, 1);
		}
	}
	TestEqual(TEXT("Distinct lava flipbooks"), Animations.Num(), 81);

	const auto Sets = Batch->GetObjectField(TEXT("wang_sets"));
	if (!TestTrue(TEXT("Wang sets present"), Sets.IsValid()))
	{
		return false;
	}
	TestEqual(TEXT("Wang set count"), Sets->Values.Num(), 4);
	for (const FString Family : {TEXT("ash_scorched"), TEXT("basalt_ash"), TEXT("basalt_scorched"), TEXT("ash_lava")})
	{
		const auto Set = Sets->GetObjectField(Family);
		if (!TestTrue(Family + TEXT(" Wang set present"), Set.IsValid()))
		{
			continue;
		}
		const auto Phases = Set->GetObjectField(TEXT("frames"));
		if (!TestTrue(Family + TEXT(" Wang frame maps present"), Phases.IsValid()))
		{
			continue;
		}
		const int32 NumPhases = Family == TEXT("ash_lava") ? 4 : 1;
		TestEqual(Family + TEXT(" Wang frame maps"), Phases->Values.Num(), NumPhases);
		for (int32 Phase = 1; Phase <= NumPhases; ++Phase)
		{
			const FString PhaseName = NumPhases == 1 ? TEXT("static") : FString::Printf(TEXT("F%02d"), Phase);
			const auto Masks = Phases->GetObjectField(PhaseName);
			if (!TestTrue(Family + TEXT(" ") + PhaseName, Masks.IsValid()))
			{
				continue;
			}
			TestEqual(Family + TEXT(" ") + PhaseName + TEXT(" mask count"), Masks->Values.Num(), 16);
			for (int32 I = 0; I < 16; ++I)
			{
				const FString Bits = FString::Printf(TEXT("%d%d%d%d"), (I >> 3) & 1, (I >> 2) & 1, (I >> 1) & 1, I & 1);
				const FString Base = TEXT("MA_TILE_ASH_") + Family.Replace(TEXT("_"), TEXT("")).ToUpper() + TEXT("_M") + Bits;
				const FString Name = NumPhases == 1 ? Base : Base + TEXT("_") + PhaseName;
				TestEqual(Name + TEXT(" Wang mapping"), Masks->GetStringField(Bits), Name);
				TestEqual(Name + TEXT(" Wang folder"), Folders.FindRef(Name), FString(TEXT("Tiles/Wang")));
				TestNotNull(Name + TEXT(" Wang sprite"), Sprites.FindRef(Name));
				if (NumPhases == 4)
				{
					TestTrue(Name + TEXT(" animated shoreline"), Animations.Contains(Base));
				}
			}
		}
	}
	return !HasAnyErrors();
}

#endif // WITH_EDITOR && WITH_DEV_AUTOMATION_TESTS
