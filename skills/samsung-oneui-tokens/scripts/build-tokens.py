#!/usr/bin/env python3
"""Generates Android XML, Jetpack Compose, Flutter, SwiftUI, and W3C DTCG tokens
from skills/samsung-oneui-tokens/assets/oneui-tokens.json."""

import json
import os

SKILL_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC_JSON = os.path.join(SKILL_DIR, "assets", "oneui-tokens.json")
RES_DIR = os.path.join(SKILL_DIR, "resources")


def main():
    with open(SRC_JSON, "r", encoding="utf-8") as f:
        tokens = json.load(f)

    light = tokens["color"]["light"]
    dark = tokens["color"]["dark"]
    rad = tokens["radius"]
    sp = tokens["spacing"]

    os.makedirs(os.path.join(RES_DIR, "android-xml"), exist_ok=True)
    os.makedirs(os.path.join(RES_DIR, "compose"), exist_ok=True)
    os.makedirs(os.path.join(RES_DIR, "flutter"), exist_ok=True)
    os.makedirs(os.path.join(RES_DIR, "swiftui"), exist_ok=True)

    # 1. Android XML (colors.xml, colors-night.xml, dimens.xml, themes.xml)
    colors_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="oui_bg">{light["bg"]}</color>
    <color name="oui_bg_alt">{light["bgAlt"]}</color>
    <color name="oui_surface">{light["surface"]}</color>
    <color name="oui_surface_elevated">{light["surfaceElevated"]}</color>
    <color name="oui_surface_nested">{light["surfaceNested"]}</color>
    <color name="oui_text_primary">{light["textPrimary"]}</color>
    <color name="oui_text_emphasis">{light["textEmphasis"]}</color>
    <color name="oui_text_secondary">{light["textSecondary"]}</color>
    <color name="oui_text_disabled">{light["textDisabled"]}</color>
    <color name="oui_divider">{light["divider"]}</color>
    <color name="oui_primary">{light["primary"]}</color>
    <color name="oui_primary_action">{light["primaryAction"]}</color>
    <color name="oui_danger">{light["danger"]}</color>
    <color name="oui_success">{light["success"]}</color>
    <color name="oui_warning">{light["warning"]}</color>
</resources>
"""
    colors_night_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="oui_bg">{dark["bg"]}</color>
    <color name="oui_bg_alt">{dark["bgAlt"]}</color>
    <color name="oui_surface">{dark["surface"]}</color>
    <color name="oui_surface_elevated">{dark["surfaceElevated"]}</color>
    <color name="oui_surface_nested">{dark["surfaceNested"]}</color>
    <color name="oui_text_primary">{dark["textPrimary"]}</color>
    <color name="oui_text_emphasis">{dark["textEmphasis"]}</color>
    <color name="oui_text_secondary">{dark["textSecondary"]}</color>
    <color name="oui_text_disabled">{dark["textDisabled"]}</color>
    <color name="oui_divider">{dark["divider"]}</color>
    <color name="oui_primary">{dark["primary"]}</color>
    <color name="oui_primary_action">{dark["primaryAction"]}</color>
    <color name="oui_danger">{dark["danger"]}</color>
    <color name="oui_success">{dark["success"]}</color>
    <color name="oui_warning">{dark["warning"]}</color>
</resources>
"""
    dimens_xml = f"""<?xml version="1.0" encoding="utf-8"?>
<resources>
    <dimen name="oui_radius_card">{rad["card"].replace("px", "dp")}</dimen>
    <dimen name="oui_radius_dialog">{rad["dialog"].replace("px", "dp")}</dimen>
    <dimen name="oui_radius_medium">{rad["medium"].replace("px", "dp")}</dimen>
    <dimen name="oui_radius_small">{rad["small"].replace("px", "dp")}</dimen>
    <dimen name="oui_gutter">{sp["gutter"].replace("px", "dp")}</dimen>
    <dimen name="oui_gutter_compact">{sp["gutterCompact"].replace("px", "dp")}</dimen>
    <dimen name="oui_card_padding_x">{sp["cardPaddingX"].replace("px", "dp")}</dimen>
    <dimen name="oui_card_padding_y">{sp["cardPaddingY"].replace("px", "dp")}</dimen>
    <dimen name="oui_card_gap">{sp["cardGap"].replace("px", "dp")}</dimen>
    <dimen name="oui_touch_min">{sp["touchMin"].replace("px", "dp")}</dimen>
    <dimen name="oui_list_single_height">{sp["listSingleHeight"].replace("px", "dp")}</dimen>
    <dimen name="oui_list_double_height">{sp["listDoubleHeight"].replace("px", "dp")}</dimen>
    <dimen name="oui_appbar_collapsed_height">{sp["appbarCollapsedHeight"].replace("px", "dp")}</dimen>
    <dimen name="oui_bottom_bar_height">{sp["bottomBarHeight"].replace("px", "dp")}</dimen>
</resources>
"""
    themes_xml = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="Theme.OneUI" parent="Theme.Material3.DayNight.NoActionBar">
        <item name="android:windowBackground">@color/oui_bg</item>
        <item name="colorPrimary">@color/oui_primary</item>
        <item name="colorSurface">@color/oui_surface</item>
        <item name="colorOnSurface">@color/oui_text_primary</item>
        <item name="colorError">@color/oui_danger</item>
        <item name="android:statusBarColor">@android:color/transparent</item>
        <item name="android:navigationBarColor">@android:color/transparent</item>
    </style>
