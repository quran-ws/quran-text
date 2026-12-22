<?php

declare(strict_types=1);

// Run from lib/php:  php tests/run.php
spl_autoload_register(function (string $class): void {
    if (str_starts_with($class, 'QuranText\\')) {
        require __DIR__ . '/../src/' . substr($class, 10) . '.php';
    }
});

use QuranText\AyahMap;
use QuranText\Mushaf;
use QuranText\Style;
use QuranText\Text;
use QuranText\WordIndex;

$out = __DIR__ . '/../../../data/';
$failures = 0;
function check(string $what, mixed $actual, mixed $expected): void
{
    global $failures;
    if ($actual !== $expected) {
        $failures++;
        fwrite(STDERR, "FAIL $what: got " . var_export($actual, true) . ", expected " . var_export($expected, true) . "\n");
    }
}

$hafs = Mushaf::load($out . 'mushaf/hafs.json');
$warsh = Mushaf::load($out . 'mushaf/warsh.json');
$bazzi = Mushaf::load($out . 'mushaf/bazzi.json');

$a = $hafs->ayah(2, 255);
check('key', $a->key(), '2:255');
check('length', count($a), 50);
check('page', $a->page()->number, 42);
check('juz', $a->juz()->number, 3);
check('line', $a->line()->number, 8);
check('text', str_starts_with($a->text(), 'ٱللَّهُ لَآ إِلَٰهَ'), true);
check('marker', str_ends_with($a->render(ayahMarks: true), ' ۝٢٥٥'), true);
check('waqf on', str_contains($a->render(marks: true), 'ۚ'), true);
check('waqf kinds', str_contains($a->render(marks: ['waqf']), 'ۚ'), true);
check('waqf off', str_contains($a->render(), 'ۚ'), false);
check('next', $a->next()->key(), '2:256');
check('next surah', $hafs->ayah(2, 286)->next()->key(), '3:1');
check('previous', $hafs->ayah(1, 1)->previous(), null);
try { $hafs->ayah(2, 287); check('range', false, true); } catch (OutOfRangeException) {}

$s = $hafs->surah(112);
check('surah ayahs', count($s->ayahs()), 4);
check('surah markers', substr_count($s->render(ayahMarks: true), '۝'), 4);
check('basmalah hafs', $s->basmalah(), null);
$p = $hafs->page(3);
check('lines', count($p->lines()), 15);
check('page first ayah', $p->ayahs()[0]->key(), '2:6');
check('page last ayah', $p->lastAyah()->key(), '2:16');
check('render lines', count(explode("\n", $p->render(lines: true))), 15);
check('line 1', $p->line(1)->text(), $p->lines()[0]->text());
check('juz 30', $hafs->juz(30)->firstAyah()->key(), '78:1');
$pages = $hafs->juz(30)->pages();
check('juz pages', end($pages)->number, 604);
check('surah 2 last page', $hafs->surah(2)->lastPage()->number, 49);
check('line 1:3', array_map(fn ($x) => $x->key(), $hafs->line(1, 3)->ayahs()), ['1:3', '1:4']);

$w = $hafs->word(1, 4, 1);
check('word', [$w->text(), $w->number(), $w->rasm_imlai(), $w->index()], ['مَٰلِكِ', 11, 'مالك', 1]);
check('sajdat', array_map(fn ($x) => $x->key(), array_slice($hafs->sajdat(), 0, 2)), ['7:206', '13:15']);
check('sajdat count', count($hafs->sajdat()), 15);
check('has sajdah', $hafs->ayah(7, 206)->hasSajdah(), true);
check('division count', count($hafs->divisionMarks()), 199);
check('division render', $hafs->divisionMarks()[0]->render(), '۞ إِنَّ');
check('numberAt', $hafs->numberAt(73948), 73950);
check('numberLast', $hafs->wordAt(73948)->numberLast(), 73951);
check('missing', $hafs->wordByNumber(25685), null);
check('joined', $hafs->wordByNumber(73951)->text(), 'وَأَلَّوِ');
check('by number', $hafs->wordByNumber(11)->text(), 'مَٰلِكِ');

check('warsh counted', $warsh->basmalahCounted, false);
check('warsh basmalah', count($warsh->surah(1)->basmalah()), 4);
check('warsh word 0', $warsh->wordAt(0)->ayah(), null);
check('warsh ayahAt 3', $warsh->ayahAt(3), null);
check('warsh 1:1', count($warsh->ayah(1, 1)), 4);
check('warsh ayahs', count($warsh->surah(1)->ayahs()), 7);
check('warsh marker', str_ends_with($warsh->ayah(2, 253)->render(ayahMarks: true), '۝٢٥٣'), true);
try { $bazzi->juz(1); check('bazzi juz', false, true); } catch (LogicException $e) { check('bazzi msg', str_contains($e->getMessage(), 'no juz layer'), true); }
check('bazzi juzAt', $bazzi->wordAt(5)->juz(), null);
check('bazzi has', $bazzi->has('juz'), false);
check('bazzi rasm_imlai', $bazzi->wordAt(5)->rasm_imlai(), null);

