/* date: 2024-07-10 */
#include <stdio.h>
#include <string.h>

char *add(char *s, char c, int n)
{
	int tmp = n, ndigits = 1;
	*s++ = c;
	if (n == 1)
		return s;
	while (tmp /= 10)
		ndigits++;
	s += ndigits - 1;
	do
		*s-- = '0' + n % 10;
	while (n /= 10);
	return s + ndigits + 1;
}

int compress(char *s, int n)
{
	char curr = *s, *wp = s;
	int i, ncurr = 1;
	for (i = 1; i < n; i++) {
		if (s[i] == curr) {
			ncurr++;
		} else {
			wp = add(wp, curr, ncurr);
			curr = s[i], ncurr = 1;
		}
	}
	wp = add(wp, curr, ncurr);
	return wp - s;
}

int main(int argc, char **argv)
{
	argc = compress(argv[1], strlen(argv[1]));
	puts(argv[1]);
	return argc;
}