</resources>
"""
    for name, body in [
        ("colors.xml", colors_xml),
        ("colors-night.xml", colors_night_xml),
        ("dimens.xml", dimens_xml),
        ("themes.xml", themes_xml),
    ]:
        with open(os.path.join(RES_DIR, "android-xml", name), "w", encoding="utf-8") as f:
            f.write(body)

    # 2. Jetpack Compose (Color.kt, Shapes.kt, Type.kt, OneUITheme.kt)
    def hex_kt(h):
        return "0xFF" + h.lstrip("#").upper()

    color_kt = f"""package com.oneui.tokens

import androidx.compose.ui.graphics.Color

object OneUIColors {{
    object Light {{
        val Bg = Color({hex_kt(light["bg"])})
        val BgAlt = Color({hex_kt(light["bgAlt"])})
        val Surface = Color({hex_kt(light["surface"])})
        val SurfaceElevated = Color({hex_kt(light["surfaceElevated"])})
        val SurfaceNested = Color({hex_kt(light["surfaceNested"])})
        val TextPrimary = Color({hex_kt(light["textPrimary"])})
        val TextEmphasis = Color({hex_kt(light["textEmphasis"])})
        val TextSecondary = Color({hex_kt(light["textSecondary"])})
        val Divider = Color({hex_kt(light["divider"])})
        val Primary = Color({hex_kt(light["primary"])})
        val PrimaryAction = Color({hex_kt(light["primaryAction"])})
        val Danger = Color({hex_kt(light["danger"])})
        val Success = Color({hex_kt(light["success"])})
        val Warning = Color({hex_kt(light["warning"])})
    }}

    object Dark {{
        val Bg = Color({hex_kt(dark["bg"])})
        val BgAlt = Color({hex_kt(dark["bgAlt"])})
        val Surface = Color({hex_kt(dark["surface"])})
        val SurfaceElevated = Color({hex_kt(dark["surfaceElevated"])})
        val SurfaceNested = Color({hex_kt(dark["surfaceNested"])})
        val TextPrimary = Color({hex_kt(dark["textPrimary"])})
        val TextEmphasis = Color({hex_kt(dark["textEmphasis"])})
        val TextSecondary = Color({hex_kt(dark["textSecondary"])})
        val Divider = Color({hex_kt(dark["divider"])})
        val Primary = Color({hex_kt(dark["primary"])})
        val PrimaryAction = Color({hex_kt(dark["primaryAction"])})
        val Danger = Color({hex_kt(dark["danger"])})
        val Success = Color({hex_kt(dark["success"])})
        val Warning = Color({hex_kt(dark["warning"])})
    }}
}}
"""
    shapes_kt = """package com.oneui.tokens

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Shapes
import androidx.compose.ui.unit.dp

