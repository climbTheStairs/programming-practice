// date: 2024-08-06
package main

import "strings"

func fullJustify(words []string, maxWidth int) []string {
	res := []string{}
	iLineBeg := 0
	width := 0
	for i := 0; i < len(words); i++ {
		if width + (i-iLineBeg) + len(words[i]) > maxWidth {
			line := words[iLineBeg]
			totalSpaces := maxWidth - width
			if i-iLineBeg == 1 {
				line += strings.Repeat(" ", totalSpaces)
			} else {
				spaceWidth   := totalSpaces / (i - iLineBeg - 1)
				nSpacesExtra := totalSpaces % (i - iLineBeg - 1)
				for j := 1; j < i-iLineBeg; j++ {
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
