/* date: 2024-08-06 */
/* C rewrite of text-justification.2.go */
/* this was in ~/trash, */
/* idk how useful this is, cant be botherd to look */
#include <string.h>

char **
fullJustify(char **words, int nwords, int maxwidth, int *returnsize)
{
	char **res = NULL, *line;
	int i, linebeg = 0, width = 0, spacewidth, nspacesextra;
	*returnsize = 0;
	for (i = 0; i < nwords; i++) {
		if (width + (i-linebeg) + strlen(words[i]) > maxwidth) {
			line = memset(malloc(maxwidth + 1), ' ', maxwidth);
			line[maxwidth] = '\0';
			line = memcpy(line, words[linebeg], strlen(words[linebg]));
			totspace = maxwidth - width;
			if (i-linebeg == 1) {
				memcpy(line+strlen(words[linebeg]), ' ', totspace);
			} else {
				spacewidth   = totspace / (i - linebeg - 1)
				nspacesextra = totspace % (i - linebeg - 1)
				for (j = 1; j < i-linebeg; j++) {
					memcpy(line, ' ', spacewidth)
					line += strings.Repeat(" ", spaceWidth)
					if j <= nSpacesExtra {
						line += " "
					}
					line += words[iLineBeg+j]
				}
			}
			res = append(res, line)
			iLineBeg = i
			width = 0
		}
		width += len(words[i])
	}
	line := strings.Join(words[iLineBeg:], " ")
	line += strings.Repeat(" ", maxWidth - len(line))
	return append(res, line)
}