val OneUIShapes = Shapes(
    extraSmall = RoundedCornerShape(12.dp),
    small = RoundedCornerShape(20.dp),
    medium = RoundedCornerShape(26.dp),
    large = RoundedCornerShape(28.dp),
    extraLarge = RoundedCornerShape(percent = 50),
)
"""
    type_kt = """package com.oneui.tokens

import androidx.compose.material3.Typography
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.sp

val OneUITypography = Typography(
    displaySmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 40.sp, lineHeight = 46.sp),
    titleLarge = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 20.sp, lineHeight = 25.sp),
    titleMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Medium, fontSize = 17.sp, lineHeight = 23.sp),
    bodyMedium = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Normal, fontSize = 15.sp, lineHeight = 21.sp),
    bodySmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 18.sp),
    labelLarge = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.SemiBold, fontSize = 15.sp, lineHeight = 18.sp),
    labelSmall = TextStyle(fontFamily = FontFamily.SansSerif, fontWeight = FontWeight.Medium, fontSize = 12.sp, lineHeight = 14.sp),
)
"""
    theme_kt = """package com.oneui.tokens

import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable

private val OneUILightScheme = lightColorScheme(
    primary = OneUIColors.Light.PrimaryAction,
    background = OneUIColors.Light.Bg,
    surface = OneUIColors.Light.Surface,
    surfaceVariant = OneUIColors.Light.SurfaceNested,
    onBackground = OneUIColors.Light.TextPrimary,
    onSurface = OneUIColors.Light.TextPrimary,
    onSurfaceVariant = OneUIColors.Light.TextSecondary,
    outlineVariant = OneUIColors.Light.Divider,
    error = OneUIColors.Light.Danger,
)

private val OneUIDarkScheme = darkColorScheme(
    primary = OneUIColors.Dark.PrimaryAction,
    background = OneUIColors.Dark.Bg,
    surface = OneUIColors.Dark.Surface,
    surfaceVariant = OneUIColors.Dark.SurfaceNested,
    onBackground = OneUIColors.Dark.TextPrimary,
    onSurface = OneUIColors.Dark.TextPrimary,
    onSurfaceVariant = OneUIColors.Dark.TextSecondary,
    outlineVariant = OneUIColors.Dark.Divider,
    error = OneUIColors.Dark.Danger,
)

@Composable
fun OneUITheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    content: @Composable () -> Unit,
) {
    MaterialTheme(
        colorScheme = if (darkTheme) OneUIDarkScheme else OneUILightScheme,
        typography = OneUITypography,
        shapes = OneUIShapes,
        content = content,
    )
}
"""
    for name, body in [
        ("Color.kt", color_kt),
        ("Shapes.kt", shapes_kt),
        ("Type.kt", type_kt),
        ("OneUITheme.kt", theme_kt),
    ]:
        with open(os.path.join(RES_DIR, "compose", name), "w", encoding="utf-8") as f:
            f.write(body)

    # 3. Flutter Dart
    flutter_dart = f"""import 'package:flutter/material.dart';

class OneUITokens {{
  static const double gutter = 24;
  static const double gutterCompact = 16;
  static const double radiusCard = 26;
  static const double radiusDialog = 28;
  static const double radiusMedium = 20;
  static const double radiusSmall = 12;
  static const double touchMin = 48;

  static ThemeData light() => ThemeData(
        useMaterial3: true,
        brightness: Brightness.light,
        scaffoldBackgroundColor: const Color({hex_kt(light["bg"])}),
        cardColor: const Color({hex_kt(light["surface"])}),
        dividerColor: const Color({hex_kt(light["divider"])}),
        colorScheme: const ColorScheme.light(
          primary: Color({hex_kt(light["primaryAction"])}),
          surface: Color({hex_kt(light["surface"])}),
          onSurface: Color({hex_kt(light["textPrimary"])}),
          error: Color({hex_kt(light["danger"])}),
        ),
      );

