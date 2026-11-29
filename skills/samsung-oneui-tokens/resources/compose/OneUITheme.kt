package com.oneui.tokens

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
