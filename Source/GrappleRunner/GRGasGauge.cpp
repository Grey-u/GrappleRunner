// =====================================================================================
//  GRGasGauge.cpp  -  how the gas gauge is drawn and where it floats
// =====================================================================================
//
//  THE PIECES
//    BeginPlay   makes the little panel (a Slate widget shown on a flat card in the world)
//    Build       the picture: "GAS", a bar that empties, and the percentage
//    Tick        reads the tank, eases the bar, and moves the card in front of your body
//    ColourFor   green / orange / red by how full the tank is
//
//  READING SLATE CODE
//  "SNew(SVerticalBox) + SVerticalBox::Slot() [ ... ]" = a column; [ ] holds what's inside.
//  "_Lambda([this]{ ... })" = worked out again every frame, so the bar can move live.
// =====================================================================================
#include "GRGasGauge.h"
#include "GRArsenal.h"          // ammo
#include "GREndlessSpawner.h"   // distance, flow and score
#include "Kismet/KismetMaterialLibrary.h"
#include "Materials/MaterialParameterCollection.h"
#include "GrappleRig.h"

#include "Brushes/SlateRoundedBoxBrush.h"
#include "Camera/CameraComponent.h"
#include "Components/WidgetComponent.h"
#include "EngineUtils.h"
#include "Styling/CoreStyle.h"
#include "Widgets/Layout/SBorder.h"
#include "Widgets/Layout/SBox.h"
#include "Widgets/SBoxPanel.h"
#include "Widgets/SOverlay.h"
#include "Widgets/Text/STextBlock.h"

namespace
{
	const float RunRowsPixels = 86.f;           // extra height for the endless run's two lines
	const FVector2D GaugePixels(320.f, 92.f);   // the card's size in pixels (it's scaled to WidthCm)
	// Brushes must outlive the widget, so they live here for the whole game.
	FSlateRoundedBoxBrush& BackBrush() { static FSlateRoundedBoxBrush B(FLinearColor::White, 18.f, FLinearColor(0.55f, 0.65f, 0.47f, 0.5f), 2.f); return B; }
	FSlateRoundedBoxBrush& BarBrush() { static FSlateRoundedBoxBrush B(FLinearColor::White, 9.f); return B; }
}

FLinearColor AGRGasGauge::ColourFor(float Fraction)
{
	if (Fraction > 0.5f)
	{
		return FLinearColor(0.35f, 0.95f, 0.35f);   // green: plenty
	}
	if (Fraction > 0.2f)
	{
		return FLinearColor(1.f, 0.45f, 0.06f);     // orange: getting low
	}
	return FLinearColor(1.f, 0.12f, 0.08f);         // red: nearly empty
}

AGRGasGauge::AGRGasGauge()
{
	PrimaryActorTick.bCanEverTick = true;
	PrimaryActorTick.TickGroup = TG_PostUpdateWork;   // after the player has moved this frame, so it doesn't lag behind

	Panel = CreateDefaultSubobject<UWidgetComponent>(TEXT("Panel"));
	RootComponent = Panel;
	Panel->SetWidgetSpace(EWidgetSpace::World);
	Panel->SetDrawSize(GaugePixels);
	Panel->SetPivot(FVector2D(0.5f, 0.5f));
	Panel->SetTwoSided(true);
	Panel->SetBlendMode(EWidgetBlendMode::Masked);                // solid card, cut-out corners
	Panel->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // never blocks hooks or the menu pointer
	Panel->SetCastShadow(false);
}

void AGRGasGauge::BeginPlay()
{
	Super::BeginPlay();
	TActorIterator<AGrappleRig> It(GetWorld());
	Rig = It ? *It : nullptr;
	TActorIterator<AGRArsenal> Guns(GetWorld());
	Weapons = Guns ? *Guns : nullptr;
	Root = Build();
	Panel->SetSlateWidget(Root);
	Panel->SetWorldScale3D(FVector(WidthCm / GaugePixels.X));
}

