<?php

namespace App\Modifiers;

use Illuminate\Support\Facades\Storage;
use Statamic\Facades\Site;
use Statamic\Modifiers\Modifier;

/**
 * Makes links in Markdown text work in any sub-folder:
 *   asset:bilder/foto.jpg  -> URL of the file in the "assets" container
 *   site:/shark/304s       -> URL of that page on this site
 * Usage in Antlers: {{ inhalt | verweise }}
 */
class Verweise extends Modifier
{
    public function index($value)
    {
        if (! is_string($value)) {
            return $value;
        }
        $assets = rtrim(Storage::disk('assets')->url(''), '/').'/';
        $site = rtrim(parse_url(Site::current()->absoluteUrl(), PHP_URL_PATH) ?? '', '/');

        return str_replace(['"asset:', '"site:/'], ['"'.$assets, '"'.$site.'/'], $value);
    }
}
