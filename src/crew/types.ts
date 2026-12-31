// Pipeline (Node) va Remotion o'rtasida umumiy turlar. Bu faylga React yoki CSS import qilmang.

export type CrewStyle = "party" | "horror" | "pick" | "shadow" | "odd" | "band" | "mix" | "hero" | "levels" | "survive" | "game" | "countdown" | "sleepy" | "baby" | "dizzy" | "upside" | "sad" | "happy" | "tiny" | "giant";

export type CrewProps = {
  style: CrewStyle;
  featured: string;
  members: string[];
  bpm: number;
  seed: number;
  music: string | null;
  musicVolume: number;
  channelName: string;
  durationInFrames: number;
  /** pick/shadow formati: qaysi variant to'g'ri (0..2); odd formatida boshqacha qahramon katakchasi (0..14) */
  pickIndex: number;
  /** Ovoz effektlari (sfx/*.wav ish papkasida bo'lsa) */
  sfx?: boolean;
  /** Oxirgi N kadr: "SUBSCRIBE" chaqiruvi (durationInFrames ichida) */
  outroFrames?: number;
  /** Bayram mavzusi: "newyear" = qor yog'adi, qahramonlarda Santa qalpog'i */
  theme?: "newyear";
};

/** Har bir format necha zarbdan (beat) iborat */
export const CREW_BEATS: Record<CrewStyle, number> = { party: 17, horror: 16, pick: 14, shadow: 14, odd: 14, band: 16, mix: 16, hero: 15, levels: 19, survive: 30, game: 24, countdown: 19, sleepy: 18, baby: 18, dizzy: 18, upside: 18, sad: 18, happy: 18, tiny: 18, giant: 18 };
