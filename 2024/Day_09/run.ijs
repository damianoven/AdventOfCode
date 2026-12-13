NB. load data
filePath =: '~Projects/adventofcode/2024/day_09/data.txt'
data =: "."0 toJ 1!:1 (< jpath filePath)
NB. grab every other value as the block list and empty list
blks =: (I. ($data) $ 1 0) { data
NB. construct a forward and backward list
ids  =: ; blks (<@:$"0) i.#blks
NB. generate data mask
dmsk =: (# ids) {. ; data (<@:$"0) (#data) $ 1 0
NB. insert forward and backwards IDs to form compressed data
dcmp =: (# dmsk) $ _1
dcmp =: ((+/  dmsk) {.  ids) (I.  dmsk)} dcmp
dcmp =: ((+/-.dmsk) {.|.ids) (I.-.dmsk)} dcmp
NB. multiply each compressed ID by its new index and sum result
+/ dcmp *"0 i.#dcmp