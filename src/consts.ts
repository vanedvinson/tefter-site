export const SITE = 'https://tefter.edvinkovacevic.com';
export const EMAIL = 'tefter@edvinkovacevic.com';
export const YEAR = 2026;
export const MERA_PLAY = 'https://play.google.com/store/apps/details?id=com.edvinkovacevic.mera';

export type Group = 'body' | 'mind' | 'home';
export type AppKey = 'mera' | 'melem' | 'mena' | 'tayna' | 'talas' | 'ritam' | 'tava' | 'shapa' | 'behar';

export const APPS: { group: Group; key: AppKey; color: string }[] = [
  { group: 'body', key: 'mera', color: '#435334' },
  { group: 'body', key: 'melem', color: '#2F6F7E' },
  { group: 'body', key: 'mena', color: '#A3476B' },
  { group: 'mind', key: 'tayna', color: '#3E4A7A' },
  { group: 'mind', key: 'talas', color: '#2F6E9E' },
  { group: 'mind', key: 'ritam', color: '#B5752A' },
  { group: 'home', key: 'tava', color: '#A8502F' },
  { group: 'home', key: 'shapa', color: '#7A5A3A' },
  { group: 'home', key: 'behar', color: '#4E7F45' },
];

export const GROUPS: Group[] = ['body', 'mind', 'home'];

export const LANGUAGES = [
  'English',
  'Srpski',
  'Deutsch',
  'Français',
  'Español',
  'Italiano',
  'Português (Brasil)',
];