  static ThemeData dark() => ThemeData(
        useMaterial3: true,
        brightness: Brightness.dark,
        scaffoldBackgroundColor: const Color({hex_kt(dark["bg"])}),
        cardColor: const Color({hex_kt(dark["surface"])}),
        dividerColor: const Color({hex_kt(dark["divider"])}),
        colorScheme: const ColorScheme.dark(
          primary: Color({hex_kt(dark["primaryAction"])}),
          surface: Color({hex_kt(dark["surface"])}),
          onSurface: Color({hex_kt(dark["textPrimary"])}),
          error: Color({hex_kt(dark["danger"])}),
        ),
      );
}}
"""
    with open(os.path.join(RES_DIR, "flutter", "oneui_theme.dart"), "w", encoding="utf-8") as f:
        f.write(flutter_dart)

    # 4. SwiftUI
    swiftui = """import SwiftUI

public enum OneUITokens {
    public static let gutter: CGFloat = 24
    public static let gutterCompact: CGFloat = 16
    public static let radiusCard: CGFloat = 26
    public static let radiusDialog: CGFloat = 28
    public static let radiusMedium: CGFloat = 20
    public static let radiusSmall: CGFloat = 12
    public static let touchMin: CGFloat = 48

    public static let primary = Color(red: 0.012, green: 0.506, blue: 0.996)
    public static let primaryActionLight = Color(red: 0.000, green: 0.447, blue: 0.871)
    public static let primaryActionDark = Color(red: 0.243, green: 0.569, blue: 1.000)
    public static let bgLight = Color(red: 0.965, green: 0.965, blue: 0.965)
    public static let surfaceLight = Color(red: 0.988, green: 0.988, blue: 0.988)
    public static let bgDark = Color(red: 0.004, green: 0.004, blue: 0.004)
    public static let surfaceDark = Color(red: 0.090, green: 0.090, blue: 0.090)
}
"""
    with open(os.path.join(RES_DIR, "swiftui", "OneUITokens.swift"), "w", encoding="utf-8") as f:
        f.write(swiftui)

    # 5. W3C DTCG / Figma Tokens Studio Semantic Map
    dtcg = {
        "$schema": "https://tr.designtokens.org/format/",
        "oneui": {
            "neutral": {
                "0": {"$type": "color", "$value": "#ffffff"},
                "10": {"$type": "color", "$value": "#fcfcfc"},
                "20": {"$type": "color", "$value": "#f6f6f6"},
                "30": {"$type": "color", "$value": "#f2f2f2"},
                "50": {"$type": "color", "$value": "#e6e6e6"},
                "100": {"$type": "color", "$value": "#b5b5b5"},
                "200": {"$type": "color", "$value": "#999999"},
                "300": {"$type": "color", "$value": "#8c8c8c"},
                "600": {"$type": "color", "$value": "#2c2c2c"},
                "700": {"$type": "color", "$value": "#252525"},
                "800": {"$type": "color", "$value": "#171717"},
                "900": {"$type": "color", "$value": "#0d0d0d"},
                "990": {"$type": "color", "$value": "#010101"},
            },
            "semantic": {
                "light": {k: {"$type": "color", "$value": v} for k, v in light.items()},
                "dark": {k: {"$type": "color", "$value": v} for k, v in dark.items()},
            },
            "monetDynamic": {
                "note": "Map Android 12+ Material You Wallpaper Palette (system_accent1_600 / system_accent1_200) onto primaryAction when user enables Color Palette theming.",
                "fallbackLight": light["primaryAction"],
                "fallbackDark": dark["primaryAction"],
            },
            "dexElevation": {
                "windowShadow": {"$type": "shadow", "$value": "0 16px 48px rgba(0, 0, 0, 0.22)"},
                "popoverShadow": {"$type": "shadow", "$value": "0 10px 30px rgba(0, 0, 0, 0.14)"},
            },
        },
    }
    with open(os.path.join(RES_DIR, "tokens.dtcg.json"), "w", encoding="utf-8") as f:
        json.dump(dtcg, f, indent=2)
        f.write("\n")

    print("Generated all multi-platform token resources in", RES_DIR)


if __name__ == "__main__":
    main()
