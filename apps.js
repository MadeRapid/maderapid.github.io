// The catalogue. Add an app = add one object here.
// Leave a URL "" until it exists: the page hides that button (download shows "Coming soon").

const SITE = {
  // Your Ko-fi or Buy Me a Coffee page, e.g. "https://ko-fi.com/<name>". Empty hides the button.
  support: "",
};

const APPS = [
  {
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
      "Dark and light theme, lives in the tray",
    ],
    platform: "Windows 10/11",
    version: "0.6.1",
    size: "20 MB",
    download: "", // e.g. https://github.com/rmuqsith/hush/releases/latest
    source: "",
    screenshots: [], // e.g. ["img/hush-1.png", "img/hush-2.png"]
  },
  {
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
    version: "0.3.1",
    size: "18 MB",
    download: "",
    source: "",
    screenshots: [],
  },
];
