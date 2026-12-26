export interface Project {
  name: string;
  url: string;
  description: string;
  /** Extra small-print shown under the description, e.g. a fan-project disclaimer. */
  note?: string;
  image: string;
  imageAlt: string;
  logo?: string;
  tags: string[];
}

/** Projects shown as cards, in display order. Add new ones here. */
export const PROJECTS: Project[] = [
  {
    name: 'SkirmishLab',
    url: 'https://skirmishlab.duskwood.design',
    description:
      "A browser-based 3D tabletop skirmish simulator for One Page Rules' Grimdark Future: Firefight. Two players share an invite code and play head-to-head, peer to peer, on low-poly battlefields.",
    note: 'An unofficial fan project, not affiliated with or endorsed by One Page Rules.',
    image: 'assets/projects/skirmishlab-hero.jpg',
    imageAlt:
      'Low-poly miniatures exchanging fire across a ruined battlefield in SkirmishLab',
    logo: 'assets/projects/skirmishlab-logo.svg',
    tags: [
      'TypeScript',
      'Three.js',
      'WebRTC',
      'Node.js',
      'WebSockets',
      'Vite',
      'Vitest',
      'Azure',
    ],
  },
  {
    name: 'Low-Poly Art Pipeline',
    url: 'https://github.com/devianweb/lowpoly-art-pipeline',
    description:
      'An agent-driven Blender pipeline for building procedural low-poly, vertex-coloured 3D props and video-referenced character animations in Python, with automated render sheets, silhouette checks, and glTF export.',
    note: 'Open source (MIT) — works with Claude Code, Antigravity, Cursor, and other coding agents.',
    image: 'assets/projects/lowpoly-art-pipeline-hero.jpg',
    imageAlt:
      'Flat-shaded low-poly vertex-coloured 3D game props arranged on a dark studio grid',
    logo: 'assets/projects/lowpoly-art-pipeline-logo.svg',
    tags: [
      'Python',
      'Blender',
      'bmesh',
      'glTF',
      'AI Agents',
      'Godot',
      'FFmpeg',
    ],
  },
];