TSharedRef<SWidget> AGRGasGauge::Build()
{
	const FSlateFontInfo Small = FCoreStyle::GetDefaultFontStyle("Bold", 20);
	const FSlateFontInfo Number = FCoreStyle::GetDefaultFontStyle("Bold", 24);
	// The endless run's lines are only there while a run is going.
	auto RunShown = [this] { return Run.IsValid() ? EVisibility::Visible : EVisibility::Collapsed; };
	const FLinearColor Pale(0.75f, 0.8f, 0.72f);
	const FSlateFontInfo Big = FCoreStyle::GetDefaultFontStyle("Bold", 26);
	const FSlateFontInfo Tiny = FCoreStyle::GetDefaultFontStyle("Regular", 15);
	return SNew(SBorder).BorderImage(&BackBrush()).BorderBackgroundColor(FLinearColor(0.006f, 0.009f, 0.007f, 1.f)).Padding(FMargin(18.f, 10.f))
	[
		SNew(SVerticalBox)
		+ SVerticalBox::Slot().AutoHeight()
		[
			SNew(SHorizontalBox)
			+ SHorizontalBox::Slot().FillWidth(1.f)
			[
				SNew(STextBlock).Text(FText::FromString(TEXT("GAS"))).Font(Small).ColorAndOpacity(FLinearColor(0.75f, 0.8f, 0.72f))
			]
			// holding a gun? then its ammo sits in the middle: rounds left / magazine
			+ SHorizontalBox::Slot().FillWidth(1.f).HAlign(HAlign_Center).VAlign(VAlign_Center)
			[
				SNew(STextBlock).Font(Small)
				.Text_Lambda([this]
				{
					int32 Now = 0, Max = 0;
					return Weapons.IsValid() && Weapons->GetAmmo(Now, Max) ? FText::FromString(FString::Printf(TEXT("%d / %d"), Now, Max)) : FText::GetEmpty();
				})
				.ColorAndOpacity(FLinearColor(0.92f, 0.94f, 0.9f))
			]
			+ SHorizontalBox::Slot().AutoWidth()
			[
				SNew(STextBlock).Font(Number)
				.Text_Lambda([this] { return FText::FromString(FString::Printf(TEXT("%d%%"), FMath::RoundToInt(Shown * 100.f))); })
				.ColorAndOpacity_Lambda([this] { return FSlateColor(ColourFor(Shown)); })
			]
		]
		+ SVerticalBox::Slot().AutoHeight().Padding(0.f, 6.f, 0.f, 0.f)
		[
			// The bar: a dark track with a coloured fill whose width follows the tank.
			SNew(SBox).HeightOverride(18.f)
			[
				SNew(SOverlay)
				+ SOverlay::Slot()
				[
					SNew(SBorder).BorderImage(&BarBrush()).BorderBackgroundColor(FLinearColor(0.05f, 0.06f, 0.05f, 1.f))
				]
				+ SOverlay::Slot().HAlign(HAlign_Left)
				[
					SNew(SBox).WidthOverride_Lambda([this] { return FOptionalSize(FMath::Max(0.f, Shown) * (GaugePixels.X - 36.f)); })
					[
						SNew(SBorder).BorderImage(&BarBrush())
						.BorderBackgroundColor_Lambda([this]
						{
							FLinearColor C = ColourFor(Shown);
							if (Shown <= 0.2f)
							{
								C *= 0.6f + 0.4f * FMath::Abs(FMath::Sin(Clock * 6.f));   // low: pulse
							}
							if (FlashLeft > 0.f)
							{
								C = FMath::Lerp(C, FLinearColor::White, FlashLeft);         // just refilled: flash
							}
							return FSlateColor(C);
						})
					]
				]
			]
		]
		// ---- endless run: distance on the left, flow multiplier on the right
		+ SVerticalBox::Slot().AutoHeight().Padding(0.f, 8.f, 0.f, 0.f)
		[
			SNew(SHorizontalBox).Visibility_Lambda(RunShown)
			+ SHorizontalBox::Slot().FillWidth(1.f).VAlign(VAlign_Center)
			[
				SNew(STextBlock).Font(Big).ColorAndOpacity(FLinearColor(0.92f, 0.94f, 0.9f))
				.Text_Lambda([this] { return Run.IsValid() ? FText::FromString(FText::AsNumber(FMath::FloorToInt(Run->GetDistance())).ToString() + TEXT(" m")) : FText::GetEmpty(); })
			]
			+ SHorizontalBox::Slot().AutoWidth().VAlign(VAlign_Center)
			[
				// x1 is grey (nothing to shout about); higher is gold, and it swells when it goes up
				SNew(STextBlock).Font_Lambda([this] { return FCoreStyle::GetDefaultFontStyle("Bold", 24 + FMath::RoundToInt(FlowPop * 8.f)); })
				.Text_Lambda([this] { return Run.IsValid() ? FText::FromString(FString::Printf(TEXT("x%d"), Run->GetFlow())) : FText::GetEmpty(); })
				.ColorAndOpacity_Lambda([this] { return FSlateColor(LastFlow > 1 ? FLinearColor(1.f, 0.72f, 0.2f) : FLinearColor(0.4f, 0.43f, 0.4f)); })
			]
		]
		// ---- and the score, with the best one beside it
		+ SVerticalBox::Slot().AutoHeight()
		[
			SNew(SHorizontalBox).Visibility_Lambda(RunShown)
			+ SHorizontalBox::Slot().FillWidth(1.f)
			[
				SNew(STextBlock).Font(Tiny).ColorAndOpacity(Pale)
				.Text_Lambda([this] { return Run.IsValid() ? FText::FromString(TEXT("SCORE  ") + FText::AsNumber(FMath::FloorToInt(Run->GetScore())).ToString()) : FText::GetEmpty(); })
			]
			+ SHorizontalBox::Slot().AutoWidth()
			[
				SNew(STextBlock).Font(Tiny).ColorAndOpacity(FLinearColor(0.45f, 0.48f, 0.44f))
				.Text_Lambda([this] { return Run.IsValid() ? FText::FromString(TEXT("BEST  ") + FText::AsNumber(FMath::FloorToInt(FMath::Max(Run->GetScore(), Run->GetBestScore()))).ToString()) : FText::GetEmpty(); })
			]
		]
	];
}

