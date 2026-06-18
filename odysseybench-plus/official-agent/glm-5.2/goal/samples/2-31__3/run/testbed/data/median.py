import statistics
scores = [100, 222, 333, 250, 180, 275, 190, 220, 205, 315, 300, 270, 290, 305, 310, 240, 255, 330, 340, 360]
s = sorted(scores)
print('sorted:', s)
print('count:', len(s))
print('median:', statistics.median(s))
