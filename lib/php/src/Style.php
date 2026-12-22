<?php

declare(strict_types=1);

namespace QuranText;

/**
 * How a print presents the ḍabṭ layer (data/styles/<key>.json).  The text never
 * changes; a style adds signs and colour.  Style::plain() draws nothing.
 */
final class Style
{
    // U+0652 is the silent-letter ring in these texts, not a sukūn
    private const SAKIN = "/[\u{06E1}\u{064B}\u{064C}\u{064D}\u{08F0}\u{08F1}\u{08F2}]/u";
    // a tanwīn's alif, alif maqṣūrah, a silent letter's ring, and marks on them
    private const SILENT_TAIL = "/^[\u{0627}\u{0649}\u{0652}\u{06DF}\u{0670}\u{0653}]*$/uD";

    public readonly string $key;
    public readonly string $nameAr;
    public readonly string $nameEn;
    /** True when the style draws the document's own colours. */
    public readonly bool $documentColors;
    /** @var array<string, array<string, mixed>> type => rule */
    public readonly array $rules;

    public function __construct(array $doc)
    {
        if (($doc['format'] ?? null) !== 'quran-dabt-style') {
            throw new \InvalidArgumentException('not a quran-dabt-style file');
        }
        $this->key = $doc['key'];
        $this->nameAr = $doc['name_ar'] ?? '';
        $this->nameEn = $doc['name_en'] ?? '';
        $this->documentColors = (bool) ($doc['document_colors'] ?? false);
        $this->rules = $doc['rules'] ?? [];
    }

    public static function plain(): self
    {
        return new self(['format' => 'quran-dabt-style', 'key' => 'plain']);
    }

    public static function fromJson(string|array $data): self
    {
        return new self(is_string($data) ? json_decode($data, true, 512, JSON_THROW_ON_ERROR) : $data);
    }

    public static function load(string $path): self
    {
        $json = file_get_contents($path);
        if ($json === false) {
            throw new \RuntimeException("cannot read $path");
        }
        return self::fromJson($json);
    }

    /**
     * Cut a word into segments; a sign goes after the marks of its letter.
     *
     * @param list<array{int, int, string}> $spans [start, end, type] over the word's code points
     * @param list<array{int, int, string}> $runs [start, end, colour], the document's own
     * @return Segment[]
     */
    public function segments(string $word, array $spans, array $runs = []): array
    {
        $chars = mb_str_split($word, 1, 'UTF-8');
        $n = count($chars);
        $color = array_fill(0, $n, null);
        $types = array_fill(0, $n, []);
        $inserts = [];
        foreach ($spans as [$s, $e, $t]) {
            for ($i = $s; $i < min($e, $n); $i++) {
                $types[$i][$t] = true;
            }
        }
        if ($this->documentColors) {
            foreach ($runs as [$s, $e, $c]) {
                for ($i = $s; $i < min($e, $n); $i++) {
                    $color[$i] = $c;
                }
            }
        } else {
            $wordColor = null;
            foreach ($spans as [$s, $e, $t]) {
                $rule = $this->rules[$t] ?? null;
                if ($rule === null) {
                    continue;
                }
                $wordColor ??= $rule['word_color'] ?? null;
                if (isset($rule['color'])) {
                    for ($i = $s; $i < min($e, $n); $i++) {
                        if (!isset($rule['color_chars']) || str_contains($rule['color_chars'], $chars[$i])) {
                            $color[$i] = $rule['color'];
                        }
                    }
                }
                if (isset($rule['sign'])) {
                    $k = self::signPlace($chars, $s, $e, $rule['on'] ?? null);
                    $c = $rule['sign_color'] ?? null;
                    if (preg_match(self::SILENT_TAIL, implode('', array_slice($chars, $k)))) {
                        $c = $rule['sign_color_at_word_end'] ?? $c;
                    }
                    $inserts[$k][$rule['sign']] ??= [$rule['sign'], $c];
                }
            }
            if ($wordColor !== null) {
                $color = array_map(fn ($c) => $c ?? $wordColor, $color);
            }
        }
        $runsOut = [];
        $push = function (string $text, ?string $c, array $ty) use (&$runsOut): void {
            $last = count($runsOut) - 1;
            if ($last >= 0 && $runsOut[$last][1] === $c && $runsOut[$last][2] === $ty) {
                $runsOut[$last][0] .= $text;
            } else {
                $runsOut[] = [$text, $c, $ty];
            }
        };
        foreach ($chars as $i => $ch) {
            $ty = array_keys($types[$i]);
            sort($ty);
            $push($ch, $color[$i], $ty);
            foreach ($inserts[$i + 1] ?? [] as [$sign, $c]) {
                $push($sign, $c ?? $color[$i], $ty);
            }
        }
        return array_map(fn ($r) => new Segment(...$r), $runsOut);
    }

    /**
     * Where a sign goes: after every mark of its letter; with $on = "sakin", the letter
     * in or just before the span that carries a sukūn or tanwīn.
     *
     * @param string[] $chars
     */
    private static function signPlace(array $chars, int $start, int $end, ?string $on): int
    {
        $n = count($chars);
        $clusterEnd = function (int $i) use ($chars, $n): int {
            while ($i < $n && preg_match('/^\p{M}$/u', $chars[$i])) {
                $i++;
            }
            return $i;
        };
        if ($on === 'sakin') {
            $best = null;
            for ($i = 0; $i < $n && $i < $end; $i = $j) {
                $j = $clusterEnd($i + 1);
                if ($j > $start - 1 && preg_match(self::SAKIN, implode('', array_slice($chars, $i + 1, $j - $i - 1)))) {
                    $best = $j;
                }
            }
            if ($best !== null) {
                return $best;
            }
        }
        return $clusterEnd(min($end, $n));
    }

    public function __toString(): string
    {
        return $this->key;
    }
}
