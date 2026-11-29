/**
 * Tailwind CSS Preset for Samsung One UI (6 / 7 / 8 / 8.5)
 * Pair with skills/samsung-oneui-tokens/assets/oneui-tokens.css
 */
module.exports = {
  theme: {
    extend: {
      fontFamily: {
        sans: ['var(--oui-font-sans)'],
        display: ['var(--oui-font-display)'],
      },
      colors: {
        oui: {
          bg: 'var(--oui-bg)',
          'bg-alt': 'var(--oui-bg-alt)',
          surface: 'var(--oui-surface)',
          elevated: 'var(--oui-surface-elevated)',
          nested: 'var(--oui-surface-nested)',
          pressed: 'var(--oui-surface-pressed)',
          primary: 'var(--oui-primary)',
          action: 'var(--oui-primary-action)',
          'primary-tint': 'var(--oui-primary-tint)',
          'text-primary': 'var(--oui-text-primary)',
          'text-secondary': 'var(--oui-text-secondary)',
          divider: 'var(--oui-divider)',
          danger: 'var(--oui-danger)',
          success: 'var(--oui-success)',
          warning: 'var(--oui-warning)',
          glass: 'var(--oui-glass-bg)',
        },
      },
      borderRadius: {
        'oui-card': 'var(--oui-radius-card)',
        'oui-dialog': 'var(--oui-radius-dialog)',
        'oui-medium': 'var(--oui-radius-medium)',
        'oui-small': 'var(--oui-radius-small)',
        'oui-pill': 'var(--oui-radius-pill)',
      },
      spacing: {
        'oui-gutter': 'var(--oui-gutter)',
        'oui-card-x': 'var(--oui-card-padding-x)',
        'oui-card-y': 'var(--oui-card-padding-y)',
        'oui-touch': 'var(--oui-touch-min)',
      },
      transitionTimingFunction: {
        'oui-spring': 'var(--oui-spring)',
        'oui-bounce': 'var(--oui-spring-bounce)',
      },
      boxShadow: {
        'oui-card': 'var(--oui-shadow-card)',
        'oui-floating': 'var(--oui-shadow-floating)',
        'oui-dialog': 'var(--oui-shadow-dialog)',
      },
    },
  },
};
