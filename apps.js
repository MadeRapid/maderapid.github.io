// The catalogue. Add a product = add one object to APPS.
// Categories: "desktop" (Olive LCD style), "games", "web", "plugins". Empty categories stay hidden.
// Leave a URL "" until it exists: the page hides that button (download shows "Coming soon").
// Downloads are releases of this repo, tagged <slug>-v<version> with the exe attached.
// On a new app release: update version, size and download together.

const SITE = {
  tagline: "A collection of small experiments I build and use myself.",
  // Your Ko-fi or Buy Me a Coffee page, e.g. "https://ko-fi.com/<name>". Empty hides the button.
  support: "https://ko-fi.com/maderapid",
  // Public Web3Forms access key for the Feedback dialog. Empty hides the button.
  feedbackKey: "b9ee87bf-460f-4464-9c5f-f0ec1b561203",
  github: "https://github.com/MadeRapid",
};

const SECTIONS = [
  {
    id: "desktop",
    title: "Desktop Tools",
    kicker: "WINDOWS 10/11 · SINGLE-EXE · OFFLINE · NO TELEMETRY",
    blurb: "Small, offline utilities built to stay out of the way. No installer, no account, nothing sent out.",
  },
  { id: "games", title: "Games", kicker: "INTERACTIVE WORLDS", blurb: "" },
  { id: "plugins", title: "Unreal Plugins", kicker: "UNREAL ENGINE · SOURCE INCLUDED", blurb: "" },
  { id: "web", title: "Web Apps", kicker: "BROWSER & SELF-HOSTED", blurb: "" },
];

const APPS = [
  {
    category: "desktop",
    code: "MR-01",
    slug: "hush",
    name: "Hush",
    icon: "img/hush.png",
    tagline: "Turns your music down while another app makes sound, then brings it back.",
    description:
      "Game dialogue, a Discord call or a video lowers Spotify (or any background app) automatically. " +
      "You rank apps in two columns, Triggers and Background, and each app lowers every app below it.",
    features: [
      "Lower or fade-pause background apps",
      "Priority chain: Discord can lower your game, your game lowers your music",
      "Optional microphone trigger: talking lowers everything below it",
      "Who's playing window shows which app makes sound now",
      "Lives in the tray, offline, no installer",
    ],
    platform: "Windows 10/11",
    version: "0.9.2",
    size: "< 1 MB",
    download: "https://github.com/maderapid/maderapid.github.io/releases/download/hush-v0.9.2/Hush.exe",
    source: "",
    screenshots: [], // e.g. ["img/hush-1.png", "img/hush-2.png"]
  },
  {
    category: "desktop",
    code: "MR-02",
    slug: "whos-there",
    name: "Who's There",
    icon: "img/whos-there.png",
    tagline: "See which apps use your microphone, camera, location and network.",
    description:
      "A privacy monitor for Windows. It lists every app that used a privacy capability, what talks to the " +
      "network, what starts with Windows, and which programs look unusual. It alerts you when the mic or camera turns on.",
    features: [
      "Privacy: mic, camera, location and screen capture history, in-use apps on top",
      "Processes with filters: hide Windows, only network apps, only apps with hints",
      "Network: per-process connections and a live download/upload graph",
      "Startup: Run keys, Startup folders, tasks and services, plus how long your last sign-in took",
      "Tray alert when the mic or camera starts",
    ],
    platform: "Windows 10/11",
    version: "0.5.2",
    size: "1.1 MB",
    download: "https://github.com/maderapid/maderapid.github.io/releases/download/whos-there-v0.5.2/WhosThere.exe",
    source: "",
    screenshots: [],
  },
  {
    category: "desktop",
    code: "MR-03",
    slug: "sweep",
    name: "Sweep",
    icon: "img/sweep.png",
    tagline: "Sunburst disk map, large and rarely used files, duplicates, and system junk.",
    description:
      "A small, offline disk cleaner for Windows. Inspect what fills each drive, review large or untouched files, " +
      "find exact SHA-256 duplicates, clear temp and shader caches, and run app uninstallers. Every delete asks first.",
    features: [
      "Disk map: interactive sunburst of what fills each drive",
      "Large and rarely used files, sent safely to the Recycle Bin",
      "Exact duplicate finder (size, 64 KB head, SHA-256) that preserves last-access dates",
      "System junk: temp, browser caches, crash dumps, GPU shader caches, Recycle Bin",
      "Uninstaller list with size and install date; runs without admin unless cleaning Windows temp",
    ],
    platform: "Windows 10/11",
    version: "0.2.1",
    size: "< 1 MB",
    download: "https://github.com/maderapid/maderapid.github.io/releases/download/sweep-v0.2.1/Sweep.exe",
    source: "",
    screenshots: [],
  },
];
