import 'package:flutter/material.dart';

class OneUITokens {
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
        scaffoldBackgroundColor: const Color(0xFFF6F6F6),
        cardColor: const Color(0xFFFCFCFC),
        dividerColor: const Color(0xFFE6E6E6),
        colorScheme: const ColorScheme.light(
          primary: Color(0xFF0072DE),
          surface: Color(0xFFFCFCFC),
          onSurface: Color(0xFF010101),
          error: Color(0xFFCC332B),
        ),
      );

  static ThemeData dark() => ThemeData(
        useMaterial3: true,
        brightness: Brightness.dark,
        scaffoldBackgroundColor: const Color(0xFF010101),
        cardColor: const Color(0xFF171717),
        dividerColor: const Color(0xFF2C2C2C),
        colorScheme: const ColorScheme.dark(
          primary: Color(0xFF3E91FF),
          surface: Color(0xFF171717),
          onSurface: Color(0xFFFAFAFA),
          error: Color(0xFFE65B52),
        ),
      );
}
