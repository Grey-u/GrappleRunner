// =====================================================================================
//  GRVrLook.h  -  cheaper graphics for the headset (31 Dec 2026)
// =====================================================================================
//  WHAT THIS IS
//  VR has to draw the game 90 times a second, for two eyes. With everything switched on the game manages about
//  40 on a monitor, which would stutter and make you feel sick. This swaps the most expensive effects for
//  cheaper ones while a headset is on, and puts them all back afterwards. Your monitor keeps the full look.
//
//  HOW TO TRY IT WITHOUT A HEADSET
//  While playing, press the ` key and type:   gr.VrLook 1     (cheap look on)      gr.VrLook 0   (full look)
//
//  HOW TO READ THIS FILE
//  This .h only says which functions exist. What they do is in GRVrLook.cpp.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"

namespace GRVrLook
{
	void Set(bool bOn);     // true = cheap look for VR, false = put everything back the way it was
	bool IsOn();
}
