<?php

declare(strict_types=1);

namespace QuranText;

/** One record of data/word-index.json: a shared number and what it is. */
final class IndexedWord
{
    public function __construct(public readonly array $raw, private readonly ?WordIndex $index = null)
    {
    }

    public function number(): int { return $this->raw['number']; }
    public function surah(): int { return $this->raw['surah']; }
    public function index(): int { return $this->raw['index']; }
    public function key(): string { return $this->raw['key']; }
    public function rasm_uthmani(): string { return $this->raw['rasm_uthmani']; }
    public function plain(): string { return $this->raw['plain']; }
    public function rasm(): string { return $this->raw['rasm']; }
    public function pointed(): string { return $this->raw['pointed']; }
    public function status(): string { return $this->raw['status']; }
    /** {surah, ayah, position} in the Kūfī count, or null where Ḥafṣ lacks the word. */
    public function hafs(): ?array { return $this->raw['hafs']; }
    /** Whether the muṣḥafs do not all spell it alike, vowelling included. */
    public function differs(): bool { return ($this->raw['differs'] ?? false) || isset($this->raw['groups']); }

    /** The printed word in each attached muṣḥaf that reads it. @return array<string,Word> */
    private function printed(): array
    {
        $words = array_map(fn (Mushaf $m) => $m->wordByNumber($this->number()), $this->index?->attached() ?? []);
        return array_filter($words, fn ($w) => $w !== null);
    }

    /** Āyah number in each attached muṣḥaf; 0 for the unnumbered basmalah. @return array<string,int> */
    public function ayah(): array
    {
        return $this->raw['ayah'] ?? array_map(fn (Word $w) => $w->ayah()?->number ?? 0, $this->printed());
    }

    /** The spelling in each attached muṣḥaf; absent where it does not read the word. @return array<string,string> */
    public function forms(): array
    {
        return $this->raw['forms'] ?? array_map(fn (Word $w) => $w->text(), $this->printed());
    }

    /** The distinct spellings of the attached muṣḥafs, each with who uses it; empty where they are all alike. */
    public function groups(): array
    {
        if (isset($this->raw['forms'])) {
            return $this->raw['groups'] ?? [];
        }
        $by = [];
        foreach ($this->forms() as $k => $t) {
            $by[$t][] = $k;
        }
        return count($by) < 2 ? [] : array_map(fn ($t, $ks) => ['text' => $t, 'riwayahs' => $ks], array_keys($by), $by);
    }

    /** @return string[] */
    public function missing(): array { return $this->raw['missing'] ?? []; }
    /** @return string[] */
    public function writtenJoined(): array { return $this->raw['written_joined'] ?? []; }

    /**
     * How one riwāyah spells it; null where it does not read the word.
     * The spelling is in the muṣḥaf's own file: WordIndex::attach() it first.
     */
    public function form(string $riwayah): ?string
    {
        if (isset($this->raw['forms'])) {
            return $this->raw['forms'][$riwayah] ?? null;
        }
        if (in_array($riwayah, $this->missing(), true)) {
            return null;
        }
        $m = $this->index?->attached()[$riwayah] ?? null;
        if ($m === null) {
            throw new \LogicException("\"$riwayah\" is not attached: WordIndex::attach(Mushaf::load('data/mushaf/$riwayah.json'))");
        }
        return $m->wordByNumber($this->number())?->text();
    }
}
