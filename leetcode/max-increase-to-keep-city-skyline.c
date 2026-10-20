/* date: 2025-08-03 */
/* prog dur: 20: */
#define MIN(x, y) ((x)<(y) ? (x) : (y))
int
maxIncreaseKeepingSkyline(int **grid, int n, int *_)
{
	int r, c, tot = 0, maxinr[50] = {0}, maxinc[50] = {0};
	for (r = 0; r < n; r++) {
		for (c = 0; c < n; c++) {
			if (grid[r][c] > maxinr[r])
				maxinr[r] = grid[r][c];
			if (grid[r][c] > maxinc[c])
				maxinc[c] = grid[r][c];
		}
	}
	for (r = 0; r < n; r++)
		for (c = 0; c < n; c++)
			tot += MIN(maxinr[r], maxinc[c]) - grid[r][c];
	return tot;
}
