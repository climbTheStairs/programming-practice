/* date: 2025-08-17 */
/* TODO: try impl O(n) sliding window soln */
#include <string.h>
#define MAX(x, y) ((x) > (y) ? (x) : (y))
int recur(char *s, int n, int k)
{
	int i, beg = 0, max = 0, map[26] = {0};
	for (i = 0; i < n; i++)
		map[s[i]-'a']++;
	for (i = 0; i < n; i++) {
		if (map[s[i]-'a'] < k) {
			max = MAX(max, recur(s+beg, i-beg, k));
			beg = i+1;
		}
	}
	if (beg)
		return MAX(max, recur(s+beg, i-beg, k));
	return n;
}
int longestSubstring(char *s, int k)
{
	return recur(s, strlen(s), k);
}