// Ḥafṣ divides the ḥizb into four; Warsh into eight; Bazzī's print was not read.
check('hafs division counts', [$hafs->hizbCount(), $hafs->rubuAlHizbCount(), $hafs->thumnCount()], [60, 240, 0]);
check('warsh division counts', [$warsh->hizbCount(), $warsh->rubuAlHizbCount(), $warsh->thumnCount()], [60, 0, 480]);
check('hizb 1', $hafs->hizb(1)->firstAyah()->key(), '1:1');
check('hizb 2', $hafs->hizb(2)->firstAyah()->key(), '2:75');
check('hizb 60', $hafs->hizb(60)->firstAyah()->key(), '87:1');
check('hizbs', count($hafs->hizbs()), 60);
check('hizbs cover', array_sum(array_map('count', $hafs->hizbs())), $hafs->wordCount());
check('rubuAlHizbs', count($hafs->rubuAlHizbs()), 240);
check('thumns', [count($hafs->thumns()), count($warsh->thumns())], [0, 480]);
$q = $hafs->rubuAlHizb(2);
check('rubuAlHizb 2', [$q->firstAyah()->key(), $q->hizb()->number, $q->numberInHizb()], ['2:26', 1, 2]);
check('rubuAlHizb 240', $hafs->rubuAlHizb(240)->numberInHizb(), 4);
$a = $hafs->ayah(2, 255);
check('ayah hizb', [$a->hizb()->number, $a->rubuAlHizb()->number], [5, 17]);
check('ayah thumn', $a->thumn(), null);
$t = $warsh->thumn(480);
check('thumn 480', [$t->firstAyah()->key(), $t->hizb()->number, $t->numberInHizb()], ['106:1', 60, 8]);
check('word thumn', $warsh->wordAt(0)->thumn()->number, 1);
check('thumn class', [$warsh->thumn(9)::class, $warsh->thumn(9)->number], [QuranText\Thumn::class, 9]);
// Where the print and the layout CSV start a juz at different āyāt, each layer keeps its own.
check('juz 4 and hizb 7', [$hafs->juz(4)->firstAyah()->key(), $hafs->hizb(7)->firstAyah()->key()], ['3:92', '3:93']);
check('hafs has divisions', [$hafs->has('hizb'), $hafs->has('rubu_al_hizb'), $hafs->has('thumn')], [true, true, false]);
try { $hafs->thumn(1); check('hafs thumn', false, true); } catch (LogicException $e) { check('hafs thumn msg', str_contains($e->getMessage(), 'no thumn layer: this muṣḥaf divides the ḥizb into 4'), true); }
try { $bazzi->hizb(1); check('bazzi hizb', false, true); } catch (LogicException $e) { check('bazzi hizb msg', str_contains($e->getMessage(), 'no hizb layer: no printed muṣḥaf'), true); }
check('bazzi hizbAt', $bazzi->wordAt(5)->hizb(), null);
try { $hafs->hizb(61); check('hizb range', false, true); } catch (OutOfRangeException $e) { check('hizb range msg', $e->getMessage(), 'hizb 61: there are 60'); }

$hits = $hafs->search('مالك يوم الدين');
check('search', count($hits), 1);
check('search ayah', $hits[0]->firstAyah()->key(), '1:4');
check('fold', Text::fold('ٱلۡحَمۡدُ'), 'الحمد');
check('marker fn', Text::ayahMark(255), '۝٢٥٥');

check('bundled', Mushaf::hafs()->wordCount(), $hafs->wordCount());
check('font family', Mushaf::hafs()->font()->family, 'KFGQPC HAFS Uthmanic Script');
check('font bundled', is_file(Mushaf::hafs()->font()->path), true);
check('warsh font', is_file($warsh->font()->path), true);

$t = $hafs->ayah(2, 255)->to($warsh);
check('to key', $t->key(), '2:253-254');
check('to relation', $t->relation, 'split');
check('to back', $warsh->ayah(2, 253)->to($hafs)->key(), '2:255');
check('to unnumbered', $hafs->ayah(1, 1)->to($warsh)->relation, 'unnumbered');
check('to shifted', $hafs->ayah(57, 24)->to($warsh)->relation, 'shifted');
check('to same', $hafs->ayah(112, 1)->to($bazzi)->relation, 'same');
check('word to missing', $hafs->word(57, 24, 10)->to($warsh), null);
check('word to', $warsh->word(2, 253, 3)->to($hafs)->text(), 'إِلَٰهَ');

