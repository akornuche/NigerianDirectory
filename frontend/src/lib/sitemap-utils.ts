export function stateSlugsFromIndexableListings(
  listings: readonly { state: string }[],
): string[] {
  return Array.from(new Set(listings.map(({ state }) => state)));
}
