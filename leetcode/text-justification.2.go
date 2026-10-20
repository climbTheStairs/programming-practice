// date: 2024-08-05
package main

import "strings"

func fullJustify(words []string, maxWidth int) []string {
	res := []string{}
	aLine := []string{}
	width := 0
	for _, w := range words {
		if width + len(aLine) + len(w) > maxWidth {
			sLine := aLine[0]
			totalSpaces := maxWidth - width
			if len(aLine) == 1 {
				sLine += strings.Repeat(" ", totalSpaces)
			} else {
				spaceWidth   := totalSpaces / (len(aLine) - 1)
				nSpacesExtra := totalSpaces % (len(aLine) - 1)
				for i := 1; i < len(aLine); i++ {
					sLine += strings.Repeat(" ", spaceWidth)
					if i <= nSpacesExtra {
						sLine += " "
					}
					sLine += aLine[i]
				}
			}
			res = append(res, sLine)
			aLine = aLine[:0]
			width = 0
		}
		aLine = append(aLine, w)
		width += len(w)
	}
	sLine := strings.Join(aLine, " ")
	sLine += strings.Repeat(" ", maxWidth - len(sLine))
	return append(res, sLine)
}
