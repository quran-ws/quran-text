<?php

declare(strict_types=1);

namespace QuranText;

/** A run of a word drawn one way; $color null is the default ink. */
final class Segment
{
    /** @param string[] $types the ḍabṭ types on the run */
    public function __construct(
        public readonly string $text,
        public readonly ?string $color,
        public readonly array $types,
    ) {
    }

    /** @param Segment[] $segments */
    public static function html(array $segments): string
    {
        $out = '';
        foreach ($segments as $s) {
            $text = htmlspecialchars($s->text, ENT_NOQUOTES, 'UTF-8');
            $out .= $s->color === null ? $text : "<span style=\"color:{$s->color}\">$text</span>";
        }
        return $out;
    }
}
