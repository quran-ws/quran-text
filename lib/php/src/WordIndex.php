<?php

declare(strict_types=1);

namespace QuranText;

/** data/word-index.json: the numbering shared by all the muṣḥafs. attach() the muṣḥafs whose spellings to compare. */
final class WordIndex implements \Countable, \IteratorAggregate
{
    /** @var string[] */
    public readonly array $mushafs;
    public readonly int $total;
    private readonly array $words;
    /** @var array<string,Mushaf> */
    private array $attached = [];
    private ?array $byHafs = null;
    private ?array $byPlain = null;

    public function __construct(array $doc)
    {
        if (($doc['format'] ?? null) !== 'quran-word-index') {
            throw new \InvalidArgumentException('not a quran-word-index file');
        }
        $this->mushafs = $doc['mushafs'];
        $this->total = $doc['total'];
        $this->words = $doc['words'];
    }

    public static function load(string $path): self
    {
        return self::fromJson(file_get_contents($path));
    }

    public static function fromJson(string|array $data): self
    {
        return new self(is_string($data) ? json_decode($data, true, 512, JSON_THROW_ON_ERROR) : $data);
    }

    /** Give the index the muṣḥafs whose spellings and āyāt it should answer for. */
    public function attach(Mushaf ...$mushafs): self
    {
        foreach ($mushafs as $m) {
            if (!in_array($m->key, $this->mushafs, true)) {
                throw new \InvalidArgumentException("\"{$m->key}\" is not in this index");
            }
            $this->attached[$m->key] = $m;
        }
        return $this;
    }

    /** @return array<string,Mushaf> */
    public function attached(): array
    {
        return $this->attached;
    }

    public function word(int $number): IndexedWord
    {
        if ($number < 1 || $number > $this->total) {
            throw new \OutOfRangeException("number $number: the numbering is 1 … {$this->total}");
        }
        return new IndexedWord($this->words[$number - 1], $this);
    }

    /** By Ḥafṣ coordinates: sūrah, āyah in the Kūfī count, 1-based word. */
    public function find(int $surah, int $ayah, int $index): ?IndexedWord
    {
        if ($this->byHafs === null) {
            $this->byHafs = [];
            foreach ($this->words as $r) {
                if ($h = $r['hafs']) {
                    $this->byHafs["{$h['surah']}:{$h['ayah']}:{$h['position']}"] ??= $r;
                }
            }
        }
        $r = $this->byHafs["$surah:$ayah:$index"] ?? null;
        return $r ? new IndexedWord($r, $this) : null;
    }

    /** Every number whose folded spelling equals $text, folded. @return IndexedWord[] */
    public function search(string $text): array
    {
        if ($this->byPlain === null) {
            $this->byPlain = [];
            foreach ($this->words as $r) {
                $this->byPlain[Text::fold($r['rasm_uthmani'])][] = $r;
            }
        }
        return array_map(fn ($r) => new IndexedWord($r, $this), $this->byPlain[Text::fold($text)] ?? []);
    }

    /**
     * Every number whose spellings differ in any way, vowelling and pointing included.
     * This is not the set in data/differences.json. That file is chosen by status
     * (rasm_variant, alif_variant, word_boundary, partial), and a few of its words
     * are spelt alike wherever they are read, so they are not here: filter the whole
     * index on status for that set.
     * @return IndexedWord[]
     */
    public function differing(): array
    {
        $out = [];
        foreach ($this->words as $r) {
            if (!empty($r['differs']) || isset($r['groups'])) {
                $out[] = new IndexedWord($r, $this);
            }
        }
        return $out;
    }

    public function count(): int
    {
        return $this->total;
    }

    public function getIterator(): \Generator
    {
        foreach ($this->words as $r) {
            yield new IndexedWord($r, $this);
        }
    }
}