$map = AyahMap::load($out . 'ayah-map.json');
$r = $map->convert(2, 255, 'warsh');
check('convert', [$r->surah, $r->ayah, $r->ayahLast, $r->relation], [2, 253, 254, 'split']);
check('ref key', $r->key(), '2:253-254');
check('all', $map->all(1, 1)['warsh']->relation, 'unnumbered');
try { $map->convert(2, 255, 'nope'); check('no edition', false, true); } catch (InvalidArgumentException) {}

$idx = WordIndex::load($out . 'word-index.json');
$w = $idx->word(11);
check('differs', $w->differs(), true);
check('nothing attached', $w->forms(), []);
try { $w->form('warsh'); check('not attached', false, true); } catch (LogicException) {}
check('lacking', $idx->word(25685)->form('hafs'), null);   // Ḥafṣ lacks مِن: the index knows
check('attach', $idx->attach($hafs, $warsh), $idx);
check('form', $w->form('warsh'), 'مَلِكِ');
check('forms', $w->forms(), ['hafs' => 'مَٰلِكِ', 'warsh' => 'مَلِكِ']);
check('index ayah', $w->ayah(), ['hafs' => 4, 'warsh' => 3]);
check('index groups', array_column($w->groups(), 'riwayahs'), [['hafs'], ['warsh']]);
// 1.0 carried every spelling in the index itself
$old = WordIndex::fromJson('{"format":"quran-word-index","format_version":"1.0","mushafs":["hafs","warsh"],"total":1,"words":[{"number":1,"rasm_uthmani":"مَٰلِكِ","hafs":null,"ayah":{"hafs":4,"warsh":3},"forms":{"hafs":"مَٰلِكِ","warsh":"مَلِكِ"},"groups":[{"text":"مَٰلِكِ","riwayahs":["hafs"]},{"text":"مَلِكِ","riwayahs":["warsh"]}]}]}');
check('1.0 index', [$old->word(1)->form('warsh'), $old->word(1)->forms()['hafs'], $old->word(1)->ayah()['warsh']], ['مَلِكِ', 'مَٰلِكِ', 3]);
check('1.0 groups', [count($old->word(1)->groups()), count($old->differing())], [2, 1]);
check('find', $idx->find(2, 255, 3)->rasm_uthmani(), 'إِلَٰهَ');
check('index search', in_array(11, array_map(fn ($x) => $x->number(), $idx->search('مالك')), true), true);
check('differing', count($idx->differing()), 61003);
$listed = ['rasm_variant', 'alif_variant', 'word_boundary', 'partial'];
check('differing listed', count(array_filter($idx->differing(), fn ($w) => in_array($w->status(), $listed, true))), 335);
check('index listed', count(array_filter(iterator_to_array($idx, false), fn ($w) => in_array($w->status(), $listed, true))), 342);
check('numbering total hafs', $hafs->numberingTotal(), $idx->total);
check('numbering total warsh', $warsh->numberingTotal(), $idx->total);
check('heading not in words', [$hafs->surah(2)->hasBasmalah, $hafs->surah(2)->basmalah(), $warsh->surah(2)->basmalah()], [true, null, null]);

$khalaf = Mushaf::load($out . 'mushaf/khalaf.json');
$muhajir = Style::load($out . 'styles/dar-al-muhajir-hamzah.json');
$islamweb = Style::load($out . 'styles/islamweb.json');
$qad = $khalaf->ayah(23, 1)->word(1);   // قَدۡ أَفۡلَحَ: sakt on the separated sākin
check('dabt', in_array('sakt', array_column($qad->dabt(), 2), true), true);
check('styled plain', $qad->styled(Style::plain()), $qad->text());
check('styled muhajir', $qad->styled($muhajir), $qad->text() . "\u{06DC}");
$segments = $qad->segments($muhajir);
check('sign colour', end($segments)->color, '#000000');
check('styled islamweb', $qad->styled($islamweb), $qad->text());
check('islamweb colours', count(array_filter($qad->segments($islamweb), fn ($s) => $s->color !== null)) > 0, true);
check('html', str_contains($khalaf->ayah(23, 1)->html($muhajir), "\u{06DC}"), true);
check('no layer, nothing drawn', $hafs->ayah(1, 1)->html($muhajir), $hafs->ayah(1, 1)->text());
check('html ayah marks', $hafs->ayah(1, 1)->html($muhajir, true), $hafs->ayah(1, 1)->render(ayahMarks: true));

echo $failures === 0 ? "OK\n" : "$failures failure(s)\n";
exit($failures === 0 ? 0 : 1);
