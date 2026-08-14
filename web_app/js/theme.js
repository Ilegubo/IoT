const THEME_CONFIGS = {
  "dark modern": {
    name: "Dark Modern",
    isDark: true,
    tokens: {
      "--bg-color": "#0f172a",
      "--surface-color": "#1e293b",
      "--surface-variant": "#334155",
      "--text-primary": "#f8fafc",
      "--text-secondary": "#94a3b8",
      "--accent": "#818cf8",
      "--accent-text": "#0f172a",
      "--correct-bg": "#064e3b",
      "--correct-border": "#4ade80",
      "--correct-text": "#4ade80",
      "--incorrect-bg": "#7f1d1d",
      "--incorrect-border": "#f87171",
      "--incorrect-text": "#f87171",
      "--border-color": "#334155",
      "--option-bg": "#24334a",
      "--option-hover-bg": "#2e405c",
      "--prev-btn-bg": "#991b1b",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#d97706",
      "--reveal-btn-text": "#ffffff"
    }
  },
  "glassmorphism": {
    name: "Apple Liquid Glass",
    isDark: true,
    tokens: {
      "--bg-color": "#070a12",
      "--surface-color": "rgba(255, 255, 255, 0.08)",
      "--surface-variant": "rgba(255, 255, 255, 0.15)",
      "--text-primary": "#ffffff",
      "--text-secondary": "#cbd5e1",
      "--accent": "#38bdf8",
      "--accent-text": "#070a12",
      "--correct-bg": "rgba(16, 185, 129, 0.25)",
      "--correct-border": "#34d399",
      "--correct-text": "#34d399",
      "--incorrect-bg": "rgba(239, 68, 68, 0.25)",
      "--incorrect-border": "#f87171",
      "--incorrect-text": "#f87171",
      "--border-color": "rgba(255, 255, 255, 0.22)",
      "--option-bg": "rgba(255, 255, 255, 0.06)",
      "--option-hover-bg": "rgba(255, 255, 255, 0.16)",
      "--prev-btn-bg": "#dc2626",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#d97706",
      "--reveal-btn-text": "#ffffff"
    }
  },
  "solarized dark": {
    name: "Solarized Dark",
    isDark: true,
    tokens: {
      "--bg-color": "#002b36",
      "--surface-color": "#073642",
      "--surface-variant": "#094352",
      "--text-primary": "#93a1a1",
      "--text-secondary": "#586e75",
      "--accent": "#2aa198",
      "--accent-text": "#ffffff",
      "--correct-bg": "#0a3d31",
      "--correct-border": "#859900",
      "--correct-text": "#859900",
      "--incorrect-bg": "#3b1e24",
      "--incorrect-border": "#dc322f",
      "--incorrect-text": "#dc322f",
      "--border-color": "#0f4b59",
      "--option-bg": "#094352",
      "--option-hover-bg": "#0d5264",
      "--prev-btn-bg": "#dc322f",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#b58900",
      "--reveal-btn-text": "#ffffff"
    }
  },
  "solarized light": {
    name: "Solarized Light",
    isDark: false,
    tokens: {
      "--bg-color": "#fdf6e3",
      "--surface-color": "#eee8d5",
      "--surface-variant": "#e0d7c3",
      "--text-primary": "#586e75",
      "--text-secondary": "#93a1a1",
      "--accent": "#268bd2",
      "--accent-text": "#ffffff",
      "--correct-bg": "#e5eedb",
      "--correct-border": "#859900",
      "--correct-text": "#5b6900",
      "--incorrect-bg": "#f9e4e4",
      "--incorrect-border": "#dc322f",
      "--incorrect-text": "#aa1c1a",
      "--border-color": "#d5ccb6",
      "--option-bg": "#e8e1cd",
      "--option-hover-bg": "#ded5bf",
      "--prev-btn-bg": "#dc322f",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#b58900",
      "--reveal-btn-text": "#ffffff"
    }
  },
  "cursor dark": {
    name: "Cursor Dark",
    isDark: true,
    tokens: {
      "--bg-color": "#0b0d0e",
      "--surface-color": "#16191b",
      "--surface-variant": "#212629",
      "--text-primary": "#ecefe6",
      "--text-secondary": "#8c9296",
      "--accent": "#3878ff",
      "--accent-text": "#ffffff",
      "--correct-bg": "#062f22",
      "--correct-border": "#10b981",
      "--correct-text": "#34d399",
      "--incorrect-bg": "#381717",
      "--incorrect-border": "#ef4444",
      "--incorrect-text": "#f87171",
      "--border-color": "#2a3036",
      "--option-bg": "#1d2226",
      "--option-hover-bg": "#282f34",
      "--prev-btn-bg": "#ef4444",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#f59e0b",
      "--reveal-btn-text": "#ffffff"
    }
  },
  "light modern": {
    name: "Light Modern",
    isDark: false,
    tokens: {
      "--bg-color": "#f8fafc",
      "--surface-color": "#ffffff",
      "--surface-variant": "#f1f5f9",
      "--text-primary": "#0f172a",
      "--text-secondary": "#64748b",
      "--accent": "#6366f1",
      "--accent-text": "#ffffff",
      "--correct-bg": "#f0fdf4",
      "--correct-border": "#22c55e",
      "--correct-text": "#15803d",
      "--incorrect-bg": "#fef2f2",
      "--incorrect-border": "#f43f5e",
      "--incorrect-text": "#b91c1c",
      "--border-color": "#e2e8f0",
      "--option-bg": "#f8fafc",
      "--option-hover-bg": "#f1f5f9",
      "--prev-btn-bg": "#f43f5e",
      "--prev-btn-text": "#ffffff",
      "--reveal-btn-bg": "#d97706",
      "--reveal-btn-text": "#ffffff"
    }
  }
};

class ThemeManager {
  constructor(defaultTheme = "dark modern") {
    this.currentThemeKey = defaultTheme;
    this.init();
  }

  init() {
    this.applyTheme(this.currentThemeKey);
  }

  applyTheme(themeKey) {
    if (!THEME_CONFIGS[themeKey]) return;
    this.currentThemeKey = themeKey;
    const theme = THEME_CONFIGS[themeKey];
    const root = document.documentElement;

    for (const [prop, val] of Object.entries(theme.tokens)) {
      root.style.setProperty(prop, val);
    }

    if (themeKey === "glassmorphism") {
      document.body.classList.add("glassmorphism-active");
    } else {
      document.body.classList.remove("glassmorphism-active");
    }

    if (theme.isDark) {
      document.body.classList.add("dark");
      document.body.classList.remove("light");
    } else {
      document.body.classList.add("light");
      document.body.classList.remove("dark");
    }
  }
}

const themeManager = new ThemeManager("dark modern");
