# Draft: extension of A038372 (not submitted)

Sequence: a(n) = size of the largest subset of {1..n} in which no element divides two other elements
(Erdős problem #1062).

## New terms
a(69)..a(1000):
46, 47, 48, 48, 49, 50, 50, 51, 52, 52, 53, 54, 55, 56, 57, 57, 58, 59, 59, 60, 61, 61, 62, 63, 63, 64, 65, 65, 66,
67, 67, 68, 69, 69, 70, 71, 71, 72, 73, 73, 74, 75, 75, 76, 77, 77, 78, 79, 79, 80, 81, 81, 82, 83, 83, 84, 85, 85,
86, 86, 86, 87, 88, 88, 89, 90, 91, 92, 93, 93, 94, 95, 95, 96, 97, 97, 98, 99, 99, 100, 101, 101, 102, 103, 103, 104, 105,
105, 106, 107, 107, 107, 108, 109, 110, 111, 111, 112, 113, 113, 114, 115, 115, 116, 117, 117, 118, 119, 119, 120, 121, 121, 122, 123, 123, 124,
125, 125, 126, 127, 128, 129, 130, 130, 131, 132, 132, 133, 134, 134, 135, 136, 136, 137, 138, 138, 139, 140, 140, 141, 142, 142, 143, 144, 144,
145, 146, 146, 147, 148, 148, 149, 150, 150, 151, 151, 151, 152, 153, 153, 154, 155, 155, 156, 157, 157, 158, 159, 159, 160, 161, 161, 162, 163,
163, 164, 165, 165, 166, 167, 167, 168, 169, 169, 170, 171, 171, 172, 173, 173, 174, 175, 175, 176, 177, 177, 178, 179, 179, 180, 181, 181, 182,
183, 183, 184, 185, 185, 186, 187, 187, 188, 189, 189, 190, 191, 191, 192, 193, 193, 194, 195, 195, 196, 197, 197, 198, 199, 200, 201, 202, 202,
203, 204, 204, 205, 206, 206, 207, 208, 208, 209, 210, 210, 211, 212, 212, 213, 214, 214, 215, 216, 216, 217, 218, 218, 219, 220, 220, 221, 222,
222, 223, 224, 224, 225, 226, 226, 227, 228, 228, 229, 230, 230, 231, 232, 232, 233, 234, 234, 235, 236, 237, 237, 238, 238, 239, 240, 240, 241,
242, 242, 243, 244, 244, 245, 246, 246, 247, 248, 248, 249, 250, 250, 251, 252, 252, 253, 254, 255, 256, 257, 257, 258, 259, 259, 260, 261, 261,
262, 263, 263, 264, 265, 265, 266, 267, 267, 268, 269, 269, 270, 271, 271, 272, 273, 274, 275, 276, 276, 277, 278, 278, 279, 280, 280, 281, 281,
281, 282, 283, 283, 284, 285, 285, 286, 287, 287, 288, 289, 289, 290, 291, 291, 292, 293, 293, 294, 295, 295, 296, 297, 297, 298, 299, 299, 300,
301, 301, 301, 302, 302, 303, 304, 304, 305, 306, 306, 307, 308, 309, 310, 311, 311, 312, 313, 313, 314, 315, 315, 316, 317, 317, 318, 319, 319,
320, 321, 321, 322, 323, 323, 324, 325, 325, 326, 327, 327, 328, 329, 329, 330, 331, 331, 332, 333, 333, 334, 335, 335, 336, 337, 337, 338, 339,
339, 340, 341, 341, 342, 343, 343, 344, 345, 346, 347, 348, 348, 349, 350, 350, 351, 352, 352, 353, 354, 354, 355, 356, 356, 357, 358, 358, 359,
360, 360, 361, 362, 362, 363, 364, 364, 365, 366, 366, 366, 367, 367, 368, 369, 369, 370, 371, 371, 372, 373, 373, 374, 375, 375, 376, 377, 377,
378, 379, 379, 380, 381, 382, 383, 384, 384, 385, 386, 386, 387, 388, 388, 389, 390, 390, 391, 392, 392, 393, 394, 394, 395, 396, 396, 397, 398,
398, 399, 400, 401, 402, 403, 403, 404, 405, 405, 406, 407, 407, 408, 409, 409, 410, 410, 410, 411, 412, 412, 413, 414, 414, 415, 416, 416, 417,
418, 419, 420, 421, 421, 422, 423, 423, 424, 425, 425, 426, 427, 427, 428, 429, 429, 430, 431, 431, 431, 432, 432, 433, 434, 434, 435, 436, 436,
437, 438, 438, 439, 440, 440, 441, 442, 442, 443, 444, 444, 445, 446, 446, 447, 448, 448, 449, 450, 450, 451, 452, 452, 453, 454, 455, 456, 457,
457, 458, 459, 459, 460, 461, 461, 462, 463, 463, 464, 465, 465, 466, 467, 467, 468, 469, 469, 470, 471, 471, 472, 473, 474, 475, 475, 475, 476,
477, 477, 478, 479, 479, 480, 481, 481, 482, 483, 483, 484, 485, 485, 486, 487, 487, 488, 489, 489, 490, 491, 491, 492, 493, 493, 494, 495, 495,
495, 496, 496, 497, 498, 498, 499, 500, 500, 501, 502, 502, 503, 504, 504, 505, 506, 506, 507, 508, 508, 509, 510, 510, 511, 512, 512, 513, 514,
514, 515, 516, 516, 517, 518, 518, 519, 520, 520, 521, 522, 522, 523, 524, 524, 525, 526, 527, 528, 529, 529, 530, 531, 531, 532, 533, 533, 534,
535, 535, 536, 537, 537, 538, 538, 538, 539, 540, 540, 541, 542, 542, 543, 544, 545, 546, 547, 547, 548, 549, 549, 550, 551, 551, 552, 553, 553,
554, 555, 555, 556, 557, 557, 558, 559, 559, 559, 560, 560, 561, 562, 563, 564, 565, 565, 566, 567, 567, 568, 569, 569, 570, 571, 571, 572, 573,
573, 574, 575, 575, 576, 577, 577, 578, 579, 579, 580, 581, 581, 582, 583, 583, 584, 585, 585, 586, 587, 587, 588, 589, 589, 590, 591, 591, 592,
593, 593, 594, 595, 595, 596, 597, 597, 598, 599, 600, 601, 602, 602, 603, 603, 603, 604, 605, 605, 606, 607, 607, 608, 609, 609, 610, 611, 611,
612, 613, 613, 614, 615, 615, 616, 617, 618, 619, 620, 620, 621, 622, 622, 623, 624, 624, 624, 625, 625, 626, 627, 627, 628, 629, 629, 630, 631,
631, 632, 633, 633, 634, 635, 636, 637, 638, 638, 639, 640, 640, 641, 642, 642, 643, 644, 644, 645, 646, 646, 647, 648, 648, 649, 650, 650, 651,
652, 652, 653, 654, 654, 655, 656, 656, 657, 658, 658, 659, 660, 660, 661, 662, 662, 663, 664, 664, 665, 666, 666, 667, 667, 667, 668, 669, 669,
670, 671, 672, 673

Terms a(45)..a(68) (30, 31, 32, 32, 33, 34, 34, 35, 36, 37, 38, 39, 39, 40, 41, 41, 42, 43, 43, 43, 44, 44, 45, 46)
are due to MaliciousMusic (github.com/MaliciousMusic/A038372-certificates, Sep 2026), with witnesses and DRAT
proofs; they are not yet in the OEIS. The new terms build on them (a(68) = 46 starts the chain), and we
re-derived a(60)..a(68) independently with the same method below.

## Proposed b-file
`b038372.txt`: n = 1..1000. Terms 1..44 from the current entry, 45..68 from MaliciousMusic, 69..1000 new.

## Method and verification
For each n >= 69, with v = a(n-1) + 1:
- a(n) <= a(n-1) + 1 always (delete n). Any set of size v in {1..n} must contain n.
- SAT: a set S of size v containing n with no element dividing two others gives a(n) = v. S is checked by an
  independent program written directly from the definition.
- UNSAT: CNF with one clause (not a or not b or not c) for each a and each pair b < c of multiples of a, the unit
  clause n, and a sequential counter for |S| >= v. Solved by CaDiCaL 3.1.0; the DRAT refutation is checked by
  drat-trim ("s VERIFIED"). This gives a(n) = a(n-1). (a(123), a(128): solved by kissat, same check; a(128) on GitHub Actions, CNF hash matches the local one.)
- a(129), a(132), a(138), a(141), a(144): the UNSAT instance was split into the 2^8 sub-instances fixing each of 36..43 in or out of S
  (together they cover every case); each was refuted by CaDiCaL with its own DRAT proof checked by drat-trim.
- a(69) <= 46 was also refuted without the unit clause (so without using a(68)): drat-trim "s VERIFIED".
- From a(145) on (and re-checked for every n <= 146): same fork clauses, no unit clause and no earlier term, but the
  count |S| >= v is encoded by a totalizer whose tree follows the classes m*{2^i 3^j <= n/m}, gcd(m,6) = 1, which
  partition {1..n} (src/gen_tot.py). Any tree shape gives a correct encoding; this one lets the solver learn the bound
  for each class, and every UNSAT cell up to n = 1000 is refuted in seconds, DRAT proof checked by drat-trim.
  The verdicts for n = 2..146 agree with the values above (cube runs included).
- Cross-checks for n >= 147: an exact LP branch-and-bound whose dual certificates are checked in rational arithmetic
  (n <= 218), an independent MILP (n <= 520) and the class bound below (n <= 600) give the same values.
Every witness, CNF sha256 and proof sha256 is listed at github.com/joaquimmj/erdos-oeis-cells (results/A038372.md).

## Possible comment (Joaquim to decide)
Since x -> m*x preserves divisibility, a(n) <= Sum_{m <= n, gcd(m,6)=1} g(floor(n/m)), where g(N) is the largest
subset of the 3-smooth numbers <= N with no element dividing two others. Equality holds for n <= 269 and
320 <= n <= 600 (the bound is 1 too high for 270 <= n <= 319); with 5-smooth numbers instead, equality holds for all
n <= 600. (Empirical beyond the proven inequality.)

## Suggested OEIS text
EXTENSIONS: a(45)-a(68) from MaliciousMusic, Sep 2026. a(69)-a(1000) from Joaquim Manji Jung, Nov-Dec 2026.
LINKS: Joaquim Manji Jung, Table of n, a(n) for n = 1..1000 (terms 45..68 from MaliciousMusic).
LINKS: MaliciousMusic, A038372 certificates (GitHub).
