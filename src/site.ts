// Site-wide facts used by the footer and the About/Copyright/Privacy pages.
// Values marked TODO need confirming before the site goes public; in local
// preview they show highlighted so they're easy to spot.
export const SITE = {
  name: 'Machinegun Magazine',
  motto: 'We love all things tattoo.',
  originalPublisher: 'Eikon Device Inc.',
  originalPublisherUrl: 'https://www.eikondevice.com',
  years: '2001–2007',
  // Flip to true once Eikon Device Inc. approves republication.
  permissionGranted: false,
  // Who runs this archive, and how readers reach them.
  sitePublisher: 'Wingspan Design',
  contactEmail: 'machinegun@wingspan-design.ca',
};

export const isTodo = (v: string) => v.startsWith('TODO');