// Is an endless run going? Then make the card taller for its two lines, and make the flow
// number swell for a moment each time it goes up.
void AGRGasGauge::WatchRun(float DeltaSeconds)
{
	if (!Weapons.IsValid())
	{
		TActorIterator<AGRArsenal> Guns(GetWorld());
		Weapons = Guns ? *Guns : nullptr;
	}
	if (!Run.IsValid())
	{
		for (TActorIterator<AGREndlessSpawner> It(GetWorld()); It; ++It)
		{
			if (It->IsRunning())
			{
				Run = *It;
				Panel->SetDrawSize(FVector2D(GaugePixels.X, GaugePixels.Y + RunRowsPixels));
				break;
			}
		}
	}
	FlowPop = FMath::Max(0.f, FlowPop - DeltaSeconds * 3.f);
	const int32 Flow = Run.IsValid() ? Run->GetFlow() : 1;
	if (Flow > LastFlow)
	{
		FlowPop = 1.f;
	}
	LastFlow = Flow;
}

void AGRGasGauge::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	AGrappleRig* R = Rig.Get();
	UCameraComponent* Eyes = R ? R->GetEyes() : nullptr;
	if (!R || !Eyes)
	{
		return;
	}
	Clock += DeltaSeconds;
	FlashLeft = FMath::Max(0.f, FlashLeft - DeltaSeconds);
	WatchRun(DeltaSeconds);

	// Read the tank and ease the bar toward it (refills slide up, drains are near-instant).
	const float Real = R->GetGas() / FMath::Max(1.f, R->GetGasMax());
	if (LastGas >= 0.f && R->GetGas() > LastGas + 5.f)
	{
		Flash();   // a big jump up = a canister was sliced
	}
	LastGas = R->GetGas();
	Shown = FMath::FInterpTo(Shown, Real, DeltaSeconds, Real > Shown ? 6.f : 20.f);

	// Screen-edge warning (Grey, 14 Nov): the edges of your view pulse ORANGE when the tank is
	// low (25% or less) and flash RED, faster, when it's nearly or completely empty (10% or
	// less). The anime post-process (anime_world.py) draws it; this just says what colour and
	// how strong, through MPC_GRToon's "GasWarn" (rgb = colour, a = strength).
	static TSoftObjectPtr<UMaterialParameterCollection> ToonParams(FSoftObjectPath(TEXT("/Game/GrappleRunner/Nature/MPC_GRToon.MPC_GRToon")));
	if (UMaterialParameterCollection* ToonP = ToonParams.LoadSynchronous())
	{
		FLinearColor Warn(0.f, 0.f, 0.f, 0.f);
		if (Real <= 0.10f)
		{
			const float Pulse = 0.5f + 0.5f * FMath::Sin(Clock * 14.f);
			Warn = FLinearColor(1.f, 0.08f, 0.04f, 0.15f + 0.65f * Pulse);
		}
		else if (Real <= 0.25f)
		{
			const float Pulse = 0.5f + 0.5f * FMath::Sin(Clock * 6.f);
			Warn = FLinearColor(1.f, 0.5f, 0.05f, 0.45f * Pulse);
		}
		UKismetMaterialLibrary::SetVectorParameterValue(this, ToonP, TEXT("GasWarn"), Warn);
	}

	// Where it goes. VR: on the left wrist. Desktop: on your left hip (look down to read it).
	const FVector EyeAt = Eyes->GetComponentLocation();
	FVector At;
	if (R->IsUsingVR() && R->GetHand(0))
	{
		const USceneComponent* Hand = R->GetHand(0);
		At = Hand->GetComponentLocation() + Hand->GetUpVector() * 6.f - Hand->GetForwardVector() * 8.f;
	}
	else
	{
		// Turn with your body (yaw only), not with your head, so it doesn't swim when you look up or down.
		const FRotator Yaw(0.f, Eyes->GetComponentRotation().Yaw, 0.f);
		At = EyeAt + Yaw.RotateVector(FVector(Ahead, Side, -Down));
	}
	SetActorLocation(At);
	SetActorRotation((EyeAt - At).Rotation());   // always faces your eyes, so it's easy to read
}
