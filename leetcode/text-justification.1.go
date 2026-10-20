// date: 2024-08-05
package main

import "strings"

func fullJustify(words []string, maxWidth int) []string {
	lines := make([][]string, 1)
	widths := make([]int, 1)
	for _, w := range words {
		i := len(lines) - 1
		if widths[i] + len(lines[i]) + len(w) > maxWidth {
			lines = append(lines, make([]string, 0, 1))
			widths = append(widths, 0)
			i++
		}
		lines[i] = append(lines[i], w)
		widths[i] += len(w)
	}
	nlines := len(lines)
	s := make([]string, nlines)
	for i := 0; i < len(s)-1; i++ {
		s[i] = lines[i][0]
		spaceLeft := maxWidth - widths[i]
		if len(lines[i]) == 1 {
			s[i] += strings.Repeat(" ", spaceLeft)
		} else {
			spaceWidth   := spaceLeft / (len(lines[i]) - 1)
			nSpacesExtra := spaceLeft % (len(lines[i]) - 1)
			for j := 1; j < len(lines[i]); j++ {
				s[i] += strings.Repeat(" ", spaceWidth)
				if j <= nSpacesExtra {
					s[i] += " "
				}
				s[i] += lines[i][j]
			}
		}
	}
	s[nlines-1] = strings.Join(lines[nlines-1], " ")
	s[nlines-1] += strings.Repeat(" ", maxWidth - len(s[nlines-1]))
	return s
}
