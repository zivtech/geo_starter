<?php

declare(strict_types=1);

require __DIR__ . '/../tools/draft-article-contract.php';

$validPath = __DIR__ . '/../docs/api/examples/draft-article.valid.json';
$valid = json_decode((string) file_get_contents($validPath), true, 512, JSON_THROW_ON_ERROR);
if (geo_starter_validate_draft_article($valid) !== []) {
  throw new RuntimeException('Valid draft Article fixture failed PHP contract validation.');
}
$fingerprint = null;
$read = geo_starter_read_draft_article($validPath, $fingerprint);
if ($read !== $valid || $fingerprint !== hash_file('sha256', $validPath)) {
  throw new RuntimeException('Artifact reader did not fingerprint the exact validated bytes.');
}

$invalidFixtures = glob(__DIR__ . '/../docs/api/examples/draft-article.invalid-*.json') ?: [];
if ($invalidFixtures === []) {
  throw new RuntimeException('No draft-article.invalid-*.json fixtures found.');
}
foreach ($invalidFixtures as $fixture) {
  $invalid = geo_starter_read_draft_article($fixture);
  if (geo_starter_validate_draft_article($invalid) === []) {
    throw new RuntimeException("Invalid fixture passed PHP contract validation: $fixture");
  }
}

[$artifact, $actorUid, $apply, $argumentErrors] = geo_starter_import_arguments([
  '--artifact=/tmp/article.json',
  '--actor-uid=42',
  '--apply',
]);
if ($artifact !== '/tmp/article.json' || $actorUid !== 42 || !$apply || $argumentErrors !== []) {
  throw new RuntimeException('Valid importer arguments did not parse exactly.');
}

$invalidArgumentSets = [
  ['--actor-uid=0'],
  ['--actor-uid=2', '--actor-uid=3'],
  ['--artifact=a.json', '--artifact=b.json'],
  ['--apply', '--apply'],
  ['--publish'],
  ['unexpected-positional-argument'],
];
foreach ($invalidArgumentSets as $arguments) {
  if (geo_starter_import_arguments($arguments)[3] === []) {
    throw new RuntimeException('Invalid importer arguments were accepted: ' . implode(' ', $arguments));
  }
}

/**
 * Execute tools/validate-draft-article.php against raw JSON bytes and return
 * [exitCode, stdout, stderr].
 *
 * @return array{0:int,1:string,2:string}
 */
function geo_starter_run_validator_on_bytes(string $rawBytes): array {
  $tmp = tempnam(sys_get_temp_dir(), 'geo-draft-');
  if ($tmp === false) {
    throw new RuntimeException('Could not create temporary fixture file.');
  }
  file_put_contents($tmp, $rawBytes);
  $validator = __DIR__ . '/../tools/validate-draft-article.php';
  $descriptors = [
    1 => ['pipe', 'w'],
    2 => ['pipe', 'w'],
  ];
  $process = proc_open([PHP_BINARY, $validator, $tmp], $descriptors, $pipes);
  if (!is_resource($process)) {
    @unlink($tmp);
    throw new RuntimeException('Could not launch validate-draft-article.php.');
  }
  $stdout = (string) stream_get_contents($pipes[1]);
  $stderr = (string) stream_get_contents($pipes[2]);
  fclose($pipes[1]);
  fclose($pipes[2]);
  $code = proc_close($process);
  @unlink($tmp);
  return [$code, $stdout, $stderr];
}

// Raw-bytes parse-boundary tests (not expressible in JSON Schema Draft 2020-12):
// 1. Depth 32 (31 nested objects around scalar 1) parses cleanly in reader and
//    fails schema validation with exit code 1.
$depth32 = str_repeat('{"a":', 31) . '1' . str_repeat('}', 31);
[$code, $_, $stderr] = geo_starter_run_validator_on_bytes($depth32);
if ($code !== 1 || !str_contains($stderr, 'INVALID draft Article artifact:')) {
  throw new RuntimeException("Depth 32 should pass JSON decode and fail schema (exit 1); got exit=$code stderr=$stderr");
}

// 2. Depth 33 (32 nested objects around scalar 1) fails JSON decode at depth 32
//    with exit code 2 and explicit nesting-depth error.
$depth33 = str_repeat('{"a":', 32) . '1' . str_repeat('}', 32);
[$code, $_, $stderr] = geo_starter_run_validator_on_bytes($depth33);
if ($code !== 2 || !str_contains($stderr, 'maximum JSON nesting depth of 32')) {
  throw new RuntimeException("Depth 33 should fail parse (exit 2) with depth error; got exit=$code stderr=$stderr");
}

// 3. Raw escaped lone UTF-16 surrogate fails JSON decode with exit code 2.
$loneSurrogate = '{"title":"\\uD800"}';
[$code, $_, $stderr] = geo_starter_run_validator_on_bytes($loneSurrogate);
if ($code !== 2 || !str_contains($stderr, 'UTF-16 surrogate')) {
  throw new RuntimeException("Escaped lone surrogate should fail parse (exit 2); got exit=$code stderr=$stderr");
}

// 4. Byte-size boundary: exact 262144 bytes passes reader (exit 1 on schema);
//    262145 bytes fails reader with exit code 2 and 256 KiB error.
$prefix = '{"pad":"';
$suffix = '"}';
$exactMax = $prefix . str_repeat('a', GEO_STARTER_ARTIFACT_MAX_BYTES - strlen($prefix) - strlen($suffix)) . $suffix;
if (strlen($exactMax) !== GEO_STARTER_ARTIFACT_MAX_BYTES) {
  throw new RuntimeException('Exact-max fixture length calculation mismatch.');
}
[$code, $_, $stderr] = geo_starter_run_validator_on_bytes($exactMax);
if ($code !== 1 || !str_contains($stderr, 'INVALID draft Article artifact:')) {
  throw new RuntimeException("Exact 256 KiB payload should pass reader and fail schema (exit 1); got exit=$code stderr=$stderr");
}

$overMax = $prefix . str_repeat('a', GEO_STARTER_ARTIFACT_MAX_BYTES - strlen($prefix) - strlen($suffix) + 1) . $suffix;
[$code, $_, $stderr] = geo_starter_run_validator_on_bytes($overMax);
if ($code !== 2 || !str_contains($stderr, '256 KiB')) {
  throw new RuntimeException("256 KiB + 1 byte payload should fail reader (exit 2); got exit=$code stderr=$stderr");
}

fwrite(STDOUT, "PHP draft Article contract and parse-boundary fixtures passed.\n");
