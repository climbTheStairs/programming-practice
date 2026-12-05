#include <stdio.h>
#include <string.h>

int is_enough(char *ln, int n, int minlen)
{
	int i, j;
	char instr[1<<20] = {0};
	for (i = 0; i < minlen; i++)
		for (j = i; j < n; j += minlen)
			if ((instr[i] = ln[j]) != '?')
				break;
	for (i = 0; i < n; i++)
		if (ln[i] != '?' && ln[i] != instr[i % minlen])
			return 0;
	return 1;
}

int shortest(char *ln, int n)
{
	int minlen;
	for (minlen = 1; minlen < n; minlen++)
		if (is_enough(ln, n, minlen))
			return minlen;
	return n;
}

int main(void)
{
	int tot = 0;
	char ln[1<<20];
	while (fgets(ln, sizeof(ln), stdin) != NULL)
		tot += shortest(ln, strcspn(ln, "\n"));
	printf("%d\n", tot);
	return 0;
}
