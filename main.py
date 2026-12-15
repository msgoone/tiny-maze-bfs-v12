import glob
file, = glob.glob('/input/*')
y = open(file.replace('in', 'out'), 'w')
for value in glob.re.findall('\n\D+', open(file).read()):
  d = value.find('\n', 1)
  value += '#' * d
  dist = {value.find("S"): 0}
  queue = list(dist)
  for node in queue:
    for nxt in node - d, node + d, node - 1, node + 1:
      if value[nxt] > '#' and nxt not in dist:
        dist[nxt] = dist[node] + 1
        queue.append(nxt)
  print(dist.get(value.find("E"), -1), file=y)