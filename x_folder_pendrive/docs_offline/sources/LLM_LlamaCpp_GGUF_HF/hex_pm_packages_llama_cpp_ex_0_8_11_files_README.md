# Reference: hex_pm_packages_llama_cpp_ex_0_8_11_files_README
> Source: https://hex.pm/packages/llama_cpp_ex/0.8.11/files/README.md | Category: LLM_LlamaCpp_GGUF_HF

<!DOCTYPE html>
<html lang="en" prefix="og: http://ogp.me/ns#">
  <head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="View README.md from llama_cpp_ex 0.8.11 on Hex.">
    <meta name="sogou_site_verification" content="GrtyJPARqi">
    <meta name="color-scheme" content="light dark">

    <title data-default="Hex">README.md - llama_cpp_ex 0.8.11 | Hex</title>

    <script nonce="j-Gn6wvA7_K-098D5TQ4JdbMRtndBYIqdimte3uYpDY">
      (() => {
        const storageKey = "hexpm-theme";

        let storedTheme = null;

        try {
          storedTheme = window.localStorage.getItem(storageKey);
        } catch (_error) {}

        const systemTheme = window.matchMedia("(prefers-color-scheme: dark)").matches
          ? "dark"
          : "light";

        const preference = storedTheme === "light" || storedTheme === "dark" ? storedTheme : "system";
        const theme = preference === "system" ? systemTheme : preference;

        document.documentElement.setAttribute("data-theme", theme);
        document.documentElement.setAttribute("data-theme-preference", preference);
        document.documentElement.style.colorScheme = theme;

        if (/Windows/.test(navigator.userAgent) && !/Firefox/.test(navigator.userAgent)) {
          document.documentElement.classList.add("no-flag-emoji");
        }
      })();
    </script>

    <meta content="README.md - llama_cpp_ex 0.8.11" property="og:title"><meta content="website" property="og:type"><meta content="https://hex.pm/packages/llama_cpp_ex/0.8.11/files/README.md" property="og:url"><meta content="https://hex.pm/images/favicon-160-3770bc59f1f8ba7656b4db5a1eacd8e3.png?vsn=d" property="og:image"><meta content="160" property="og:image:width"><meta content="160" property="og:image:height"><meta content="View README.md from llama_cpp_ex 0.8.11 on Hex." property="og:description"><meta content="Hex" property="og:site_name">
    <link href="https://hex.pm/packages/llama_cpp_ex/0.8.11/files/README.md" rel="canonical">
    <meta content="EDsFV3UNexg-Vxw3HShfCiABD2xbb3I7cxPzDOLmh2kTKyjbvEZAk0BJ" name="csrf-token">

    <link rel="icon" type="image/svg+xml" href="/images/hex-full-a8183c4f9adac71516516d107d402b18.svg?vsn=d">
    <link rel="search" type="application/opensearchdescription+xml" title="Hex" href="/hexsearch.xml">
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@100;200;300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" nonce="85H_73oyr10JOySY0Xqorh9qAJrDkm9OIewZgS-a90E">
    <link phx-track-static rel="stylesheet" href="/assets/app-c275531ea4e6a5956feff2fa6cbd61cc.css?vsn=d" nonce="85H_73oyr10JOySY0Xqorh9qAJrDkm9OIewZgS-a90E">
    <link rel="alternate" type="application/rss+xml" title="RSS - Blog" href="/feeds/blog.xml">

      <script async defer src="https://s.hex.pm/js/script.js" nonce="j-Gn6wvA7_K-098D5TQ4JdbMRtndBYIqdimte3uYpDY">
      </script>
      <script nonce="j-Gn6wvA7_K-098D5TQ4JdbMRtndBYIqdimte3uYpDY">
        window.plausible=window.plausible||function(){(plausible.q=plausible.q||[]).push(arguments)},plausible.init=plausible.init||function(i){plausible.o=i||{}};plausible.init({endpoint:"https://s.hex.pm/api/event",captureOnLocalhost:true})
      </script>

  </head>

  <body>
    <!--[if lt IE 10]>
      <p class="browserupgrade">You are using an <strong>outdated</strong> browser. Please <a href="http://browsehappy.com/">upgrade your browser</a> to improve your experience.</p>
    <![endif]-->

    <div id="phx-GPSXJNNyZ-g86V5B" data-phx-main data-phx-session="SFMyNTY.g2gDaAJhBnQAAAAJdwJpZG0AAAAUcGh4LUdQU1hKTk55Wi1nODZWNUJ3B3Nlc3Npb250AAAAAHcEdmlld3cbRWxpeGlyLkhleHBtV2ViLlByZXZpZXdMaXZldwpwYXJlbnRfcGlkdwNuaWx3BnJvdXRlcncWRWxpeGlyLkhleHBtV2ViLlJvdXRlcncIcm9vdF9waWR3A25pbHcJcm9vdF92aWV3dxtFbGl4aXIuSGV4cG1XZWIuUHJldmlld0xpdmV3EWxpdmVfc2Vzc2lvbl9uYW1ldwdwcmV2aWV3dw9yb3V0ZV9yZXF1aXJlZD93BHRydWVuBgCP3MKuogFiAAFRgA.l7ghct3eJTBpwEwrE43bkDluk84fOdd1NI_L2EmVo30" data-phx-static="SFMyNTY.g2gDaAJhBnQAAAADdwJpZG0AAAAUcGh4LUdQU1hKTk55Wi1nODZWNUJ3BWZsYXNodAAAAAB3CmFzc2lnbl9uZXdsAAAABHcUY3VycmVudF9vcmdhbml6YXRpb253DGltcGVyc29uYXRvcncPY3VycmVudF9zZXNzaW9udwxjdXJyZW50X3VzZXJqbgYAj9zCrqIBYgABUYA.JnB80wkb8lb3Tbc4VSiSCGF5PHZ4OXhby-RfYUmq2A4"><div class="min-h-dvh flex flex-col">
  <section class="flex flex-1 flex-col">
    

    

    

    <nav id="main-navbar" class="bg-grey-800 w-full font-sans">
  <div class="max-w-7xl mx-auto px-4">
    <div class="flex items-center justify-between h-[72px] gap-8 lg:gap-20">
      <a href="/" class="shrink-0 flex items-center gap-3">
  <img src="/images/hex-full-a8183c4f9adac71516516d107d402b18.svg?vsn=d" alt="hex logo" class="h-8 w-auto">
  <span class="text-white text-2xl font-bold tracking-tight">
    Hex
  </span>
</a>
      <div class="hidden lg:flex items-center flex-1 justify-end gap-10">
  <div class="min-w-0 flex-1 mr-auto">
  <div class="max-w-[420px] w-full">
    <div id="nav-search" data-phx-session="" data-phx-static="SFMyNTY.g2gDaAJhBnQAAAADdwJpZG0AAAAKbmF2LXNlYXJjaHcFZmxhc2h0AAAAAHcKYXNzaWduX25ld2puBgCP3MKuogFiAAFRgA.sWYSSQ8xmsfscy-g07do7uqFNPajWqPE2cFl5RUOnk8" data-phx-parent-id="phx-GPSXJNNyZ-g86V5B"><form id="nav-search-form" method="get" action="/packages" role="search" class="min-w-0 flex-1" phx-change="suggest" phx-submit="submit" autocomplete="off">
  <div class="relative flex items-center" phx-click-away="close" phx-hook="SearchInputSync" id="nav-search-wrapper">
    <div class="absolute left-3 pointer-events-none">
      <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass text-grey-300" fill="none" height="18" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="18"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </div>
    <input type="search" placeholder="Find packages..." name="search" id="nav-search-input" value="" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="nav-suggest-list" phx-keydown="keydown" phx-debounce="100" phx-hook="SearchShortcut" class="w-full h-[40px] bg-grey-800 border border-grey-600 rounded-lg px-3 pl-10 py-[11px] text-white leading-4 placeholder:text-grey-300 focus:outline-none focus:border-grey-500 focus:shadow-[inset_0px_0px_6px_0px_rgba(255,255,255,0.3)]">
    <input type="hidden" name="sort" value="recent_downloads">
    <label class="sr-only" for="nav-search-input">Find packages</label>

    
  </div>
</form></div>
  </div>
</div>
  <a href="/packages" class="text-grey-200 text-md hover:text-white transition-colors">
  Packages
</a>
<a href="/pricing" class="text-grey-200 text-md hover:text-white transition-colors">
  Pricing
</a>
<a href="/docs" class="text-grey-200 text-md hover:text-white transition-colors">
  Docs
</a>
  <div class="relative flex items-center ">
  <button type="button" data-theme-toggle class="inline-flex items-center justify-center text-grey-200 transition-colors hover:text-white cursor-pointer h-5 w-5" aria-label="Change theme" aria-haspopup="true">
    <span class="sr-only">Change color theme</span>
    <span data-theme-icon="light">
      <svg aria-hidden="true" class="heroicon heroicon-sun" fill="none" height="18" title="sun" version="1.1" viewBox="0 0 24 24" width="18"><g title="sun"><path d="M12 3V5.25M18.364 5.63604L16.773 7.22703M21 12H18.75M18.364 18.364L16.773 16.773M12 18.75V21M7.22703 16.773L5.63604 18.364M5.25 12H3M7.22703 7.22703L5.63604 5.63604M15.75 12C15.75 14.0711 14.0711 15.75 12 15.75C9.92893 15.75 8.25 14.0711 8.25 12C8.25 9.92893 9.92893 8.25 12 8.25C14.0711 8.25 15.75 9.92893 15.75 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
    <span data-theme-icon="dark">
      <svg aria-hidden="true" class="heroicon heroicon-moon" fill="none" height="18" title="moon" version="1.1" viewBox="0 0 24 24" width="18"><g title="moon"><path d="M21.7519 15.0021C20.597 15.484 19.3296 15.7501 18 15.7501C12.6152 15.7501 8.25 11.3849 8.25 6.00011C8.25 4.67052 8.51614 3.40308 8.99806 2.24817C5.47566 3.71798 3 7.19493 3 11.2501C3 16.6349 7.36522 21.0001 12.75 21.0001C16.8052 21.0001 20.2821 18.5245 21.7519 15.0021Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
    <span data-theme-icon="system">
      <svg aria-hidden="true" class="heroicon heroicon-computer-desktop" fill="none" height="18" title="computer-desktop" version="1.1" viewBox="0 0 24 24" width="18"><g title="computer-desktop"><path d="M9 17.25V18.2574C9 19.053 8.68393 19.8161 8.12132 20.3787L7.5 21H16.5L15.8787 20.3787C15.3161 19.8161 15 19.053 15 18.2574V17.25M21 5.25V15C21 16.2426 19.9926 17.25 18.75 17.25H5.25C4.00736 17.25 3 16.2426 3 15V5.25M21 5.25C21 4.00736 19.9926 3 18.75 3H5.25C4.00736 3 3 4.00736 3 5.25M21 5.25V12C21 13.2426 19.9926 14.25 18.75 14.25H5.25C4.00736 14.25 3 13.2426 3 12V5.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
  </button>

  <div data-theme-menu class="hidden absolute right-0 top-full mt-2 w-36 bg-grey-700 border border-grey-600 rounded-lg shadow-lg py-1 z-50">
    <button type="button" data-theme-choice="light" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-sun" fill="none" height="16" title="sun" version="1.1" viewBox="0 0 24 24" width="16"><g title="sun"><path d="M12 3V5.25M18.364 5.63604L16.773 7.22703M21 12H18.75M18.364 18.364L16.773 16.773M12 18.75V21M7.22703 16.773L5.63604 18.364M5.25 12H3M7.22703 7.22703L5.63604 5.63604M15.75 12C15.75 14.0711 14.0711 15.75 12 15.75C9.92893 15.75 8.25 14.0711 8.25 12C8.25 9.92893 9.92893 8.25 12 8.25C14.0711 8.25 15.75 9.92893 15.75 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Light
    </button>
    <button type="button" data-theme-choice="dark" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-moon" fill="none" height="16" title="moon" version="1.1" viewBox="0 0 24 24" width="16"><g title="moon"><path d="M21.7519 15.0021C20.597 15.484 19.3296 15.7501 18 15.7501C12.6152 15.7501 8.25 11.3849 8.25 6.00011C8.25 4.67052 8.51614 3.40308 8.99806 2.24817C5.47566 3.71798 3 7.19493 3 11.2501C3 16.6349 7.36522 21.0001 12.75 21.0001C16.8052 21.0001 20.2821 18.5245 21.7519 15.0021Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Dark
    </button>
    <button type="button" data-theme-choice="system" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-computer-desktop" fill="none" height="16" title="computer-desktop" version="1.1" viewBox="0 0 24 24" width="16"><g title="computer-desktop"><path d="M9 17.25V18.2574C9 19.053 8.68393 19.8161 8.12132 20.3787L7.5 21H16.5L15.8787 20.3787C15.3161 19.8161 15 19.053 15 18.2574V17.25M21 5.25V15C21 16.2426 19.9926 17.25 18.75 17.25H5.25C4.00736 17.25 3 16.2426 3 15V5.25M21 5.25C21 4.00736 19.9926 3 18.75 3H5.25C4.00736 3 3 4.00736 3 5.25M21 5.25V12C21 13.2426 19.9926 14.25 18.75 14.25H5.25C4.00736 14.25 3 13.2426 3 12V5.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> System
    </button>
  </div>
</div>
  
<a href="/login" class="inline-flex items-center justify-center whitespace-nowrap bg-grey-400 px-6 py-1 rounded-lg text-white text-md hover:bg-grey-500 hover:scale-105 transition-all duration-200">
  Log In
</a>
</div>
      <div class="flex lg:hidden items-center gap-6">
  
  <div class="relative flex items-center ">
  <button type="button" data-theme-toggle class="inline-flex items-center justify-center text-grey-200 transition-colors hover:text-white cursor-pointer h-10 w-10" aria-label="Change theme" aria-haspopup="true">
    <span class="sr-only">Change color theme</span>
    <span data-theme-icon="light">
      <svg aria-hidden="true" class="heroicon heroicon-sun" fill="none" height="18" title="sun" version="1.1" viewBox="0 0 24 24" width="18"><g title="sun"><path d="M12 3V5.25M18.364 5.63604L16.773 7.22703M21 12H18.75M18.364 18.364L16.773 16.773M12 18.75V21M7.22703 16.773L5.63604 18.364M5.25 12H3M7.22703 7.22703L5.63604 5.63604M15.75 12C15.75 14.0711 14.0711 15.75 12 15.75C9.92893 15.75 8.25 14.0711 8.25 12C8.25 9.92893 9.92893 8.25 12 8.25C14.0711 8.25 15.75 9.92893 15.75 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
    <span data-theme-icon="dark">
      <svg aria-hidden="true" class="heroicon heroicon-moon" fill="none" height="18" title="moon" version="1.1" viewBox="0 0 24 24" width="18"><g title="moon"><path d="M21.7519 15.0021C20.597 15.484 19.3296 15.7501 18 15.7501C12.6152 15.7501 8.25 11.3849 8.25 6.00011C8.25 4.67052 8.51614 3.40308 8.99806 2.24817C5.47566 3.71798 3 7.19493 3 11.2501C3 16.6349 7.36522 21.0001 12.75 21.0001C16.8052 21.0001 20.2821 18.5245 21.7519 15.0021Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
    <span data-theme-icon="system">
      <svg aria-hidden="true" class="heroicon heroicon-computer-desktop" fill="none" height="18" title="computer-desktop" version="1.1" viewBox="0 0 24 24" width="18"><g title="computer-desktop"><path d="M9 17.25V18.2574C9 19.053 8.68393 19.8161 8.12132 20.3787L7.5 21H16.5L15.8787 20.3787C15.3161 19.8161 15 19.053 15 18.2574V17.25M21 5.25V15C21 16.2426 19.9926 17.25 18.75 17.25H5.25C4.00736 17.25 3 16.2426 3 15V5.25M21 5.25C21 4.00736 19.9926 3 18.75 3H5.25C4.00736 3 3 4.00736 3 5.25M21 5.25V12C21 13.2426 19.9926 14.25 18.75 14.25H5.25C4.00736 14.25 3 13.2426 3 12V5.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    </span>
  </button>

  <div data-theme-menu class="hidden absolute right-0 top-full mt-2 w-36 bg-grey-700 border border-grey-600 rounded-lg shadow-lg py-1 z-50">
    <button type="button" data-theme-choice="light" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-sun" fill="none" height="16" title="sun" version="1.1" viewBox="0 0 24 24" width="16"><g title="sun"><path d="M12 3V5.25M18.364 5.63604L16.773 7.22703M21 12H18.75M18.364 18.364L16.773 16.773M12 18.75V21M7.22703 16.773L5.63604 18.364M5.25 12H3M7.22703 7.22703L5.63604 5.63604M15.75 12C15.75 14.0711 14.0711 15.75 12 15.75C9.92893 15.75 8.25 14.0711 8.25 12C8.25 9.92893 9.92893 8.25 12 8.25C14.0711 8.25 15.75 9.92893 15.75 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Light
    </button>
    <button type="button" data-theme-choice="dark" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-moon" fill="none" height="16" title="moon" version="1.1" viewBox="0 0 24 24" width="16"><g title="moon"><path d="M21.7519 15.0021C20.597 15.484 19.3296 15.7501 18 15.7501C12.6152 15.7501 8.25 11.3849 8.25 6.00011C8.25 4.67052 8.51614 3.40308 8.99806 2.24817C5.47566 3.71798 3 7.19493 3 11.2501C3 16.6349 7.36522 21.0001 12.75 21.0001C16.8052 21.0001 20.2821 18.5245 21.7519 15.0021Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Dark
    </button>
    <button type="button" data-theme-choice="system" class="w-full flex items-center gap-2 px-4 py-2 text-sm text-grey-200 hover:bg-grey-600 transition-colors cursor-pointer">
      <svg aria-hidden="true" class="heroicon heroicon-computer-desktop" fill="none" height="16" title="computer-desktop" version="1.1" viewBox="0 0 24 24" width="16"><g title="computer-desktop"><path d="M9 17.25V18.2574C9 19.053 8.68393 19.8161 8.12132 20.3787L7.5 21H16.5L15.8787 20.3787C15.3161 19.8161 15 19.053 15 18.2574V17.25M21 5.25V15C21 16.2426 19.9926 17.25 18.75 17.25H5.25C4.00736 17.25 3 16.2426 3 15V5.25M21 5.25C21 4.00736 19.9926 3 18.75 3H5.25C4.00736 3 3 4.00736 3 5.25M21 5.25V12C21 13.2426 19.9926 14.25 18.75 14.25H5.25C4.00736 14.25 3 13.2426 3 12V5.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> System
    </button>
  </div>
</div>
  <button type="button" class="text-grey-200 p-0 cursor-pointer " phx-click="[[&quot;toggle&quot;,{&quot;ins&quot;:[[&quot;transition-all&quot;,&quot;ease-out&quot;,&quot;duration-200&quot;,&quot;transform&quot;],[&quot;opacity-0&quot;,&quot;-translate-y-2&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;]],&quot;to&quot;:&quot;#mobile-search-bar&quot;,&quot;outs&quot;:[[&quot;transition-all&quot;,&quot;ease-in&quot;,&quot;duration-150&quot;,&quot;transform&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;],[&quot;opacity-0&quot;,&quot;-translate-y-2&quot;]]}],[&quot;hide&quot;,{&quot;to&quot;:&quot;#navbar-mobile&quot;}],[&quot;show&quot;,{&quot;to&quot;:&quot;#menu-open-icon&quot;}],[&quot;hide&quot;,{&quot;to&quot;:&quot;#menu-close-icon&quot;}],[&quot;focus&quot;,{&quot;to&quot;:&quot;#mobile-search-input&quot;}]]" aria-label="Search" aria-expanded="false" aria-controls="mobile-search-bar">
  <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass" fill="none" height="18" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="18"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
</button>
  <button type="button" class="bg-grey-700 rounded-lg p-[10px] w-10 h-10 flex items-center justify-center cursor-pointer " phx-click="[[&quot;toggle&quot;,{&quot;ins&quot;:[[&quot;transition-all&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;,&quot;transform&quot;],[&quot;opacity-0&quot;,&quot;-translate-y-2&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;]],&quot;to&quot;:&quot;#navbar-mobile&quot;,&quot;outs&quot;:[[&quot;transition-all&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;,&quot;transform&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;],[&quot;opacity-0&quot;,&quot;-translate-y-2&quot;]]}],[&quot;toggle&quot;,{&quot;to&quot;:&quot;#menu-open-icon&quot;}],[&quot;toggle&quot;,{&quot;to&quot;:&quot;#menu-close-icon&quot;}],[&quot;hide&quot;,{&quot;to&quot;:&quot;#mobile-search-bar&quot;}]]" aria-expanded="false" aria-controls="navbar-mobile">
  <span class="sr-only">Toggle navigation</span>
  
  <span id="menu-open-icon" class="block">
    <svg aria-hidden="true" class="heroicon heroicon-bars-3 text-grey-200" fill="none" height="20" title="bars-3" version="1.1" viewBox="0 0 24 24" width="20"><g title="bars-3"><path d="M3.75 6.75H20.25M3.75 12H20.25M3.75 17.25H20.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  </span>
  
  <span id="menu-close-icon" class="hidden">
    <svg aria-hidden="true" class="heroicon heroicon-x-mark text-grey-200" fill="none" height="20" title="x-mark" version="1.1" viewBox="0 0 24 24" width="20"><g title="x-mark"><path d="M6 18L18 6M6 6L18 18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  </span>
</button>
</div>
    </div>

    <div id="mobile-search-bar" class="hidden lg:hidden! bg-grey-800 pb-4">
  <div class="flex items-center gap-2">
    <form id="mobile-search-bar-form" role="search" action="/packages" class="flex-1">
      <div class="relative">
        <div class="absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none">
          <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass text-grey-300" fill="none" height="18" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="18"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
        </div>
        <input id="mobile-search-input" name="search" type="search" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" placeholder="Find packages..." class="w-full bg-grey-800 border border-grey-600 rounded-lg px-3 pl-10 py-[11px] text-white text-base font-medium leading-4 placeholder:text-grey-300 focus:outline-none focus:border-grey-500 focus:shadow-[inset_0px_0px_6px_0px_rgba(255,255,255,0.3)]">
        <input type="hidden" name="sort" value="recent_downloads">
      </div>
    </form>
    <button type="button" phx-click="[[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}],[&quot;focus_first&quot;,{&quot;to&quot;:&quot;#search-cheatsheet-content&quot;}]]" aria-label="Search filter cheatsheet" class="flex items-center justify-center w-[43px] self-stretch shrink-0 text-grey-200 hover:text-white border border-grey-600 rounded-lg text-sm font-medium cursor-pointer">
      ?
    </button>
  </div>
</div>
    <div id="navbar-mobile" class="hidden lg:hidden! bg-grey-800 pb-6">
  <div class="flex flex-col">
    <div class="flex items-center gap-2 pb-4">
      <form id="mobile-menu-search-form" role="search" action="/packages" class="flex-1">
        <div class="relative">
          <div class="absolute left-3 top-1/2 -translate-y-1/2 pointer-events-none">
            <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass text-grey-300" fill="none" height="18" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="18"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
          </div>
          <input name="search" type="search" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" placeholder="Find packages..." class="w-full bg-grey-800 border border-grey-600 rounded-lg px-3 pl-10 py-[11px] text-white text-base font-medium leading-4 placeholder:text-grey-300 focus:outline-none focus:border-grey-500 focus:shadow-[inset_0px_0px_6px_0px_rgba(255,255,255,0.3)]">
          <input type="hidden" name="sort" value="recent_downloads">
        </div>
      </form>
      <button type="button" phx-click="[[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}],[&quot;focus_first&quot;,{&quot;to&quot;:&quot;#search-cheatsheet-content&quot;}]]" aria-label="Search filter cheatsheet" class="flex items-center justify-center w-[43px] self-stretch shrink-0 text-grey-200 hover:text-white border border-grey-600 rounded-lg text-sm font-medium cursor-pointer">
        ?
      </button>
    </div>
    <a href="/packages" class="text-grey-200 text-md py-2 hover:text-white">
  Packages
</a>
<a href="/pricing" class="text-grey-200 text-md py-2 hover:text-white">
  Pricing
</a>
<a href="/docs" class="text-grey-200 text-md py-2 hover:text-white">
  Docs
</a>
    
<a href="/login" class="bg-grey-600 px-6 py-[11px] rounded-lg text-white text-md text-center hover:bg-grey-500 mt-2">
  Log In
</a>
  </div>
</div>
  </div>
</nav>

      <div class="sticky top-4 z-50 h-0 pointer-events-none">
        <div id="flash-container" class="max-w-7xl mx-auto px-4 flex flex-col items-end gap-3 pt-3">








        </div>
      </div>

    <main class="flex flex-1 flex-col bg-slate-100 dark:bg-grey-950">
      <div class="bg-grey-50 dark:bg-grey-950 min-h-screen">
  
  <div class="max-w-7xl mx-auto px-4 pt-8 pb-2 lg:pb-6">
    <div class="flex flex-col lg:flex-row lg:items-start lg:justify-between gap-6 lg:gap-12">
      
      <div class="flex flex-col gap-2">
        <a href="/packages" class="inline-flex items-center gap-1 text-xs font-medium text-grey-400 dark:text-grey-300 hover:text-purple-600 dark:hover:text-primary-300 transition-colors w-fit">
          <svg aria-hidden="true" class="heroicon heroicon-arrow-left size-3" fill="none" height="24" title="arrow-left" version="1.1" viewBox="0 0 24 24" width="24"><g title="arrow-left"><path d="M10.5 19.5L3 12M3 12L10.5 4.5M3 12H21" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Packages
        </a>
        <div class="flex min-w-0 flex-wrap items-end gap-4">
          <h1 class="min-w-0 break-words text-grey-900 dark:text-grey-100 text-2xl font-semibold">
            <a href="/packages/llama_cpp_ex" class="text-grey-900 dark:text-grey-100 hover:text-purple-600 dark:hover:text-primary-300 transition-colors">
              llama_cpp_ex
            </a>
          </h1>
          
            <details class="package-version-picker group relative">
              <summary class="select-none flex cursor-pointer list-none items-center gap-1.5 rounded-xl border border-grey-300 bg-grey-100 px-3 py-1 text-sm font-medium text-grey-700 transition-colors hover:border-grey-400 hover:bg-grey-200 dark:border-grey-600 dark:bg-grey-800 dark:text-grey-200 dark:hover:border-grey-500 dark:hover:bg-grey-700 [&::-webkit-details-marker]:hidden">
                <svg aria-hidden="true" class="heroicon heroicon-tag size-3.5 text-grey-500 dark:text-grey-300" fill="none" height="24" title="tag" version="1.1" viewBox="0 0 24 24" width="24"><g title="tag"><path d="M9.56802 3H5.25C4.00736 3 3 4.00736 3 5.25V9.56802C3 10.1648 3.23705 10.7371 3.65901 11.159L13.2401 20.7401C13.9388 21.4388 15.0199 21.6117 15.8465 21.0705C17.9271 19.7084 19.7084 17.9271 21.0705 15.8465C21.6117 15.0199 21.4388 13.9388 20.7401 13.2401L11.159 3.65901C10.7371 3.23705 10.1648 3 9.56802 3Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /><path d="M6 6H6.0075V6.0075H6V6Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="font-mono">0.8.11</span>
                <svg aria-hidden="true" class="heroicon heroicon-chevron-down size-3.5 text-grey-500 dark:text-grey-300 transition-transform group-open:rotate-180" fill="none" height="24" title="chevron-down" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-down"><path d="M19.5 8.25L12 15.75L4.5 8.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
              </summary>

              <div class="absolute right-0 top-full z-20 mt-2 max-h-80 w-52 max-w-[calc(100vw-2rem)] overflow-y-auto overflow-x-hidden rounded-lg border border-grey-200 bg-white shadow-lg sm:left-0 sm:right-auto sm:w-64 dark:border-grey-700 dark:bg-grey-800">
                
                  <a href="/packages/llama_cpp_ex/0.8.84/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.84</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.83/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.83</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.82/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.82</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.81/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.81</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.80/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.80</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.79/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.79</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.78/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.78</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.76/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.76</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.75/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.75</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.74/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.74</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.73/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.73</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.72/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.72</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.71/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.71</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.70/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.70</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.69/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.69</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.68/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.68</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.67/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.67</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.66/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.66</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.65/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.65</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.64/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.64</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.63/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.63</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.62/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.62</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.61/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.61</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.60/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.60</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.59/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.59</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.58/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.58</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.56/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.56</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.55/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.55</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.53/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.53</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.52/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.52</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.51/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.51</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.50/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.50</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.49/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.49</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.48/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.48</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.47/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.47</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.46/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.46</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.45/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.45</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.44/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.44</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.43/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.43</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.42/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.42</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.41/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.41</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.39/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.39</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.36/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.36</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.35/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.35</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.34/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.34</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.33/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.33</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.32/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.32</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.31/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.31</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.28/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.28</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.27/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.27</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.26/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.26</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.25/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.25</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.24/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.24</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.23/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.23</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.22/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.22</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.21/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.21</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.20/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.20</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.19/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.19</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.18/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.18</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.17/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.17</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.16/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.16</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.15/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.15</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.14/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.14</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.13/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.13</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.12/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.12</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.11/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 bg-grey-100 dark:bg-grey-700/60 text-grey-900 dark:text-white">
                    <span class="font-mono text-sm">0.8.11</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.10/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.10</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.9/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.9</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.8/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.8</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.7/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.7</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.6/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.6</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.5/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.5</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.4/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.4</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.3/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.3</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.2/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.2</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.1/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.1</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.8.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.8.0</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.9/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.9</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.8/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.8</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.7/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.7</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.6/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.6</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.5/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.5</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.4/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.4</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.3/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.3</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.2/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.2</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.7.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.7.0</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.14/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.14</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.13/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.13</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.12/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.12</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.11/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.11</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.10/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.10</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.9/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.9</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.8/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.8</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.7/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.7</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.6/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.6</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.5/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.5</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.4/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.4</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.3/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.3</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.1/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.1</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.6.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.6.0</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.5.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.5.0</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.4.4/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.4.4</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.4.3/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.4.3</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.4.2/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.4.2</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.4.1/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.4.1</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.3.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.3.0</span>
                    
                  </a>
                
                  <a href="/packages/llama_cpp_ex/0.2.0/files/README.md?fallback=default" class="flex items-center justify-between gap-3 px-3 py-2 text-grey-700 dark:text-grey-200 hover:bg-grey-50 dark:hover:bg-grey-700/40 transition-colors">
                    <span class="font-mono text-sm">0.2.0</span>
                    
                  </a>
                
              </div>
            </details>
          
        </div>
        
          <p class="text-grey-600 dark:text-grey-300 max-w-[600px]">
            Elixir bindings for llama.cpp — run LLMs locally with Metal, CUDA, Vulkan, or CPU acceleration.
          </p>
        
        
        
      </div>

      
      <div class="grid w-full auto-cols-fr grid-flow-col gap-2 lg:mt-6 lg:flex lg:w-auto lg:items-center lg:gap-3">
        
          <a href="https://llama-cpp-ex.hexdocs.pm/" class="bg-grey-100 dark:bg-grey-800 flex min-w-0 items-center justify-center gap-1.5 rounded-lg px-2 py-2.5 text-xs font-medium text-grey-800 transition-colors hover:bg-grey-200 dark:text-grey-100 dark:hover:bg-grey-700 sm:gap-2 sm:px-3 sm:text-sm lg:px-4">
            <svg aria-hidden="true" class="heroicon heroicon-book-open size-4 shrink-0" fill="none" height="24" title="book-open" version="1.1" viewBox="0 0 24 24" width="24"><g title="book-open"><path d="M12 6.04168C10.4077 4.61656 8.30506 3.75 6 3.75C4.94809 3.75 3.93834 3.93046 3 4.26212V18.5121C3.93834 18.1805 4.94809 18 6 18C8.30506 18 10.4077 18.8666 12 20.2917M12 6.04168C13.5923 4.61656 15.6949 3.75 18 3.75C19.0519 3.75 20.0617 3.93046 21 4.26212V18.5121C20.0617 18.1805 19.0519 18 18 18C15.6949 18 13.5923 18.8666 12 20.2917M12 6.04168V20.2917" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span class="truncate">HexDocs</span>
          </a>
        
        <a id="report-package-link" href="/packages/llama_cpp_ex/report" class="bg-grey-100 dark:bg-grey-800 flex min-w-0 items-center justify-center gap-1.5 rounded-lg px-2 py-2.5 text-xs font-medium text-grey-800 transition-colors hover:bg-grey-200 dark:text-grey-100 dark:hover:bg-grey-700 sm:gap-2 sm:px-3 sm:text-sm lg:px-4">
          <svg aria-hidden="true" class="heroicon heroicon-flag size-4 shrink-0" fill="none" height="24" title="flag" version="1.1" viewBox="0 0 24 24" width="24"><g title="flag"><path d="M3 3V4.5M3 21V15M3 15L5.77009 14.3075C7.85435 13.7864 10.0562 14.0281 11.9778 14.9889L12.0856 15.0428C13.9687 15.9844 16.1224 16.2359 18.1718 15.7537L21.2861 15.0209C21.097 13.2899 21 11.5313 21 9.75C21 7.98343 21.0954 6.23914 21.2814 4.52202L18.1718 5.25369C16.1224 5.73591 13.9687 5.48435 12.0856 4.54278L11.9778 4.48892C10.0562 3.52812 7.85435 3.28641 5.77009 3.80748L3 4.5M3 15V4.5" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
          <span class="truncate">Report package</span>
        </a>
      </div>
    </div>
  </div>

  
  <div class="max-w-7xl mx-auto px-4 pt-4 lg:pt-10 pb-10">
    <div class="flex flex-col gap-5">
      
      <details class="group relative md:hidden">
        <summary class="package-tabs-mobile-trigger select-none flex cursor-pointer list-none items-center justify-between rounded-xl border border-grey-200 bg-white px-4 py-3 text-left shadow-sm transition-colors hover:border-grey-300 dark:border-grey-700 dark:bg-grey-800 dark:hover:border-grey-600 [&::-webkit-details-marker]:hidden">
          <div class="flex min-w-0 items-center gap-3">
            <svg aria-hidden="true" class="heroicon heroicon-code-bracket size-5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="code-bracket" version="1.1" viewBox="0 0 24 24" width="24"><g title="code-bracket"><path d="M17.25 6.75L22.5 12L17.25 17.25M6.75 17.25L1.5 12L6.75 6.75M14.25 3.75L9.75 20.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <div class="min-w-0">
              <p class="text-[10px] font-medium uppercase tracking-wide text-grey-400 dark:text-grey-300">
                Current section
              </p>
              <p class="truncate text-sm font-semibold text-grey-900 dark:text-grey-100">
                Files
              </p>
            </div>
          </div>
          <div class="flex items-center gap-2 pl-4 text-grey-500 dark:text-grey-300">
            <span class="text-xs font-medium">Jump to</span>
            <svg aria-hidden="true" class="heroicon heroicon-chevron-down size-4 shrink-0 transition-transform group-open:rotate-180" fill="none" height="24" title="chevron-down" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-down"><path d="M19.5 8.25L12 15.75L4.5 8.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
          </div>
        </summary>

        <div class="package-tabs-mobile-menu absolute inset-x-0 top-full z-20 mt-2 overflow-hidden rounded-xl border border-grey-200 bg-white shadow-lg dark:border-grey-700 dark:bg-grey-800">
          
            <a href="/packages/llama_cpp_ex/0.8.11" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-document-text size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="document-text" version="1.1" viewBox="0 0 24 24" width="24"><g title="document-text"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M8.25 15H15.75M8.25 18H12M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">Documentation</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/0.8.11/changelog" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-document size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate pl-4">Changelog</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/0.8.11/license" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-document size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate pl-4">License</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/versions" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-tag size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="tag" version="1.1" viewBox="0 0 24 24" width="24"><g title="tag"><path d="M9.56802 3H5.25C4.00736 3 3 4.00736 3 5.25V9.56802C3 10.1648 3.23705 10.7371 3.65901 11.159L13.2401 20.7401C13.9388 21.4388 15.0199 21.6117 15.8465 21.0705C17.9271 19.7084 19.7084 17.9271 21.0705 15.8465C21.6117 15.0199 21.4388 13.9388 20.7401 13.2401L11.159 3.65901C10.7371 3.23705 10.1648 3 9.56802 3Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /><path d="M6 6H6.0075V6.0075H6V6Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">107 Versions</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/0.8.11/dependencies" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-cube size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="cube" version="1.1" viewBox="0 0 24 24" width="24"><g title="cube"><path d="M21 7.5L12 2.25L3 7.5M21 7.5L12 12.75M21 7.5V16.5L12 21.75M3 7.5L12 12.75M3 7.5V16.5L12 21.75M12 12.75V21.75" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">5 Dependencies</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/dependents" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-puzzle-piece size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="puzzle-piece" version="1.1" viewBox="0 0 24 24" width="24"><g title="puzzle-piece"><path d="M14.25 6.08694C14.25 5.73178 14.4361 5.41076 14.6512 5.1282C14.8721 4.8381 15 4.494 15 4.125C15 3.08947 13.9926 2.25 12.75 2.25C11.5074 2.25 10.5 3.08947 10.5 4.125C10.5 4.494 10.6279 4.8381 10.8488 5.1282C11.064 5.41076 11.25 5.73178 11.25 6.08694V6.08694C11.25 6.44822 10.9542 6.73997 10.593 6.72957C9.18939 6.68914 7.80084 6.58845 6.42989 6.43C6.61626 8.04276 6.72269 9.67987 6.74511 11.3373C6.75007 11.7032 6.45293 12 6.08694 12V12C5.73178 12 5.41076 11.814 5.1282 11.5988C4.8381 11.3779 4.494 11.25 4.125 11.25C3.08947 11.25 2.25 12.2574 2.25 13.5C2.25 14.7426 3.08947 15.75 4.125 15.75C4.494 15.75 4.8381 15.6221 5.1282 15.4012C5.41076 15.186 5.73178 15 6.08694 15V15C6.39613 15 6.64157 15.2608 6.6189 15.5691C6.49306 17.2812 6.27742 18.9682 5.97668 20.6256C7.49458 20.8157 9.03451 20.9348 10.5931 20.9797C10.9542 20.9901 11.2501 20.6983 11.2501 20.337V20.337C11.2501 19.9818 11.0641 19.6608 10.8489 19.3782C10.628 19.0881 10.5001 18.744 10.5001 18.375C10.5001 17.3395 11.5075 16.5 12.7501 16.5C13.9928 16.5 15.0001 17.3395 15.0001 18.375C15.0001 18.744 14.8722 19.0881 14.6513 19.3782C14.4362 19.6608 14.2501 19.9818 14.2501 20.337V20.337C14.2501 20.6699 14.5281 20.9357 14.8605 20.9161C16.6992 20.8081 18.5102 20.5965 20.2876 20.2872C20.5571 18.7389 20.7523 17.1652 20.8696 15.5698C20.8923 15.2611 20.6466 15 20.3371 15V15C19.9819 15 19.6609 15.1861 19.3783 15.4013C19.0882 15.6221 18.7441 15.75 18.3751 15.75C17.3396 15.75 16.5001 14.7427 16.5001 13.5C16.5001 12.2574 17.3396 11.25 18.3751 11.25C18.7441 11.25 19.0882 11.378 19.3783 11.5988C19.6609 11.814 19.9819 12 20.3371 12V12C20.7034 12 21.0008 11.703 20.9959 11.3367C20.9713 9.52413 20.8463 7.73572 20.6261 5.97698C18.7403 6.31916 16.816 6.55115 14.8603 6.66605C14.528 6.68557 14.25 6.41979 14.25 6.08694V6.08694Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">1 Dependant</span>
              </div>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/0.8.11/files/README.md" class="select-none flex items-center justify-between gap-3 bg-grey-50 px-4 py-3 text-sm font-medium text-grey-900 transition-colors dark:bg-grey-700/60 dark:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-code-bracket size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="code-bracket" version="1.1" viewBox="0 0 24 24" width="24"><g title="code-bracket"><path d="M17.25 6.75L22.5 12L17.25 17.25M6.75 17.25L1.5 12L6.75 6.75M14.25 3.75L9.75 20.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">Files</span>
              </div>
              
                <svg aria-hidden="true" class="heroicon heroicon-check size-4 shrink-0 text-primary-default dark:text-white" fill="none" height="24" title="check" version="1.1" viewBox="0 0 24 24" width="24"><g title="check"><path d="M4.5 12.75L10.5 18.75L19.5 5.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
              
            </a>
          
            <a href="/packages/llama_cpp_ex/audit-logs" class="select-none flex items-center justify-between gap-3 px-4 py-3 text-sm font-medium text-grey-600 transition-colors hover:bg-grey-50 hover:text-grey-900 dark:text-grey-200 dark:hover:bg-grey-700/60 dark:hover:text-white">
              <div class="flex min-w-0 items-center gap-3">
                <svg aria-hidden="true" class="heroicon heroicon-clock size-4.5 shrink-0 text-grey-500 dark:text-grey-300" fill="none" height="24" title="clock" version="1.1" viewBox="0 0 24 24" width="24"><g title="clock"><path d="M12 6V12H16.5M21 12C21 16.9706 16.9706 21 12 21C7.02944 21 3 16.9706 3 12C3 7.02944 7.02944 3 12 3C16.9706 3 21 7.02944 21 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
                <span class="truncate ">Activity</span>
              </div>
              
            </a>
          
        </div>
      </details>

      <div id="package-tabs" class="hidden items-center border-b border-grey-200 dark:border-grey-700 overflow-x-auto overflow-y-hidden md:flex">
        
          <a href="/packages/llama_cpp_ex/0.8.11" class="flex items-center gap-1 px-[15px] py-3 text-grey-500 dark:text-grey-300 font-medium hover:text-grey-700 dark:hover:text-grey-200 transition-colors whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-document-text size-4.5" fill="none" height="24" title="document-text" version="1.1" viewBox="0 0 24 24" width="24"><g title="document-text"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M8.25 15H15.75M8.25 18H12M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>Documentation</span>
          </a>
        
          <a href="/packages/llama_cpp_ex/versions" class="flex items-center gap-1 px-[15px] py-3 text-grey-500 dark:text-grey-300 font-medium hover:text-grey-700 dark:hover:text-grey-200 transition-colors whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-tag size-4.5" fill="none" height="24" title="tag" version="1.1" viewBox="0 0 24 24" width="24"><g title="tag"><path d="M9.56802 3H5.25C4.00736 3 3 4.00736 3 5.25V9.56802C3 10.1648 3.23705 10.7371 3.65901 11.159L13.2401 20.7401C13.9388 21.4388 15.0199 21.6117 15.8465 21.0705C17.9271 19.7084 19.7084 17.9271 21.0705 15.8465C21.6117 15.0199 21.4388 13.9388 20.7401 13.2401L11.159 3.65901C10.7371 3.23705 10.1648 3 9.56802 3Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /><path d="M6 6H6.0075V6.0075H6V6Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>107 Versions</span>
          </a>
        
          <a href="/packages/llama_cpp_ex/0.8.11/dependencies" class="flex items-center gap-1 px-[15px] py-3 text-grey-500 dark:text-grey-300 font-medium hover:text-grey-700 dark:hover:text-grey-200 transition-colors whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-cube size-4.5" fill="none" height="24" title="cube" version="1.1" viewBox="0 0 24 24" width="24"><g title="cube"><path d="M21 7.5L12 2.25L3 7.5M21 7.5L12 12.75M21 7.5V16.5L12 21.75M3 7.5L12 12.75M3 7.5V16.5L12 21.75M12 12.75V21.75" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>5 Dependencies</span>
          </a>
        
          <a href="/packages/llama_cpp_ex/dependents" class="flex items-center gap-1 px-[15px] py-3 text-grey-500 dark:text-grey-300 font-medium hover:text-grey-700 dark:hover:text-grey-200 transition-colors whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-puzzle-piece size-4.5" fill="none" height="24" title="puzzle-piece" version="1.1" viewBox="0 0 24 24" width="24"><g title="puzzle-piece"><path d="M14.25 6.08694C14.25 5.73178 14.4361 5.41076 14.6512 5.1282C14.8721 4.8381 15 4.494 15 4.125C15 3.08947 13.9926 2.25 12.75 2.25C11.5074 2.25 10.5 3.08947 10.5 4.125C10.5 4.494 10.6279 4.8381 10.8488 5.1282C11.064 5.41076 11.25 5.73178 11.25 6.08694V6.08694C11.25 6.44822 10.9542 6.73997 10.593 6.72957C9.18939 6.68914 7.80084 6.58845 6.42989 6.43C6.61626 8.04276 6.72269 9.67987 6.74511 11.3373C6.75007 11.7032 6.45293 12 6.08694 12V12C5.73178 12 5.41076 11.814 5.1282 11.5988C4.8381 11.3779 4.494 11.25 4.125 11.25C3.08947 11.25 2.25 12.2574 2.25 13.5C2.25 14.7426 3.08947 15.75 4.125 15.75C4.494 15.75 4.8381 15.6221 5.1282 15.4012C5.41076 15.186 5.73178 15 6.08694 15V15C6.39613 15 6.64157 15.2608 6.6189 15.5691C6.49306 17.2812 6.27742 18.9682 5.97668 20.6256C7.49458 20.8157 9.03451 20.9348 10.5931 20.9797C10.9542 20.9901 11.2501 20.6983 11.2501 20.337V20.337C11.2501 19.9818 11.0641 19.6608 10.8489 19.3782C10.628 19.0881 10.5001 18.744 10.5001 18.375C10.5001 17.3395 11.5075 16.5 12.7501 16.5C13.9928 16.5 15.0001 17.3395 15.0001 18.375C15.0001 18.744 14.8722 19.0881 14.6513 19.3782C14.4362 19.6608 14.2501 19.9818 14.2501 20.337V20.337C14.2501 20.6699 14.5281 20.9357 14.8605 20.9161C16.6992 20.8081 18.5102 20.5965 20.2876 20.2872C20.5571 18.7389 20.7523 17.1652 20.8696 15.5698C20.8923 15.2611 20.6466 15 20.3371 15V15C19.9819 15 19.6609 15.1861 19.3783 15.4013C19.0882 15.6221 18.7441 15.75 18.3751 15.75C17.3396 15.75 16.5001 14.7427 16.5001 13.5C16.5001 12.2574 17.3396 11.25 18.3751 11.25C18.7441 11.25 19.0882 11.378 19.3783 11.5988C19.6609 11.814 19.9819 12 20.3371 12V12C20.7034 12 21.0008 11.703 20.9959 11.3367C20.9713 9.52413 20.8463 7.73572 20.6261 5.97698C18.7403 6.31916 16.816 6.55115 14.8603 6.66605C14.528 6.68557 14.25 6.41979 14.25 6.08694V6.08694Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>1 Dependant</span>
          </a>
        
          <a href="/packages/llama_cpp_ex/0.8.11/files/README.md" class="flex items-center gap-1 px-[15px] py-3 text-grey-900 dark:text-white font-medium border-b-2 border-primary-default dark:border-white -mb-px whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-code-bracket size-4.5" fill="none" height="24" title="code-bracket" version="1.1" viewBox="0 0 24 24" width="24"><g title="code-bracket"><path d="M17.25 6.75L22.5 12L17.25 17.25M6.75 17.25L1.5 12L6.75 6.75M14.25 3.75L9.75 20.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>Files</span>
          </a>
        
          <a href="/packages/llama_cpp_ex/audit-logs" class="flex items-center gap-1 px-[15px] py-3 text-grey-500 dark:text-grey-300 font-medium hover:text-grey-700 dark:hover:text-grey-200 transition-colors whitespace-nowrap">
            <svg aria-hidden="true" class="heroicon heroicon-clock size-4.5" fill="none" height="24" title="clock" version="1.1" viewBox="0 0 24 24" width="24"><g title="clock"><path d="M12 6V12H16.5M21 12C21 16.9706 16.9706 21 12 21C7.02944 21 3 16.9706 3 12C3 7.02944 7.02944 3 12 3C16.9706 3 21 7.02944 21 12Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span>Activity</span>
          </a>
        
      </div>

      

      <div class="">
        
        <div class="flex-1 min-w-0">
          
          <div class="pt-1">
            
    <div class="space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <div class="flex min-w-0 items-center gap-2 font-mono text-xs text-grey-500 dark:text-grey-300">
          <a href="/packages/llama_cpp_ex/0.8.11/files" data-phx-link="patch" data-phx-link-state="push" class="shrink-0 font-semibold text-grey-800 hover:text-primary-600 dark:text-grey-100 dark:hover:text-primary-300">
            llama_cpp_ex
          </a>

            <svg aria-hidden="true" class="heroicon heroicon-chevron-right size-3 shrink-0 text-grey-300" fill="none" height="24" title="chevron-right" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-right"><path d="M8.25 4.5L15.75 12L8.25 19.5" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
            <span class="min-w-0 truncate last:font-semibold last:text-grey-800 dark:last:text-grey-100">
              README.md
            </span>

        </div>

        <div class="flex shrink-0 items-center gap-2">
          <button type="button" phx-click="[[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;],[&quot;opacity-100&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-out&quot;,&quot;duration-300&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}],[&quot;focus_first&quot;,{&quot;to&quot;:&quot;#preview-files-modal-content&quot;}]]" class="inline-flex items-center gap-2 rounded-lg border border-grey-200 bg-white px-3 py-2 text-sm font-medium text-grey-700 shadow-sm transition-colors hover:border-grey-300 hover:bg-grey-50 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-2 dark:border-grey-700 dark:bg-grey-800 dark:text-grey-100 dark:hover:bg-grey-700 lg:hidden">
  <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass size-4" fill="none" height="24" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="24"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Find file
</button>
          <a href="https://repo.hex.pm/preview/llama_cpp_ex/0.8.11/README.md" class="inline-flex items-center gap-2 rounded-lg border border-grey-200 bg-white px-3 py-2 text-sm font-medium text-grey-700 shadow-sm transition-colors hover:border-grey-300 hover:bg-grey-50 dark:border-grey-700 dark:bg-grey-800 dark:text-grey-100 dark:hover:bg-grey-700">
            <svg aria-hidden="true" class="heroicon heroicon-arrow-top-right-on-square size-4" fill="none" height="24" title="arrow-top-right-on-square" version="1.1" viewBox="0 0 24 24" width="24"><g title="arrow-top-right-on-square"><path d="M13.5 6H5.25C4.00736 6 3 7.00736 3 8.25V18.75C3 19.9926 4.00736 21 5.25 21H15.75C16.9926 21 18 19.9926 18 18.75V10.5M7.5 16.5L21 3M21 3L15.75 3M21 3V8.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg> Raw
          </a>
        </div>
      </div>

      <div class="grid min-w-0 items-start gap-4 lg:grid-cols-[16rem_minmax(0,1fr)]">
        <aside id="preview-files-selector" class="hidden min-w-0 lg:block" phx-hook="FileFinder" data-active-path="README.md" data-tree-version="hexpm/llama_cpp_ex/0.8.11" data-tree-id="preview-files-tree" data-file-href-base="/packages/llama_cpp_ex/0.8.11/files" data-children-limit="100" data-sidebar-input="preview-tree-query" data-modal-input="preview-file-query" data-modal-id="preview-files-modal" data-modal-results="preview-files-results">
  <template data-finder-item>
    <li>
      <a href="#" data-phx-link="patch" data-phx-link-state="push" class="flex w-full items-center gap-2 rounded px-2 py-2 text-left font-mono text-xs transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-500 focus-visible:ring-offset-1 text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
        <svg aria-hidden="true" class="heroicon heroicon-document size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
        <span data-name class="truncate"></span>
      </a>
    </li>
  </template>
  <div class="sticky top-4 overflow-hidden rounded-lg border border-grey-200 bg-white dark:border-grey-700 dark:bg-grey-800">
    <div class="border-b border-grey-200 p-3 dark:border-grey-700">
      <form id="preview-tree-search">
        <label for="preview-tree-query" class="sr-only">Find a package file</label>
        <div class="relative">
          <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass pointer-events-none absolute left-3 top-1/2 size-4 -translate-y-1/2 text-grey-400" fill="none" height="24" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="24"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
          <input id="preview-tree-query" type="search" name="query" value="" phx-debounce="100" placeholder="Search files" autocomplete="off" class="w-full rounded-lg border border-grey-200 bg-grey-50 py-2 pl-9 pr-3 text-sm text-grey-900 outline-none transition-colors placeholder:text-grey-400 focus:border-primary-500 dark:border-grey-700 dark:bg-grey-900 dark:text-grey-100">
        </div>
      </form>
      <p class="mt-2 text-[10px] font-medium uppercase tracking-wide text-grey-400 dark:text-grey-300">
        29 files
      </p>
    </div>
    <nav id="preview-files-tree" class="max-h-[70vh] overflow-auto p-2" aria-label="Package files">
      
        
        <div id="preview-files-tree-root-hexpm/llama_cpp_ex/0.8.11" data-tree-container phx-update="ignore">
          
            <template data-tree-file><a href="#" data-phx-link="patch" data-phx-link-state="push" data-path="" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate"></span>
</a></template>
<template data-tree-dir><details data-dir-path="">
  <summary class="flex w-full cursor-pointer list-none items-center gap-1.5 rounded px-2 py-1.5 text-left text-sm font-medium text-grey-700 hover:bg-grey-100 dark:text-grey-200 dark:hover:bg-grey-700/60 [&::-webkit-details-marker]:hidden">
    <svg aria-hidden="true" class="heroicon heroicon-chevron-right size-3.5 shrink-0 transition-transform [details[open]&gt;summary_&amp;]:rotate-90" fill="none" height="24" title="chevron-right" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-right"><path d="M8.25 4.5L15.75 12L8.25 19.5" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <svg aria-hidden="true" class="heroicon heroicon-folder size-4 shrink-0 text-grey-400" fill="none" height="24" title="folder" version="1.1" viewBox="0 0 24 24" width="24"><g title="folder"><path d="M2.25 12.75V12C2.25 10.7574 3.25736 9.75 4.5 9.75H19.5C20.7426 9.75 21.75 10.7574 21.75 12V12.75M13.0607 6.31066L10.9393 4.18934C10.658 3.90804 10.2765 3.75 9.87868 3.75H4.5C3.25736 3.75 2.25 4.75736 2.25 6V18C2.25 19.2426 3.25736 20.25 4.5 20.25H19.5C20.7426 20.25 21.75 19.2426 21.75 18V9C21.75 7.75736 20.7426 6.75 19.5 6.75H14.1213C13.7235 6.75 13.342 6.59197 13.0607 6.31066Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <span data-name class="truncate"></span>
  </summary>
  <div class="ml-3 border-l border-grey-200 pl-2 dark:border-grey-700" data-children>
    
  </div>
</details></template>
<template data-tree-more><button type="button" data-tree-more-button class="flex w-full items-center gap-1.5 rounded px-2 py-1.5 text-left text-xs font-medium text-primary-700 transition-colors hover:bg-grey-100 dark:text-primary-300 dark:hover:bg-grey-700/60">
  <svg aria-hidden="true" class="heroicon heroicon-chevron-down ml-5 size-3.5 shrink-0" fill="none" height="24" title="chevron-down" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-down"><path d="M19.5 8.25L12 15.75L4.5 8.25" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate"></span>
</button></template>
<template data-file-paths>[&quot;.formatter.exs&quot;,&quot;CHANGELOG.md&quot;,&quot;LICENSE&quot;,&quot;Makefile&quot;,&quot;README.md&quot;,&quot;c_src/llama_cpp_ex/llama_nif.cpp&quot;,&quot;c_src/llama_cpp_ex/llama_nif.h&quot;,&quot;checksum.exs&quot;,&quot;lib/llama_cpp_ex.ex&quot;,&quot;lib/llama_cpp_ex/chat.ex&quot;,&quot;lib/llama_cpp_ex/chat_completion.ex&quot;,&quot;lib/llama_cpp_ex/chat_completion_chunk.ex&quot;,&quot;lib/llama_cpp_ex/context.ex&quot;,&quot;lib/llama_cpp_ex/embedding.ex&quot;,&quot;lib/llama_cpp_ex/grammar.ex&quot;,&quot;lib/llama_cpp_ex/hub.ex&quot;,&quot;lib/llama_cpp_ex/model.ex&quot;,&quot;lib/llama_cpp_ex/mtp.ex&quot;,&quot;lib/llama_cpp_ex/nif.ex&quot;,&quot;lib/llama_cpp_ex/sampler.ex&quot;,&quot;lib/llama_cpp_ex/schema.ex&quot;,&quot;lib/llama_cpp_ex/server.ex&quot;,&quot;lib/llama_cpp_ex/server/batch_strategy.ex&quot;,&quot;lib/llama_cpp_ex/server/strategy/balanced.ex&quot;,&quot;lib/llama_cpp_ex/server/strategy/decode_maximal.ex&quot;,&quot;lib/llama_cpp_ex/server/strategy/prefill_priority.ex&quot;,&quot;lib/llama_cpp_ex/thinking.ex&quot;,&quot;lib/llama_cpp_ex/tokenizer.ex&quot;,&quot;mix.exs&quot;]</template>
            <ul class="space-y-0.5">
  
    <li>
      <details data-dir-path="c_src">
  <summary class="flex w-full cursor-pointer list-none items-center gap-1.5 rounded px-2 py-1.5 text-left text-sm font-medium text-grey-700 hover:bg-grey-100 dark:text-grey-200 dark:hover:bg-grey-700/60 [&::-webkit-details-marker]:hidden">
    <svg aria-hidden="true" class="heroicon heroicon-chevron-right size-3.5 shrink-0 transition-transform [details[open]&gt;summary_&amp;]:rotate-90" fill="none" height="24" title="chevron-right" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-right"><path d="M8.25 4.5L15.75 12L8.25 19.5" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <svg aria-hidden="true" class="heroicon heroicon-folder size-4 shrink-0 text-grey-400" fill="none" height="24" title="folder" version="1.1" viewBox="0 0 24 24" width="24"><g title="folder"><path d="M2.25 12.75V12C2.25 10.7574 3.25736 9.75 4.5 9.75H19.5C20.7426 9.75 21.75 10.7574 21.75 12V12.75M13.0607 6.31066L10.9393 4.18934C10.658 3.90804 10.2765 3.75 9.87868 3.75H4.5C3.25736 3.75 2.25 4.75736 2.25 6V18C2.25 19.2426 3.25736 20.25 4.5 20.25H19.5C20.7426 20.25 21.75 19.2426 21.75 18V9C21.75 7.75736 20.7426 6.75 19.5 6.75H14.1213C13.7235 6.75 13.342 6.59197 13.0607 6.31066Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <span data-name class="truncate">c_src</span>
  </summary>
  <div class="ml-3 border-l border-grey-200 pl-2 dark:border-grey-700" data-children>
    
        <ul class="space-y-0.5">
  
</ul>
      
  </div>
</details>
    </li>
    
  
    <li>
      <details data-dir-path="lib">
  <summary class="flex w-full cursor-pointer list-none items-center gap-1.5 rounded px-2 py-1.5 text-left text-sm font-medium text-grey-700 hover:bg-grey-100 dark:text-grey-200 dark:hover:bg-grey-700/60 [&::-webkit-details-marker]:hidden">
    <svg aria-hidden="true" class="heroicon heroicon-chevron-right size-3.5 shrink-0 transition-transform [details[open]&gt;summary_&amp;]:rotate-90" fill="none" height="24" title="chevron-right" version="1.1" viewBox="0 0 24 24" width="24"><g title="chevron-right"><path d="M8.25 4.5L15.75 12L8.25 19.5" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <svg aria-hidden="true" class="heroicon heroicon-folder size-4 shrink-0 text-grey-400" fill="none" height="24" title="folder" version="1.1" viewBox="0 0 24 24" width="24"><g title="folder"><path d="M2.25 12.75V12C2.25 10.7574 3.25736 9.75 4.5 9.75H19.5C20.7426 9.75 21.75 10.7574 21.75 12V12.75M13.0607 6.31066L10.9393 4.18934C10.658 3.90804 10.2765 3.75 9.87868 3.75H4.5C3.25736 3.75 2.25 4.75736 2.25 6V18C2.25 19.2426 3.25736 20.25 4.5 20.25H19.5C20.7426 20.25 21.75 19.2426 21.75 18V9C21.75 7.75736 20.7426 6.75 19.5 6.75H14.1213C13.7235 6.75 13.342 6.59197 13.0607 6.31066Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
    <span data-name class="truncate">lib</span>
  </summary>
  <div class="ml-3 border-l border-grey-200 pl-2 dark:border-grey-700" data-children>
    
        <ul class="space-y-0.5">
  
</ul>
      
  </div>
</details>
    </li>
    
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/.formatter.exs" data-phx-link="patch" data-phx-link-state="push" data-path=".formatter.exs" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">.formatter.exs</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/CHANGELOG.md" data-phx-link="patch" data-phx-link-state="push" data-path="CHANGELOG.md" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">CHANGELOG.md</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/LICENSE" data-phx-link="patch" data-phx-link-state="push" data-path="LICENSE" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">LICENSE</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/Makefile" data-phx-link="patch" data-phx-link-state="push" data-path="Makefile" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">Makefile</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/README.md" data-phx-link="patch" data-phx-link-state="push" data-path="README.md" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">README.md</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/checksum.exs" data-phx-link="patch" data-phx-link-state="push" data-path="checksum.exs" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">checksum.exs</span>
</a>
    </li>
  
    
    <li>
      <a href="/packages/llama_cpp_ex/0.8.11/files/mix.exs" data-phx-link="patch" data-phx-link-state="push" data-path="mix.exs" class="flex items-center gap-1.5 rounded px-2 py-1.5 font-mono text-xs transition-colors text-grey-600 hover:bg-grey-100 hover:text-grey-900 dark:text-grey-300 dark:hover:bg-grey-700/60 dark:hover:text-white aria-[current=page]:bg-primary-50 aria-[current=page]:font-semibold aria-[current=page]:text-primary-700 dark:aria-[current=page]:bg-grey-700 dark:aria-[current=page]:text-white">
  <svg aria-hidden="true" class="heroicon heroicon-document ml-5 size-3.5 shrink-0 text-grey-400" fill="none" height="24" title="document" version="1.1" viewBox="0 0 24 24" width="24"><g title="document"><path d="M19.5 14.25V11.625C19.5 9.76104 17.989 8.25 16.125 8.25H14.625C14.0037 8.25 13.5 7.74632 13.5 7.125V5.625C13.5 3.76104 11.989 2.25 10.125 2.25H8.25M10.5 2.25H5.625C5.00368 2.25 4.5 2.75368 4.5 3.375V20.625C4.5 21.2463 5.00368 21.75 5.625 21.75H18.375C18.9963 21.75 19.5 21.2463 19.5 20.625V11.25C19.5 6.27944 15.4706 2.25 10.5 2.25Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
  <span data-name class="truncate">mix.exs</span>
</a>
    </li>
  
</ul>
          
        </div>
        <div data-results-container class="hidden">
          <ul data-results class="space-y-1"></ul>
          <p data-empty class="hidden px-2 py-8 text-center text-sm text-grey-500 dark:text-grey-300">
            No matching files
          </p>
        </div>
      
    </nav>
  </div>
</aside>

<div id="preview-files-modal" class="fixed inset-0 z-50 hidden " aria-labelledby="preview-files-modal-title">
  
  <div id="preview-files-modal-backdrop" class="fixed inset-0 bg-grey-900/25 dark:bg-grey-950/60 transition-opacity hidden" aria-hidden="true" phx-click="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]">
  </div>

  
  <div class="fixed inset-0 z-10 overflow-y-auto">
    <div class="flex min-h-full items-center justify-center p-4">
      
      <div id="preview-files-modal-content" class="relative w-full bg-white dark:bg-grey-800 border border-grey-200 dark:border-grey-700 rounded-[20px] flex flex-col max-h-[calc(100vh-2rem)] p-6 shadow-[0px_15px_50px_0px_rgba(3,9,19,0.4)] hidden max-w-3xl" role="dialog" aria-modal="true" phx-click-away="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" phx-window-keydown="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" phx-key="escape">
        
        <div class="absolute top-6 right-6">
          <button type="button" class="p-2 rounded transition-colors cursor-pointer text-grey-400 hover:text-grey-700 hover:bg-grey-100 disabled:hover:text-grey-400 disabled:hover:bg-transparent dark:text-grey-300 dark:hover:text-grey-100 dark:hover:bg-grey-800 dark:disabled:hover:text-grey-300 disabled:opacity-50 disabled:cursor-not-allowed " phx-click="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#preview-files-modal-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" aria-label="Close modal">
  <svg aria-hidden="true" class="heroicon heroicon-x-mark" fill="none" height="16" title="x-mark" version="1.1" viewBox="0 0 24 24" width="16"><g title="x-mark"><path d="M6 18L18 6M6 6L18 18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
</button>
        </div>

        
        
          <div class="mb-4 pr-10">
            
              <h2 id="preview-files-modal-title" class="text-lg font-semibold text-grey-900 dark:text-white">
                Package files
              </h2>
            
          </div>
        

        
        <div class="flex-1 overflow-y-auto p-1.5">
          
  <form id="preview-file-finder" class="mb-3">
    <label for="preview-file-query" class="sr-only">Find a package file</label>
    <div class="relative">
      <svg aria-hidden="true" class="heroicon heroicon-magnifying-glass pointer-events-none absolute left-3 top-1/2 size-4 -translate-y-1/2 text-grey-400" fill="none" height="24" title="magnifying-glass" version="1.1" viewBox="0 0 24 24" width="24"><g title="magnifying-glass"><path d="M21 21L15.8033 15.8033M15.8033 15.8033C17.1605 14.4461 18 12.5711 18 10.5C18 6.35786 14.6421 3 10.5 3C6.35786 3 3 6.35786 3 10.5C3 14.6421 6.35786 18 10.5 18C12.5711 18 14.4461 17.1605 15.8033 15.8033Z" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
      <input id="preview-file-query" type="search" name="query" value="" phx-debounce="100" placeholder="Find a file by path…" autocomplete="off" class="w-full rounded-lg border border-grey-200 bg-grey-50 py-2.5 pl-9 pr-3 font-mono text-sm text-grey-900 outline-none transition-colors placeholder:text-grey-400 focus:border-primary-500 dark:border-grey-700 dark:bg-grey-900 dark:text-grey-100">
    </div>
  </form>

  <nav id="preview-files-results" class="max-h-[60vh] overflow-auto" aria-label="Find a package file">
    
      <ul data-results class="space-y-1"></ul>
      <p data-empty class="hidden px-2 py-8 text-center text-sm text-grey-500 dark:text-grey-300">
        No matching files
      </p>
    
  </nav>

        </div>

        
        
      </div>
    </div>
  </div>
</div>

        <section class="min-w-0 overflow-hidden rounded-lg border border-grey-200 bg-white dark:border-grey-700 dark:bg-grey-800">
          <header class="flex items-center justify-between gap-3 border-b border-grey-200 bg-grey-50 px-4 py-3 dark:border-grey-700 dark:bg-grey-900">
            <h2 class="m-0 min-w-0 truncate font-mono text-sm font-semibold text-grey-800 dark:text-grey-100">
              README.md
            </h2>
          </header>

          <div id="preview-source" class="preview-source overflow-auto" phx-hook="LineHighlight">
            <pre class="lumis"><code class="language-markdown" translate="no" tabindex="0"><span class="l-line" data-line="1"><span class="l-markup-heading-1"># LlamaCppEx</span></span>
<span class="l-line" data-line="2"></span>
<span class="l-line" data-line="3"><span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-link">![</span><span class="l-markup-link-label">Precompile NIFs</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/nyo16/llama_cpp_ex/actions/workflows/precompile.yml/badge.svg</span><span class="l-markup-link">)</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/nyo16/llama_cpp_ex/actions/workflows/precompile.yml</span><span class="l-markup-link">)</span></span>
<span class="l-line" data-line="4"><span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-link">![</span><span class="l-markup-link-label">CI</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/nyo16/llama_cpp_ex/actions/workflows/ci.yml/badge.svg</span><span class="l-markup-link">)</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/nyo16/llama_cpp_ex/actions/workflows/ci.yml</span><span class="l-markup-link">)</span></span>
<span class="l-line" data-line="5"></span>
<span class="l-line" data-line="6">Elixir bindings for <span class="l-markup-link">[</span><span class="l-markup-link-label">llama.cpp</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/ggml-org/llama.cpp</span><span class="l-markup-link">)</span> — run LLMs locally with Metal, CUDA, Vulkan, or CPU acceleration.</span>
<span class="l-line" data-line="7"></span>
<span class="l-line" data-line="8">Built with C++ NIFs using <span class="l-markup-link">[</span><span class="l-markup-link-label">fine</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/elixir-nx/fine</span><span class="l-markup-link">)</span> for ergonomic resource management and <span class="l-markup-link">[</span><span class="l-markup-link-label">elixir_make</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://hex.pm/packages/elixir_make</span><span class="l-markup-link">)</span> for the build system.</span>
<span class="l-line" data-line="9"></span>
<span class="l-line" data-line="10"><span class="l-markup-heading-2">## Features</span></span>
<span class="l-line" data-line="11"></span>
<span class="l-line" data-line="12"><span class="l-markup-list">- </span>Load and run GGUF models directly from Elixir</span>
<span class="l-line" data-line="13"><span class="l-markup-list">- </span><span class="l-markup-strong">**HuggingFace Hub integration**</span> — search, list, and download GGUF models</span>
<span class="l-line" data-line="14"><span class="l-markup-list">- </span>GPU acceleration: Metal (macOS), CUDA (NVIDIA), Vulkan, or CPU</span>
<span class="l-line" data-line="15"><span class="l-markup-list">- </span>Streaming token generation via lazy <span class="l-markup-raw">`Stream`</span></span>
<span class="l-line" data-line="16"><span class="l-markup-list">- </span>Jinja chat templates with <span class="l-markup-raw">`enable_thinking`</span> support (Qwen3, Qwen3.5, etc.)</span>
<span class="l-line" data-line="17"><span class="l-markup-list">- </span>RAII resource management — models, contexts, and samplers are garbage collected by the BEAM</span>
<span class="l-line" data-line="18"><span class="l-markup-list">- </span>Configurable sampling: temperature, top-k, top-p, min-p, repetition penalty, frequency &amp; presence penalty</span>
<span class="l-line" data-line="19"><span class="l-markup-list">- </span>Embedding generation with L2 normalization</span>
<span class="l-line" data-line="20"><span class="l-markup-list">- </span>Grammar-constrained generation (GBNF)</span>
<span class="l-line" data-line="21"><span class="l-markup-list">- </span>Structured output via JSON Schema (auto-converted to GBNF grammar)</span>
<span class="l-line" data-line="22"><span class="l-markup-list">- </span>Optional Ecto schema to JSON Schema conversion</span>
<span class="l-line" data-line="23"><span class="l-markup-list">- </span>Continuous batching server for concurrent inference</span>
<span class="l-line" data-line="24"><span class="l-markup-list">- </span><span class="l-markup-strong">**Multi-Token Prediction (MTP) speculative decoding**</span> — ~2x token-generation speedup on Qwen 3.6 with live acceptance-rate stats</span>
<span class="l-line" data-line="25"><span class="l-markup-list">- </span><span class="l-markup-strong">**Prefix caching**</span> — same-slot KV cache reuse for multi-turn chat (1.23x faster)</span>
<span class="l-line" data-line="26"><span class="l-markup-list">- </span><span class="l-markup-strong">**Pluggable batching strategies**</span> — DecodeMaximal, PrefillPriority, Balanced</span>
<span class="l-line" data-line="27"><span class="l-markup-list">- </span><span class="l-markup-strong">**Pre-tokenized API**</span> — tokenize outside the GenServer for lower contention</span>
<span class="l-line" data-line="28"><span class="l-markup-list">- </span>Telemetry integration for observability</span>
<span class="l-line" data-line="29"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="30"><span class="l-markup-heading-2">## Installation</span></span>
<span class="l-line" data-line="31"></span>
<span class="l-line" data-line="32">Add <span class="l-markup-raw">`llama_cpp_ex`</span> to your list of dependencies in <span class="l-markup-raw">`mix.exs`</span>:</span>
<span class="l-line" data-line="33"></span>
<span class="l-line" data-line="34"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="35"><span class="l-markup-raw-block"><span class="l-keyword-function"><span class="l-punctuation-special"></span>def</span> <span class="l-function">deps</span> <span class="l-keyword">do</span></span></span>
<span class="l-line" data-line="36"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="37"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:llama_cpp_ex</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;~&gt; 0.7.5&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="38"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">]</span></span></span>
<span class="l-line" data-line="39"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>end</span></span></span>
<span class="l-line" data-line="40"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="41"></span>
<span class="l-line" data-line="42"><span class="l-markup-heading-3">### Prerequisites</span></span>
<span class="l-line" data-line="43"></span>
<span class="l-line" data-line="44"><span class="l-markup-list">- </span>C++17 compiler (GCC, Clang, or MSVC)</span>
<span class="l-line" data-line="45"><span class="l-markup-list">- </span>CMake 3.14+</span>
<span class="l-line" data-line="46"><span class="l-markup-list">- </span>Git (for the llama.cpp submodule)</span>
<span class="l-line" data-line="47"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="48"><span class="l-markup-heading-3">### Backend Selection</span></span>
<span class="l-line" data-line="49"></span>
<span class="l-line" data-line="50"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">bash</span></span></span></span>
<span class="l-line" data-line="51"><span class="l-markup-raw-block"><span class="l-function-call"><span class="l-punctuation-special"></span>mix</span> <span class="l-variable-parameter">compile</span>                        <span class="l-comment"># Auto-detect (Metal on macOS, CUDA if nvcc found, else CPU)</span></span></span>
<span class="l-line" data-line="52"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_BACKEND</span><span class="l-operator">=</span><span class="l-string">metal</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">compile</span>    <span class="l-comment"># Apple Silicon GPU</span></span></span>
<span class="l-line" data-line="53"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_BACKEND</span><span class="l-operator">=</span><span class="l-string">cuda</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">compile</span>     <span class="l-comment"># NVIDIA GPU</span></span></span>
<span class="l-line" data-line="54"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_BACKEND</span><span class="l-operator">=</span><span class="l-string">vulkan</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">compile</span>   <span class="l-comment"># Vulkan</span></span></span>
<span class="l-line" data-line="55"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_BACKEND</span><span class="l-operator">=</span><span class="l-string">cpu</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">compile</span>      <span class="l-comment"># CPU only</span></span></span>
<span class="l-line" data-line="56"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="57"></span>
<span class="l-line" data-line="58">Power users can pass arbitrary CMake flags:</span>
<span class="l-line" data-line="59"></span>
<span class="l-line" data-line="60"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">bash</span></span></span></span>
<span class="l-line" data-line="61"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_CMAKE_ARGS</span><span class="l-operator">=</span><span class="l-string">&quot;-DGGML_CUDA_FORCE_CUBLAS=ON&quot;</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">compile</span></span></span>
<span class="l-line" data-line="62"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="63"></span>
<span class="l-line" data-line="64"><span class="l-markup-heading-2">## Quick Start</span></span>
<span class="l-line" data-line="65"></span>
<span class="l-line" data-line="66"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="67"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Initialize the backend (once per application)</span></span></span>
<span class="l-line" data-line="68"><span class="l-markup-raw-block"><span class="l-string-special-symbol"><span class="l-punctuation-special"></span>:ok</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="69"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="70"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Load a GGUF model (use n_gpu_layers: -1 to offload all layers to GPU)</span></span></span>
<span class="l-line" data-line="71"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">model</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">load_model</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;path/to/model.gguf&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-operator">-</span><span class="l-number">1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="72"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="73"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Generate text</span></span></span>
<span class="l-line" data-line="74"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Once upon a time&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">200</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.8</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="75"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="76"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Stream tokens</span></span></span>
<span class="l-line" data-line="77"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>model</span></span></span>
<span class="l-line" data-line="78"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Tell me a story&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">500</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="79"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="80"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="81"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Chat with template</span></span></span>
<span class="l-line" data-line="82"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">reply</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="83"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;system&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;You are a helpful assistant.&quot;</span><span class="l-punctuation-bracket">}</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="84"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;What is Elixir?&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="85"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">200</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="86"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="87"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Chat with thinking disabled (Qwen3/3.5 and similar models)</span></span></span>
<span class="l-line" data-line="88"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">reply</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="89"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;What is 2+2?&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="90"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">64</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">enable_thinking: </span><span class="l-boolean">false</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="91"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="92"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Stream a chat response</span></span></span>
<span class="l-line" data-line="93"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>model</span></span></span>
<span class="l-line" data-line="94"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">stream_chat</span><span class="l-punctuation-bracket">([</span></span></span>
<span class="l-line" data-line="95"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Explain pattern matching in Elixir.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="96"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">500</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="97"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="98"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="99"></span>
<span class="l-line" data-line="100"><span class="l-markup-heading-2">## HuggingFace Hub</span></span>
<span class="l-line" data-line="101"></span>
<span class="l-line" data-line="102">Download GGUF models directly from HuggingFace Hub. Requires the optional <span class="l-markup-raw">`:req`</span> dependency:</span>
<span class="l-line" data-line="103"></span>
<span class="l-line" data-line="104"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="105"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:req</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;~&gt; 0.5&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="106"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="107"></span>
<span class="l-line" data-line="108"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="109"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Search for GGUF models</span></span></span>
<span class="l-line" data-line="110"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">models</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Hub</span><span class="l-operator">.</span><span class="l-function-call">search</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;qwen3 gguf&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">limit: </span><span class="l-number">5</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="111"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="112"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># List GGUF files in a repository</span></span></span>
<span class="l-line" data-line="113"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">files</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Hub</span><span class="l-operator">.</span><span class="l-function-call">list_gguf_files</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Qwen/Qwen3-0.6B-GGUF&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="114"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="115"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Download (cached locally in ~/.cache/llama_cpp_ex/models/)</span></span></span>
<span class="l-line" data-line="116"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">path</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Hub</span><span class="l-operator">.</span><span class="l-function-call">download</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Qwen/Qwen3-0.6B-GGUF&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Qwen3-0.6B-Q8_0.gguf&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="117"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="118"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Or download + load in one step</span></span></span>
<span class="l-line" data-line="119"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">model</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">load_model_from_hub</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="120"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string">&quot;Qwen/Qwen3-0.6B-GGUF&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Qwen3-0.6B-Q8_0.gguf&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="121"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-operator">-</span><span class="l-number">1</span></span></span>
<span class="l-line" data-line="122"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="123"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="124"></span>
<span class="l-line" data-line="125">For private/gated models, set <span class="l-markup-raw">`HF_TOKEN`</span> or pass <span class="l-markup-raw">`token: &quot;hf_...&quot;`</span>. Set <span class="l-markup-raw">`LLAMA_OFFLINE=1`</span> for offline-only cached access.</span>
<span class="l-line" data-line="126"></span>
<span class="l-line" data-line="127"><span class="l-markup-heading-2">## Structured Output (JSON Schema)</span></span>
<span class="l-line" data-line="128"></span>
<span class="l-line" data-line="129">Constrain model output to valid JSON matching a schema. Pass <span class="l-markup-raw">`:json_schema`</span> to any generate or chat function — the schema is automatically converted to a GBNF grammar via llama.cpp&#39;s built-in converter.</span>
<span class="l-line" data-line="130"></span>
<span class="l-line" data-line="131"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="132"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>schema</span> <span class="l-operator">=</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span></span></span>
<span class="l-line" data-line="133"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string">&quot;type&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-string">&quot;object&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="134"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string">&quot;properties&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span></span></span>
<span class="l-line" data-line="135"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string">&quot;name&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string">&quot;type&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-string">&quot;string&quot;</span><span class="l-punctuation-bracket">}</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="136"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string">&quot;age&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string">&quot;type&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-string">&quot;integer&quot;</span><span class="l-punctuation-bracket">}</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="137"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string">&quot;hobbies&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string">&quot;type&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-string">&quot;array&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;items&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string">&quot;type&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-string">&quot;string&quot;</span><span class="l-punctuation-bracket">}}</span></span></span>
<span class="l-line" data-line="138"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">}</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="139"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string">&quot;required&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-punctuation-bracket">[</span><span class="l-string">&quot;name&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;age&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;hobbies&quot;</span><span class="l-punctuation-bracket">]</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="140"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string">&quot;additionalProperties&quot;</span> <span class="l-operator">=&gt;</span> <span class="l-boolean">false</span></span></span>
<span class="l-line" data-line="141"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>}</span></span></span>
<span class="l-line" data-line="142"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="143"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Works with generate</span></span></span>
<span class="l-line" data-line="144"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">json</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Generate a person:&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="145"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">json_schema: </span><span class="l-variable">schema</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="146"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># =&gt; &quot;{\&quot;name\&quot;: \&quot;Alice\&quot;, \&quot;age\&quot;: 30, \&quot;hobbies\&quot;: [\&quot;reading\&quot;, \&quot;hiking\&quot;]}&quot;</span></span></span>
<span class="l-line" data-line="147"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="148"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Works with chat</span></span></span>
<span class="l-line" data-line="149"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">json</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="150"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Generate a person named Bob who is 25.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="151"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">json_schema: </span><span class="l-variable">schema</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="152"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="153"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Works with streaming</span></span></span>
<span class="l-line" data-line="154"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>model</span></span></span>
<span class="l-line" data-line="155"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Generate a person:&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">json_schema: </span><span class="l-variable">schema</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="156"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="157"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="158"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Works with chat completions</span></span></span>
<span class="l-line" data-line="159"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">completion</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat_completion</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="160"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Generate a person.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="161"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">json_schema: </span><span class="l-variable">schema</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="162"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="163"></span>
<span class="l-line" data-line="164"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span><span class="l-markup-strong">**Tip:**</span> Set <span class="l-markup-raw">`&quot;additionalProperties&quot; =&gt; false`</span> in your schema to produce a tighter grammar</span></span>
<span class="l-line" data-line="165"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span>that avoids potential issues with the grammar sampler.</span></span>
<span class="l-line" data-line="166"></span>
<span class="l-line" data-line="167"><span class="l-markup-heading-3">### Manual Grammar Conversion</span></span>
<span class="l-line" data-line="168"></span>
<span class="l-line" data-line="169">You can also convert the schema to GBNF manually for more control:</span>
<span class="l-line" data-line="170"></span>
<span class="l-line" data-line="171"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="172"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">gbnf</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Grammar</span><span class="l-operator">.</span><span class="l-function-call">from_json_schema</span><span class="l-punctuation-bracket">(</span><span class="l-variable">schema</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="173"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-variable">gbnf</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="174"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># root ::= &quot;{&quot; space name-kv &quot;,&quot; space age-kv &quot;,&quot; space hobbies-kv &quot;}&quot; space</span></span></span>
<span class="l-line" data-line="175"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># ...</span></span></span>
<span class="l-line" data-line="176"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="177"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Use the grammar directly</span></span></span>
<span class="l-line" data-line="178"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">json</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Generate a person:&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">grammar: </span><span class="l-variable">gbnf</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="179"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="180"></span>
<span class="l-line" data-line="181"><span class="l-markup-heading-3">### Ecto Schema Integration</span></span>
<span class="l-line" data-line="182"></span>
<span class="l-line" data-line="183">Convert Ecto schema modules to JSON Schema automatically (requires <span class="l-markup-raw">`{:ecto, &quot;~&gt; 3.0&quot;}`</span> — optional dependency):</span>
<span class="l-line" data-line="184"></span>
<span class="l-line" data-line="185"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="186"><span class="l-markup-raw-block"><span class="l-keyword-function"><span class="l-punctuation-special"></span>defmodule</span> <span class="l-module">MyApp.Person</span> <span class="l-keyword-function">do</span></span></span>
<span class="l-line" data-line="187"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-keyword">use</span> <span class="l-module">Ecto.Schema</span></span></span>
<span class="l-line" data-line="188"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="189"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-function-call">embedded_schema</span> <span class="l-keyword">do</span></span></span>
<span class="l-line" data-line="190"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-function-call">field</span> <span class="l-string-special-symbol">:name</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">:string</span></span></span>
<span class="l-line" data-line="191"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-function-call">field</span> <span class="l-string-special-symbol">:age</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">:integer</span></span></span>
<span class="l-line" data-line="192"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-function-call">field</span> <span class="l-string-special-symbol">:active</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">:boolean</span></span></span>
<span class="l-line" data-line="193"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-function-call">field</span> <span class="l-string-special-symbol">:tags</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:array</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">:string</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="194"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-keyword">end</span></span></span>
<span class="l-line" data-line="195"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>end</span></span></span>
<span class="l-line" data-line="196"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="197"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Ecto schema -&gt; JSON Schema -&gt; constrained generation</span></span></span>
<span class="l-line" data-line="198"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>schema</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Schema</span><span class="l-operator">.</span><span class="l-function-call">to_json_schema</span><span class="l-punctuation-bracket">(</span><span class="l-module">MyApp.Person</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="199"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># =&gt; %{&quot;type&quot; =&gt; &quot;object&quot;, &quot;properties&quot; =&gt; %{&quot;name&quot; =&gt; %{&quot;type&quot; =&gt; &quot;string&quot;}, ...}, ...}</span></span></span>
<span class="l-line" data-line="200"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="201"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">json</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="202"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Generate a person.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="203"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">json_schema: </span><span class="l-variable">schema</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="204"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="205"></span>
<span class="l-line" data-line="206">Supported Ecto types: <span class="l-markup-raw">`:string`</span>, <span class="l-markup-raw">`:integer`</span>, <span class="l-markup-raw">`:float`</span>, <span class="l-markup-raw">`:decimal`</span>, <span class="l-markup-raw">`:boolean`</span>, <span class="l-markup-raw">`:map`</span>, <span class="l-markup-raw">`{:array, inner}`</span>, <span class="l-markup-raw">`:date`</span>, <span class="l-markup-raw">`:utc_datetime`</span>, <span class="l-markup-raw">`:naive_datetime`</span>, and embedded schemas (<span class="l-markup-raw">`embeds_one`</span>/<span class="l-markup-raw">`embeds_many`</span>). Fields <span class="l-markup-raw">`:id`</span>, <span class="l-markup-raw">`:inserted_at`</span>, and <span class="l-markup-raw">`:updated_at`</span> are excluded automatically.</span>
<span class="l-line" data-line="207"></span>
<span class="l-line" data-line="208"><span class="l-markup-heading-2">## Lower-level API</span></span>
<span class="l-line" data-line="209"></span>
<span class="l-line" data-line="210">For fine-grained control over the inference pipeline:</span>
<span class="l-line" data-line="211"></span>
<span class="l-line" data-line="212"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="213"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Tokenize</span></span></span>
<span class="l-line" data-line="214"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Tokenizer</span><span class="l-operator">.</span><span class="l-function-call">encode</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Hello world&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="215"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Tokenizer</span><span class="l-operator">.</span><span class="l-function-call">decode</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="216"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="217"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Create context and sampler separately</span></span></span>
<span class="l-line" data-line="218"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">ctx</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Context</span><span class="l-operator">.</span><span class="l-function-call">create</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">4096</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="219"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">sampler</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Sampler</span><span class="l-operator">.</span><span class="l-function-call">create</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.7</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.9</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="220"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="221"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Run generation with your own context</span></span></span>
<span class="l-line" data-line="222"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Tokenizer</span><span class="l-operator">.</span><span class="l-function-call">encode</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;The answer is&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="223"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Context</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">ctx</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">sampler</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">100</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="224"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="225"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Model introspection</span></span></span>
<span class="l-line" data-line="226"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Model</span><span class="l-operator">.</span><span class="l-function-call">desc</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-bracket">)</span>          <span class="l-comment"># &quot;llama 7B Q4_K - Medium&quot;</span></span></span>
<span class="l-line" data-line="227"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Model</span><span class="l-operator">.</span><span class="l-function-call">n_params</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-bracket">)</span>      <span class="l-comment"># 6_738_415_616</span></span></span>
<span class="l-line" data-line="228"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Model</span><span class="l-operator">.</span><span class="l-function-call">chat_template</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-bracket">)</span> <span class="l-comment"># &quot;&lt;|im_start|&gt;...&quot;</span></span></span>
<span class="l-line" data-line="229"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Tokenizer</span><span class="l-operator">.</span><span class="l-function-call">vocab_size</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-bracket">)</span> <span class="l-comment"># 32000</span></span></span>
<span class="l-line" data-line="230"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="231"></span>
<span class="l-line" data-line="232"><span class="l-markup-heading-2">## Server (Continuous Batching)</span></span>
<span class="l-line" data-line="233"></span>
<span class="l-line" data-line="234">For concurrent inference, <span class="l-markup-raw">`LlamaCppEx.Server`</span> manages a shared model/context with a slot pool and continuous batching:</span>
<span class="l-line" data-line="235"></span>
<span class="l-line" data-line="236"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="237"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">server</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">start_link</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="238"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">model_path: </span><span class="l-string">&quot;model.gguf&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="239"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-operator">-</span><span class="l-number">1</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="240"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_parallel: </span><span class="l-number">4</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="241"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">8192</span></span></span>
<span class="l-line" data-line="242"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="243"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="244"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Synchronous</span></span></span>
<span class="l-line" data-line="245"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">server</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Once upon a time&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">100</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="246"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="247"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Streaming</span></span></span>
<span class="l-line" data-line="248"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-variable">server</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Tell me a story&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">200</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="249"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="250"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="251"></span>
<span class="l-line" data-line="252">Multiple callers are batched into a single forward pass per tick, improving throughput under load.</span>
<span class="l-line" data-line="253"></span>
<span class="l-line" data-line="254"><span class="l-markup-heading-3">### Prefix Caching</span></span>
<span class="l-line" data-line="255"></span>
<span class="l-line" data-line="256">The server caches KV state between requests on the same slot. Multi-turn chat benefits automatically — the system prompt and prior turns aren&#39;t recomputed:</span>
<span class="l-line" data-line="257"></span>
<span class="l-line" data-line="258"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="259"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">server</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">start_link</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="260"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">model_path: </span><span class="l-string">&quot;model.gguf&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="261"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_parallel: </span><span class="l-number">4</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="262"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">cache_prompt: </span><span class="l-boolean">true</span>  <span class="l-comment"># opt-in (default: false)</span></span></span>
<span class="l-line" data-line="263"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="264"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="265"></span>
<span class="l-line" data-line="266">Benchmark: <span class="l-markup-strong">**1.23x faster**</span> for multi-turn conversations (487ms vs 597ms per 4-turn exchange).</span>
<span class="l-line" data-line="267"></span>
<span class="l-line" data-line="268"><span class="l-markup-heading-3">### Batching Strategies</span></span>
<span class="l-line" data-line="269"></span>
<span class="l-line" data-line="270">Choose how the token budget is split between generation and prompt processing:</span>
<span class="l-line" data-line="271"></span>
<span class="l-line" data-line="272"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="273"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Default: generation latency optimized</span></span></span>
<span class="l-line" data-line="274"><span class="l-markup-raw-block"><span class="l-function-call"><span class="l-punctuation-special"></span>batch_strategy</span>: L<span class="l-variable">lamaCppEx</span><span class="l-operator">.</span><span class="l-module">Server.Strategy.DecodeMaximal</span></span></span>
<span class="l-line" data-line="275"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="276"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Throughput optimized (batch processing)</span></span></span>
<span class="l-line" data-line="277"><span class="l-markup-raw-block"><span class="l-function-call"><span class="l-punctuation-special"></span>batch_strategy</span>: L<span class="l-variable">lamaCppEx</span><span class="l-operator">.</span><span class="l-module">Server.Strategy.PrefillPriority</span></span></span>
<span class="l-line" data-line="278"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="279"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Fair split (mixed workloads)</span></span></span>
<span class="l-line" data-line="280"><span class="l-markup-raw-block"><span class="l-function-call"><span class="l-punctuation-special"></span>batch_strategy</span>: L<span class="l-variable">lamaCppEx</span><span class="l-operator">.</span><span class="l-module">Server.Strategy.Balanced</span></span></span>
<span class="l-line" data-line="281"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="282"></span>
<span class="l-line" data-line="283"><span class="l-markup-heading-3">### Pre-Tokenized API</span></span>
<span class="l-line" data-line="284"></span>
<span class="l-line" data-line="285">Tokenize outside the GenServer to reduce contention under concurrent load:</span>
<span class="l-line" data-line="286"></span>
<span class="l-line" data-line="287"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="288"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>model</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">get_model</span><span class="l-punctuation-bracket">(</span><span class="l-variable">server</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="289"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Tokenizer</span><span class="l-operator">.</span><span class="l-function-call">encode</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">prompt</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="290"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">generate_tokens</span><span class="l-punctuation-bracket">(</span><span class="l-variable">server</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">tokens</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">100</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="291"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="292"></span>
<span class="l-line" data-line="293"><span class="l-markup-heading-3">### llama.cpp Optimizations</span></span>
<span class="l-line" data-line="294"></span>
<span class="l-line" data-line="295">Pass llama.cpp optimization parameters directly:</span>
<span class="l-line" data-line="296"></span>
<span class="l-line" data-line="297"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="298"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">server</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">start_link</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="299"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">model_path: </span><span class="l-string">&quot;model.gguf&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="300"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_parallel: </span><span class="l-number">8</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="301"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">32768</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="302"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="303"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-comment"># KV cache quantization — 2x memory savings, identical output</span></span></span>
<span class="l-line" data-line="304"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">type_k: :q8_0</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="305"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">type_v: :q8_0</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="306"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="307"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-comment"># Flash attention — faster prefill</span></span></span>
<span class="l-line" data-line="308"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">flash_attn: :enabled</span></span></span>
<span class="l-line" data-line="309"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="310"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="311"></span>
<span class="l-line" data-line="312">These also work with the high-level API:</span>
<span class="l-line" data-line="313"></span>
<span class="l-line" data-line="314"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="315"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Hello&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="316"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">256</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="317"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">type_k: :q8_0</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="318"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">type_v: :q8_0</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="319"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">flash_attn: :enabled</span></span></span>
<span class="l-line" data-line="320"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="321"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="322"></span>
<span class="l-line" data-line="323">See <span class="l-markup-link">[</span><span class="l-markup-link-label">Performance Guide</span><span class="l-markup-link">](</span><span class="l-markup-link-url">docs/performance.md</span><span class="l-markup-link">)</span> for all available parameters including RoPE context extension, GPU offload control, attention type, and more.</span>
<span class="l-line" data-line="324"></span>
<span class="l-line" data-line="325"><span class="l-markup-heading-2">## Speculative decoding (MTP)</span></span>
<span class="l-line" data-line="326"></span>
<span class="l-line" data-line="327">Multi-Token Prediction speculative decoding (upstream PR <span class="l-markup-link">[</span><span class="l-markup-link-label">#22673</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/ggml-org/llama.cpp/pull/22673</span><span class="l-markup-link">)</span>) drafts several tokens at once via a head shipped inside the same GGUF as the target model. Upstream llama-server reports ~2x speedup at ~75% draft acceptance on Qwen 3.6.</span>
<span class="l-line" data-line="328"></span>
<span class="l-line" data-line="329"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span><span class="l-markup-strong">**Performance note: Apple Silicon.**</span> The upstream 2× claim is from NVIDIA datacenter GPUs, where a batched verify decode costs ~1.2× a single-token decode. On Apple Silicon (Metal), a 4-wide verify costs ~2.4× a single decode, which cancels MTP&#39;s iteration savings. We measured upstream&#39;s own <span class="l-markup-raw">`llama-server --spec-type draft-mtp`</span> on M1 Max: <span class="l-markup-strong">**39.80 tok/s with MTP vs 39.14 tok/s plain**</span> on Qwen 3.6 35B-A3B (1.02×) — i.e. effectively zero speedup from the reference implementation itself. This matches the pattern in upstream <span class="l-markup-link">[</span><span class="l-markup-link-label">#23011</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/ggml-org/llama.cpp/issues/23011</span><span class="l-markup-link">)</span>; a Metal MTP optimization is tracked in <span class="l-markup-link">[</span><span class="l-markup-link-label">#23114</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://github.com/ggml-org/llama.cpp/pull/23114</span><span class="l-markup-link">)</span>.</span></span>
<span class="l-line" data-line="330"><span class="l-markup-quote"><span class="l-punctuation-special">&gt;</span></span></span>
<span class="l-line" data-line="331"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span><span class="l-markup-strong">**Tuning for Apple Silicon:**</span> use <span class="l-markup-raw">`n_draft: 1`</span>. With one draft per iteration the verify batch is only 2-wide (much cheaper on Metal) and acceptance jumps to ~79% on Qwen 3.6 35B-A3B. Our measurements on M1 Max with <span class="l-markup-raw">`n_draft: 1`</span>:</span></span>
<span class="l-line" data-line="332"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span><span class="l-markup-list">- </span>Qwen 3.6 35B-A3B-MTP (hybrid MoE): plain 39.5 → MTP <span class="l-markup-strong">**44.0 tok/s (1.11×)**</span></span></span>
<span class="l-line" data-line="333"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span><span class="l-markup-list">- </span>Qwen 3.6 27B (dense): plain 10.7 → MTP <span class="l-markup-strong">**10.6 tok/s (~1.0×, neutral)**</span></span></span>
<span class="l-line" data-line="334"><span class="l-markup-quote"><span class="l-punctuation-special">&gt;</span></span></span>
<span class="l-line" data-line="335"><span class="l-markup-quote"><span class="l-punctuation-special">&gt; </span>Larger <span class="l-markup-raw">`n_draft`</span> hurts on Metal because verify cost grows faster than acceptance benefit. On NVIDIA, <span class="l-markup-raw">`n_draft: 3`</span> is the right default — that&#39;s what the upstream 2× number assumes.</span></span>
<span class="l-line" data-line="336"></span>
<span class="l-line" data-line="337"><span class="l-markup-heading-3">### Models with MTP heads</span></span>
<span class="l-line" data-line="338"></span>
<span class="l-line" data-line="339"><span class="l-markup-list">- </span><span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-raw">`ggml-org/Qwen3.6-35B-A3B-MTP-GGUF`</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-MTP-GGUF</span><span class="l-markup-link">)</span> (recommended: <span class="l-markup-raw">`Q4_K_M`</span>, ~21 GB)</span>
<span class="l-line" data-line="340"><span class="l-markup-list">- </span><span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-raw">`ggml-org/Qwen3.6-27B-MTP-GGUF`</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://huggingface.co/ggml-org/Qwen3.6-27B-MTP-GGUF</span><span class="l-markup-link">)</span></span>
<span class="l-line" data-line="341"><span class="l-markup-list">- </span><span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-raw">`unsloth/Qwen3.6-35B-A3B-MTP-GGUF`</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF</span><span class="l-markup-link">)</span></span>
<span class="l-line" data-line="342"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="343">A regular (non-MTP) Qwen 3.6 quant will fail at <span class="l-markup-raw">`LlamaCppEx.MTP.init/2`</span> — the GGUF must contain <span class="l-markup-raw">`mtp-*`</span> tensors.</span>
<span class="l-line" data-line="344"></span>
<span class="l-line" data-line="345"><span class="l-markup-heading-3">### Usage</span></span>
<span class="l-line" data-line="346"></span>
<span class="l-line" data-line="347"><span class="l-markup-heading-4">#### Minimal: stream a single response</span></span>
<span class="l-line" data-line="348"></span>
<span class="l-line" data-line="349"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="350"><span class="l-markup-raw-block"><span class="l-string-special-symbol"><span class="l-punctuation-special"></span>:ok</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="351"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="352"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">model</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span></span></span>
<span class="l-line" data-line="353"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">load_model</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="354"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-module">Path</span><span class="l-operator">.</span><span class="l-function-call">expand</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;~/Downloads/Qwen3.6-35B-A3B-MTP-Q4_K_M.gguf&quot;</span><span class="l-punctuation-bracket">)</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="355"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-number">999</span></span></span>
<span class="l-line" data-line="356"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="357"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="358"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Build the speculative session once — it owns a target context and a</span></span></span>
<span class="l-line" data-line="359"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># separate MTP draft context on the *same* model file (no extra download).</span></span></span>
<span class="l-line" data-line="360"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">mtp</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_draft: </span><span class="l-number">3</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">8192</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="361"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="362"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>mtp</span></span></span>
<span class="l-line" data-line="363"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Write a haiku about the sea:&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">256</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="364"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="365"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">run</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="366"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="367"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Final stats (also returned via the {:done, stats} stream event)</span></span></span>
<span class="l-line" data-line="368"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>stats</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stats</span><span class="l-punctuation-bracket">(</span><span class="l-variable">mtp</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="369"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;<span class="l-string-escape">\n</span>acceptance: <span class="l-string-special">#{</span><span class="l-module">Float</span><span class="l-operator">.</span><span class="l-function-call">round</span><span class="l-punctuation-bracket">(</span><span class="l-variable">stats</span><span class="l-operator">.</span><span class="l-variable">acceptance_rate</span> <span class="l-operator">*</span> <span class="l-number">100</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">1</span><span class="l-punctuation-bracket">)</span><span class="l-string-special">}</span>%  &quot;</span> <span class="l-operator">&lt;&gt;</span></span></span>
<span class="l-line" data-line="370"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>        <span class="l-string">&quot;throughput: <span class="l-string-special">#{</span><span class="l-module">Float</span><span class="l-operator">.</span><span class="l-function-call">round</span><span class="l-punctuation-bracket">(</span><span class="l-variable">stats</span><span class="l-operator">.</span><span class="l-variable">tokens_per_sec</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">1</span><span class="l-punctuation-bracket">)</span><span class="l-string-special">}</span> tok/s&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="371"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="372"></span>
<span class="l-line" data-line="373"><span class="l-markup-heading-4">#### Synchronous generate (collect to a string)</span></span>
<span class="l-line" data-line="374"></span>
<span class="l-line" data-line="375"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="376"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">mtp</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_draft: </span><span class="l-number">3</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">4096</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="377"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="378"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span></span></span>
<span class="l-line" data-line="379"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">generate</span><span class="l-punctuation-bracket">(</span><span class="l-variable">mtp</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Explain monads to a Go programmer:&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="380"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">200</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="381"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.7</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="382"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.95</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="383"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string-special-symbol">seed: </span><span class="l-number">42</span></span></span>
<span class="l-line" data-line="384"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="385"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="386"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-variable">text</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="387"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="388"></span>
<span class="l-line" data-line="389"><span class="l-markup-heading-4">#### Reuse a session across multiple prompts</span></span>
<span class="l-line" data-line="390"></span>
<span class="l-line" data-line="391"><span class="l-markup-raw">`MTP.init/2`</span> allocates two <span class="l-markup-raw">`llama_context`</span>s and the speculative state. It&#39;s the expensive bit. Reuse the same <span class="l-markup-raw">`%MTP{}`</span> value across calls — KV caches are cleared at the start of each <span class="l-markup-raw">`stream/3`</span> / <span class="l-markup-raw">`generate/3`</span>:</span>
<span class="l-line" data-line="392"></span>
<span class="l-line" data-line="393"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="394"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">mtp</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_draft: </span><span class="l-number">3</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">8192</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="395"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="396"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>for</span> <span class="l-variable">q</span> <span class="l-operator">&lt;-</span> <span class="l-punctuation-bracket">[</span><span class="l-string">&quot;What is Elixir?&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;What is OTP?&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;What is BEAM?&quot;</span><span class="l-punctuation-bracket">]</span> <span class="l-keyword">do</span></span></span>
<span class="l-line" data-line="397"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;<span class="l-string-escape">\n</span>&gt; <span class="l-string-special">#{</span><span class="l-variable">q</span><span class="l-string-special">}</span>&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="398"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-variable">mtp</span> <span class="l-operator">|&gt;</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-variable">q</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">150</span><span class="l-punctuation-bracket">)</span> <span class="l-operator">|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span> <span class="l-operator">|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">run</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="399"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>end</span></span></span>
<span class="l-line" data-line="400"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="401"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Counters are cumulative across all calls on this session.</span></span></span>
<span class="l-line" data-line="402"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stats</span><span class="l-punctuation-bracket">(</span><span class="l-variable">mtp</span><span class="l-punctuation-bracket">)</span> <span class="l-operator">|&gt;</span> <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">inspect</span><span class="l-punctuation-bracket">(</span><span class="l-string-special-symbol">label: </span><span class="l-string">&quot;cumulative&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="403"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="404"></span>
<span class="l-line" data-line="405"><span class="l-markup-heading-4">#### Watch stats live from a separate process</span></span>
<span class="l-line" data-line="406"></span>
<span class="l-line" data-line="407"><span class="l-markup-raw">`MTP.stats/1`</span> is lock-free, so a sibling process can poll it while a stream is in flight — handy for Phoenix LiveView dashboards:</span>
<span class="l-line" data-line="408"></span>
<span class="l-line" data-line="409"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="410"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>parent</span> <span class="l-operator">=</span> <span class="l-function-call">self</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="411"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="412"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>gen_task</span> <span class="l-operator">=</span></span></span>
<span class="l-line" data-line="413"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">Task</span><span class="l-operator">.</span><span class="l-function-call">async</span><span class="l-punctuation-bracket">(</span><span class="l-keyword">fn</span> <span class="l-operator">-&gt;</span></span></span>
<span class="l-line" data-line="414"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-variable">mtp</span></span></span>
<span class="l-line" data-line="415"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-operator">|&gt;</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Generate a 500-line Python implementation of A*:&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="416"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>      <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">1024</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="417"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>      <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.7</span></span></span>
<span class="l-line" data-line="418"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="419"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-operator">|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">into</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="420"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-operator">|&gt;</span> <span class="l-function-call">then</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-function-call">send</span><span class="l-punctuation-bracket">(</span><span class="l-variable">parent</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:done</span><span class="l-punctuation-delimiter">,</span> <span class="l-operator">&amp;1</span><span class="l-punctuation-bracket">}))</span></span></span>
<span class="l-line" data-line="421"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-keyword">end</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="422"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="423"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Sample every 200 ms while the generation runs.</span></span></span>
<span class="l-line" data-line="424"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>Stream</span><span class="l-operator">.</span><span class="l-function-call">repeatedly</span><span class="l-punctuation-bracket">(</span><span class="l-keyword">fn</span> <span class="l-operator">-&gt;</span></span></span>
<span class="l-line" data-line="425"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">Process</span><span class="l-operator">.</span><span class="l-function-call">sleep</span><span class="l-punctuation-bracket">(</span><span class="l-number">200</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="426"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-variable">s</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stats</span><span class="l-punctuation-bracket">(</span><span class="l-variable">mtp</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="427"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="428"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    <span class="l-string">&quot;iters=<span class="l-string-special">#{</span><span class="l-variable">s</span><span class="l-operator">.</span><span class="l-variable">iters</span><span class="l-string-special">}</span>  emitted=<span class="l-string-special">#{</span><span class="l-variable">s</span><span class="l-operator">.</span><span class="l-variable">tokens_emitted</span><span class="l-string-special">}</span>  &quot;</span> <span class="l-operator">&lt;&gt;</span></span></span>
<span class="l-line" data-line="429"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>      <span class="l-string">&quot;accept=<span class="l-string-special">#{</span><span class="l-module">Float</span><span class="l-operator">.</span><span class="l-function-call">round</span><span class="l-punctuation-bracket">(</span><span class="l-variable">s</span><span class="l-operator">.</span><span class="l-variable">acceptance_rate</span> <span class="l-operator">*</span> <span class="l-number">100</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">1</span><span class="l-punctuation-bracket">)</span><span class="l-string-special">}</span>%  &quot;</span> <span class="l-operator">&lt;&gt;</span></span></span>
<span class="l-line" data-line="430"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>      <span class="l-string">&quot;tok/s=<span class="l-string-special">#{</span><span class="l-module">Float</span><span class="l-operator">.</span><span class="l-function-call">round</span><span class="l-punctuation-bracket">(</span><span class="l-variable">s</span><span class="l-operator">.</span><span class="l-variable">tokens_per_sec</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">1</span><span class="l-punctuation-bracket">)</span><span class="l-string-special">}</span>&quot;</span></span></span>
<span class="l-line" data-line="431"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="432"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>end</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="433"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">take_while</span><span class="l-punctuation-bracket">(</span><span class="l-keyword">fn</span> <span class="l-comment">_</span> <span class="l-operator">-&gt;</span> <span class="l-keyword-operator">not</span> <span class="l-module">Task</span><span class="l-operator">.</span><span class="l-function-call">yield</span><span class="l-punctuation-bracket">(</span><span class="l-variable">gen_task</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">0</span><span class="l-punctuation-bracket">)</span> <span class="l-operator">|&gt;</span> <span class="l-function-call">match?</span><span class="l-punctuation-bracket">({</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-comment">_</span><span class="l-punctuation-bracket">})</span> <span class="l-keyword">end</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="434"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Stream</span><span class="l-operator">.</span><span class="l-function-call">run</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="435"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="436"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>Task</span><span class="l-operator">.</span><span class="l-function-call">await</span><span class="l-punctuation-bracket">(</span><span class="l-variable">gen_task</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">:infinity</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="437"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="438"></span>
<span class="l-line" data-line="439">For in-band progress events (no separate process), use <span class="l-markup-raw">`stream_events/3`</span> with <span class="l-markup-raw">`emit_stats_every`</span>:</span>
<span class="l-line" data-line="440"></span>
<span class="l-line" data-line="441"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="442"><span class="l-markup-raw-block"><span class="l-variable"><span class="l-punctuation-special"></span>mtp</span></span></span>
<span class="l-line" data-line="443"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">LlamaCppEx.MTP</span><span class="l-operator">.</span><span class="l-function-call">stream_events</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;Write a sonnet:&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="444"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">400</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="445"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">emit_stats_every: </span><span class="l-number">32</span></span></span>
<span class="l-line" data-line="446"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="447"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-keyword">fn</span></span></span>
<span class="l-line" data-line="448"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:token</span><span class="l-punctuation-delimiter">,</span> <span class="l-comment">_id</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">text</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">-&gt;</span> <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">write</span><span class="l-punctuation-bracket">(</span><span class="l-variable">text</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="449"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:stats</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">s</span><span class="l-punctuation-bracket">}</span>        <span class="l-operator">-&gt;</span> <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;<span class="l-string-escape">\n</span>[stats] accept=<span class="l-string-special">#{</span><span class="l-module">Float</span><span class="l-operator">.</span><span class="l-function-call">round</span><span class="l-punctuation-bracket">(</span><span class="l-variable">s</span><span class="l-operator">.</span><span class="l-variable">acceptance_rate</span> <span class="l-operator">*</span> <span class="l-number">100</span><span class="l-punctuation-delimiter">,</span> <span class="l-number">1</span><span class="l-punctuation-bracket">)</span><span class="l-string-special">}</span>%&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="450"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:done</span><span class="l-punctuation-delimiter">,</span> <span class="l-comment">_final</span><span class="l-punctuation-bracket">}</span>    <span class="l-operator">-&gt;</span> <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;<span class="l-string-escape">\n</span>[done]&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="451"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">:eog</span><span class="l-punctuation-delimiter">,</span> <span class="l-comment">_</span><span class="l-punctuation-bracket">}</span>          <span class="l-operator">-&gt;</span> <span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function-call">puts</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;<span class="l-string-escape">\n</span>[eog]&quot;</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="452"><span class="l-markup-raw-block"><span class="l-keyword"><span class="l-punctuation-special"></span>end</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="453"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="454"></span>
<span class="l-line" data-line="455"><span class="l-markup-heading-3">### Options</span></span>
<span class="l-line" data-line="456"></span>
<span class="l-line" data-line="457"><span class="l-markup-raw">`LlamaCppEx.MTP.init/2`</span>:</span>
<span class="l-line" data-line="458"></span>
<span class="l-line" data-line="459"><span class="l-markup-list">  * </span><span class="l-markup-raw">`:n_draft`</span> — draft tokens proposed per iteration (default <span class="l-markup-raw">`3`</span>). On NVIDIA, 2–4 is the sweet spot. On Apple Silicon, set this to <span class="l-markup-raw">`1`</span> — see the Apple Silicon performance note above.</span>
<span class="l-line" data-line="460">  <span class="l-markup-list">* </span><span class="l-markup-raw">`:n_ctx`</span>, <span class="l-markup-raw">`:n_threads`</span>, <span class="l-markup-raw">`:flash_attn`</span>, <span class="l-markup-raw">`:type_k`</span>/<span class="l-markup-raw">`:type_v`</span>, <span class="l-markup-raw">`:offload_kqv`</span>, … — any <span class="l-markup-raw">`LlamaCppEx.Context`</span> option; applied to both target and draft contexts.</span>
<span class="l-line" data-line="461"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="462"><span class="l-markup-raw">`LlamaCppEx.MTP.stream/3`</span>:</span>
<span class="l-line" data-line="463"></span>
<span class="l-line" data-line="464"><span class="l-markup-list">  * </span><span class="l-markup-raw">`:max_tokens`</span> (default <span class="l-markup-raw">`256`</span>), plus all sampling options (<span class="l-markup-raw">`:temp`</span>, <span class="l-markup-raw">`:top_k`</span>, <span class="l-markup-raw">`:top_p`</span>, <span class="l-markup-raw">`:min_p`</span>, <span class="l-markup-raw">`:seed`</span>, <span class="l-markup-raw">`:penalty_*`</span>, <span class="l-markup-raw">`:grammar`</span>).</span>
<span class="l-line" data-line="465">  <span class="l-markup-list">* </span><span class="l-markup-raw">`:emit_stats_every`</span> — when set, periodic <span class="l-markup-raw">`{:stats, _}`</span> events become available via <span class="l-markup-raw">`stream_events/3`</span>.</span>
<span class="l-line" data-line="466"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="467"><span class="l-markup-heading-3">### Caveats</span></span>
<span class="l-line" data-line="468"></span>
<span class="l-line" data-line="469"><span class="l-markup-list">- </span>Upstream currently requires <span class="l-markup-raw">`n_parallel = 1`</span> for MTP; this binding mirrors that. Use <span class="l-markup-raw">`LlamaCppEx.Server`</span> for concurrent non-MTP inference, or stick to a single MTP session at a time.</span>
<span class="l-line" data-line="470"><span class="l-markup-list">- </span>Prompt prefill is somewhat slower with MTP than without (the MTP head also processes the prompt). The win shows up at decode time.</span>
<span class="l-line" data-line="471"><span class="l-punctuation-special"></span></span>
<span class="l-line" data-line="472">See <span class="l-markup-link">[</span><span class="l-markup-link-label"><span class="l-markup-raw">`examples/mtp_speculative.exs`</span></span><span class="l-markup-link">](</span><span class="l-markup-link-url">examples/mtp_speculative.exs</span><span class="l-markup-link">)</span> for a runnable demo with full timing breakdown.</span>
<span class="l-line" data-line="473"></span>
<span class="l-line" data-line="474"><span class="l-markup-heading-2">## Benchmarks</span></span>
<span class="l-line" data-line="475"></span>
<span class="l-line" data-line="476">Measured on Apple M4 Max (64 GB), Metal backend (<span class="l-markup-raw">`n_gpu_layers: -1`</span>).</span>
<span class="l-line" data-line="477"></span>
<span class="l-line" data-line="478"><span class="l-markup-heading-3">### Single-model generation speed</span></span>
<span class="l-line" data-line="479"></span>
<span class="l-line" data-line="480"><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Model </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Quantization </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Tokens/sec </span><span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="481"><span class="l-punctuation-special">|-------|-------------|------------|</span></span>
<span class="l-line" data-line="482"><span class="l-punctuation-special">|</span> Llama 3.2 3B Instruct <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 125.6 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="483"><span class="l-punctuation-special">|</span> Ministral 3 3B Reasoning <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 113.0 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="484"><span class="l-punctuation-special">|</span> Ministral 3 3B Instruct <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 104.3 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="485"><span class="l-punctuation-special">|</span> GPT-OSS 20B <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 79.4 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="486"><span class="l-punctuation-special">|</span> Qwen3.5-35B-A3B <span class="l-punctuation-special">|</span> Q6_K <span class="l-punctuation-special">|</span> 56.0 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="487"><span class="l-punctuation-special">|</span> Qwen3.5-27B <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 17.5 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="488"></span>
<span class="l-line" data-line="489"><span class="l-markup-heading-3">### Qwen3.6-35B-A3B (v0.7.8)</span></span>
<span class="l-line" data-line="490"></span>
<span class="l-line" data-line="491">New <span class="l-markup-raw">`qwen35moe`</span> architecture with Gated Delta Net (hybrid linear/full attention). Measured on Apple M1 Max (64 GB) with v0.7.8 bindings — not directly comparable to the M4 Max numbers above.</span>
<span class="l-line" data-line="492"></span>
<span class="l-line" data-line="493"><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Model </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Quantization </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Tokens/sec (M1 Max) </span><span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="494"><span class="l-punctuation-special">|-------|-------------|---------------------|</span></span>
<span class="l-line" data-line="495"><span class="l-punctuation-special">|</span> Qwen3.6-35B-A3B <span class="l-punctuation-special">|</span> Q4_K_XL <span class="l-punctuation-special">|</span> 43.8 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="496"></span>
<span class="l-line" data-line="497">128-token generation, <span class="l-markup-raw">`temp: 0.0`</span>, 3-run average (43.3 / 44.1 / 44.0 t/s).</span>
<span class="l-line" data-line="498"></span>
<span class="l-line" data-line="499"><span class="l-markup-heading-3">### Single-sequence generation (Qwen3-4B Q4_K_M)</span></span>
<span class="l-line" data-line="500"></span>
<span class="l-line" data-line="501"><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Prompt </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">32 tokens </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">128 tokens </span><span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="502"><span class="l-punctuation-special">|--------|-----------|------------|</span></span>
<span class="l-line" data-line="503"><span class="l-punctuation-special">|</span> short (6 tok) <span class="l-punctuation-special">|</span> 0.31s (3.19 ips) <span class="l-punctuation-special">|</span> 1.01s (0.98 ips) <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="504"><span class="l-punctuation-special">|</span> medium (100 tok) <span class="l-punctuation-special">|</span> 0.36s (2.79 ips) <span class="l-punctuation-special">|</span> 1.06s (0.94 ips) <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="505"><span class="l-punctuation-special">|</span> long (500 tok) <span class="l-punctuation-special">|</span> 0.65s (1.53 ips) <span class="l-punctuation-special">|</span> 1.29s (0.77 ips) <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="506"></span>
<span class="l-line" data-line="507"><span class="l-markup-heading-3">### Continuous batching throughput (Qwen3-4B Q4_K_M)</span></span>
<span class="l-line" data-line="508"></span>
<span class="l-line" data-line="509"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span></span></span>
<span class="l-line" data-line="510"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>max_tokens: 32, prompt: &quot;short&quot;</span></span>
<span class="l-line" data-line="511"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>──────────────────────────────────────────────────────────────────────────────</span></span>
<span class="l-line" data-line="512"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>Concurrency  Wall time    Total tok/s  Per-req tok/s  Speedup  Avg batch</span></span>
<span class="l-line" data-line="513"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>1            318ms        100.6        100.6          1.00x    1.1</span></span>
<span class="l-line" data-line="514"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>2            440ms        145.5         72.7          1.45x    2.2</span></span>
<span class="l-line" data-line="515"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>4            824ms        155.3         38.8          1.54x    4.5</span></span>
<span class="l-line" data-line="516"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span><span class="l-markup-raw-block">```</span></span></span>
<span class="l-line" data-line="517"></span>
<span class="l-line" data-line="518">Run benchmarks yourself:</span>
<span class="l-line" data-line="519"></span>
<span class="l-line" data-line="520"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">bash</span></span></span></span>
<span class="l-line" data-line="521"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>MIX_ENV</span><span class="l-operator">=</span><span class="l-string">bench</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">deps.get</span></span></span>
<span class="l-line" data-line="522"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">path/to/model.gguf</span> <span class="l-constant">MIX_ENV</span><span class="l-operator">=</span><span class="l-string">bench</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">bench/single_generate.exs</span></span></span>
<span class="l-line" data-line="523"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">path/to/model.gguf</span> <span class="l-constant">MIX_ENV</span><span class="l-operator">=</span><span class="l-string">bench</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">bench/server_concurrent.exs</span></span></span>
<span class="l-line" data-line="524"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="525"></span>
<span class="l-line" data-line="526"><span class="l-markup-heading-2">## Running Qwen3.5-35B-A3B</span></span>
<span class="l-line" data-line="527"></span>
<span class="l-line" data-line="528"><span class="l-markup-link">[</span><span class="l-markup-link-label">Qwen3.5-35B-A3B</span><span class="l-markup-link">](</span><span class="l-markup-link-url">https://huggingface.co/Qwen/Qwen3.5-35B-A3B-GGUF</span><span class="l-markup-link">)</span> is a Mixture-of-Experts model with 35B total parameters but only 3B active per token. It supports 256K context and both thinking (CoT) and non-thinking modes.</span>
<span class="l-line" data-line="529"></span>
<span class="l-line" data-line="530"><span class="l-markup-heading-3">### Hardware requirements</span></span>
<span class="l-line" data-line="531"></span>
<span class="l-line" data-line="532"><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Quantization </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">RAM / VRAM </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">File size </span><span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="533"><span class="l-punctuation-special">|-------------|------------|-----------|</span></span>
<span class="l-line" data-line="534"><span class="l-punctuation-special">|</span> Q4_K_M <span class="l-punctuation-special">|</span> ~20 GB <span class="l-punctuation-special">|</span> ~19 GB <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="535"><span class="l-punctuation-special">|</span> Q8_0 <span class="l-punctuation-special">|</span> ~37 GB <span class="l-punctuation-special">|</span> ~36 GB <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="536"><span class="l-punctuation-special">|</span> BF16 <span class="l-punctuation-special">|</span> ~70 GB <span class="l-punctuation-special">|</span> ~67 GB <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="537"></span>
<span class="l-line" data-line="538"><span class="l-markup-heading-3">### Download</span></span>
<span class="l-line" data-line="539"></span>
<span class="l-line" data-line="540"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">bash</span></span></span></span>
<span class="l-line" data-line="541"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Install the HuggingFace CLI if needed: pip install huggingface-hub</span></span></span>
<span class="l-line" data-line="542"><span class="l-markup-raw-block"><span class="l-function-call"><span class="l-punctuation-special"></span>huggingface-cli</span> <span class="l-variable-parameter">download</span> <span class="l-variable-parameter">Qwen/Qwen3.5-35B-A3B-GGUF</span> <span class="l-variable-parameter">Qwen3.5-35B-A3B-Q4_K_M.gguf</span> <span class="l-variable-parameter">--local-dir</span> <span class="l-variable-parameter">models/</span></span></span>
<span class="l-line" data-line="543"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="544"></span>
<span class="l-line" data-line="545"><span class="l-markup-heading-3">### Thinking mode (general)</span></span>
<span class="l-line" data-line="546"></span>
<span class="l-line" data-line="547"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="548"><span class="l-markup-raw-block"><span class="l-string-special-symbol"><span class="l-punctuation-special"></span>:ok</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">init</span><span class="l-punctuation-bracket">()</span></span></span>
<span class="l-line" data-line="549"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">model</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">load_model</span><span class="l-punctuation-bracket">(</span><span class="l-string">&quot;models/Qwen3.5-35B-A3B-Q4_K_M.gguf&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-operator">-</span><span class="l-number">1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="550"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="551"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Qwen3.5 recommended: temp 1.0, top_p 0.95, top_k 20, presence_penalty 1.5</span></span></span>
<span class="l-line" data-line="552"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">reply</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="553"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Explain the birthday paradox.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="554"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">2048</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">1.0</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.95</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_k: </span><span class="l-number">20</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">min_p: </span><span class="l-number-float">0.0</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">penalty_present: </span><span class="l-number-float">1.5</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="555"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="556"></span>
<span class="l-line" data-line="557"><span class="l-markup-heading-3">### Thinking mode (math/code)</span></span>
<span class="l-line" data-line="558"></span>
<span class="l-line" data-line="559"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="560"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># For math and code, lower temperature without presence penalty</span></span></span>
<span class="l-line" data-line="561"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">reply</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="562"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;Write a function to find the longest palindromic substring.&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="563"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">4096</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.6</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.95</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_k: </span><span class="l-number">20</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">min_p: </span><span class="l-number-float">0.0</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="564"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="565"></span>
<span class="l-line" data-line="566"><span class="l-markup-heading-3">### Non-thinking mode</span></span>
<span class="l-line" data-line="567"></span>
<span class="l-line" data-line="568"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="569"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Disable thinking via enable_thinking option (uses Jinja chat template kwargs)</span></span></span>
<span class="l-line" data-line="570"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">reply</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx</span><span class="l-operator">.</span><span class="l-function-call">chat</span><span class="l-punctuation-bracket">(</span><span class="l-variable">model</span><span class="l-punctuation-delimiter">,</span> <span class="l-punctuation-bracket">[</span></span></span>
<span class="l-line" data-line="571"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-punctuation-special">%</span><span class="l-punctuation-bracket">{</span><span class="l-string-special-symbol">role: </span><span class="l-string">&quot;user&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">content: </span><span class="l-string">&quot;What is the capital of France?&quot;</span><span class="l-punctuation-bracket">}</span></span></span>
<span class="l-line" data-line="572"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>]</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">256</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">enable_thinking: </span><span class="l-boolean">false</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">temp: </span><span class="l-number-float">0.7</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.8</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_k: </span><span class="l-number">20</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">min_p: </span><span class="l-number-float">0.0</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">penalty_present: </span><span class="l-number-float">1.5</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="573"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="574"></span>
<span class="l-line" data-line="575"><span class="l-markup-heading-3">### Streaming with Server</span></span>
<span class="l-line" data-line="576"></span>
<span class="l-line" data-line="577"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">elixir</span></span></span></span>
<span class="l-line" data-line="578"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>{</span><span class="l-string-special-symbol">:ok</span><span class="l-punctuation-delimiter">,</span> <span class="l-variable">server</span><span class="l-punctuation-bracket">}</span> <span class="l-operator">=</span> <span class="l-module">LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">start_link</span><span class="l-punctuation-bracket">(</span></span></span>
<span class="l-line" data-line="579"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">model_path: </span><span class="l-string">&quot;models/Qwen3.5-35B-A3B-Q4_K_M.gguf&quot;</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="580"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_gpu_layers: </span><span class="l-operator">-</span><span class="l-number">1</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="581"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_parallel: </span><span class="l-number">2</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="582"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">n_ctx: </span><span class="l-number">16384</span><span class="l-punctuation-delimiter">,</span></span></span>
<span class="l-line" data-line="583"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>  <span class="l-string-special-symbol">temp: </span><span class="l-number-float">1.0</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_p: </span><span class="l-number-float">0.95</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">top_k: </span><span class="l-number">20</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">min_p: </span><span class="l-number-float">0.0</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">penalty_present: </span><span class="l-number-float">1.5</span></span></span>
<span class="l-line" data-line="584"><span class="l-markup-raw-block"><span class="l-punctuation-bracket"><span class="l-punctuation-special"></span>)</span></span></span>
<span class="l-line" data-line="585"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="586"><span class="l-markup-raw-block"><span class="l-module"><span class="l-punctuation-special"></span>LlamaCppEx.Server</span><span class="l-operator">.</span><span class="l-function-call">stream</span><span class="l-punctuation-bracket">(</span><span class="l-variable">server</span><span class="l-punctuation-delimiter">,</span> <span class="l-string">&quot;Explain monads in simple terms&quot;</span><span class="l-punctuation-delimiter">,</span> <span class="l-string-special-symbol">max_tokens: </span><span class="l-number">1024</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="587"><span class="l-markup-raw-block"><span class="l-operator"><span class="l-punctuation-special"></span>|&gt;</span> <span class="l-module">Enum</span><span class="l-operator">.</span><span class="l-function-call">each</span><span class="l-punctuation-bracket">(</span><span class="l-operator">&amp;</span><span class="l-module">IO</span><span class="l-operator">.</span><span class="l-function">write</span><span class="l-operator">/1</span><span class="l-punctuation-bracket">)</span></span></span>
<span class="l-line" data-line="588"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="589"></span>
<span class="l-line" data-line="590"><span class="l-markup-heading-3">### Qwen3.5 enable_thinking benchmarks</span></span>
<span class="l-line" data-line="591"></span>
<span class="l-line" data-line="592">Measured on <span class="l-markup-strong">**MacBook Pro, Apple M4 Max (16-core, 64 GB)**</span>, Metal backend, <span class="l-markup-raw">`n_gpu_layers: -1`</span>, 512 output tokens, <span class="l-markup-raw">`temp: 0.6`</span>.</span>
<span class="l-line" data-line="593"></span>
<span class="l-line" data-line="594"><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Metric </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Qwen3.5-27B (Q4_K_XL) </span><span class="l-punctuation-special">|</span> <span class="l-markup-heading">Qwen3.5-35B-A3B (Q6_K) </span><span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="595"><span class="l-punctuation-special">|---|---|---|</span></span>
<span class="l-line" data-line="596"><span class="l-punctuation-special">|</span> <span class="l-punctuation-special">|</span> Think ON / Think OFF <span class="l-punctuation-special">|</span> Think ON / Think OFF <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="597"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**Prompt tokens**</span> <span class="l-punctuation-special">|</span> 65 / 66 <span class="l-punctuation-special">|</span> 65 / 66 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="598"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**Output tokens**</span> <span class="l-punctuation-special">|</span> 512 / 512 <span class="l-punctuation-special">|</span> 512 / 512 <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="599"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**TTFT**</span> <span class="l-punctuation-special">|</span> 599 ms / 573 ms <span class="l-punctuation-special">|</span> 554 ms / 191 ms <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="600"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**Prompt eval**</span> <span class="l-punctuation-special">|</span> 108.5 / 115.2 t/s <span class="l-punctuation-special">|</span> 117.3 / 345.5 t/s <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="601"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**Gen speed**</span> <span class="l-punctuation-special">|</span> 17.5 / 17.3 t/s <span class="l-punctuation-special">|</span> 56.0 / 56.0 t/s <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="602"><span class="l-punctuation-special">|</span> <span class="l-markup-strong">**Total time**</span> <span class="l-punctuation-special">|</span> 29.77 / 30.10 s <span class="l-punctuation-special">|</span> 9.69 / 9.33 s <span class="l-punctuation-special">|</span></span>
<span class="l-line" data-line="603"></span>
<span class="l-line" data-line="604">The MoE model (35B-A3B) is ~3.2x faster at generation since only 3B parameters are active per token despite the 35B total. Thinking mode only affects the prompt template, not inference speed.</span>
<span class="l-line" data-line="605"></span>
<span class="l-line" data-line="606"><span class="l-markup-heading-2">## Examples</span></span>
<span class="l-line" data-line="607"></span>
<span class="l-line" data-line="608">The <span class="l-markup-raw">`examples/`</span> directory contains runnable scripts demonstrating key features:</span>
<span class="l-line" data-line="609"></span>
<span class="l-line" data-line="610"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span><span class="l-label"><span class="l-label">bash</span></span></span></span>
<span class="l-line" data-line="611"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Basic text generation</span></span></span>
<span class="l-line" data-line="612"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/basic_generation.exs</span></span></span>
<span class="l-line" data-line="613"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="614"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Streaming tokens to terminal</span></span></span>
<span class="l-line" data-line="615"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/streaming.exs</span></span></span>
<span class="l-line" data-line="616"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="617"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Interactive multi-turn chat</span></span></span>
<span class="l-line" data-line="618"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/chat.exs</span></span></span>
<span class="l-line" data-line="619"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="620"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># JSON Schema constrained generation + Ecto integration</span></span></span>
<span class="l-line" data-line="621"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/structured_output.exs</span></span></span>
<span class="l-line" data-line="622"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="623"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Embedding generation and cosine similarity</span></span></span>
<span class="l-line" data-line="624"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_EMBEDDING_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/embedding-model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/embeddings.exs</span></span></span>
<span class="l-line" data-line="625"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span></span></span>
<span class="l-line" data-line="626"><span class="l-markup-raw-block"><span class="l-comment"><span class="l-punctuation-special"></span># Continuous batching server with concurrent requests</span></span></span>
<span class="l-line" data-line="627"><span class="l-markup-raw-block"><span class="l-constant"><span class="l-punctuation-special"></span>LLAMA_MODEL_PATH</span><span class="l-operator">=</span><span class="l-string">/path/to/model.gguf</span> <span class="l-function-call">mix</span> <span class="l-variable-parameter">run</span> <span class="l-variable-parameter">examples/server.exs</span></span></span>
<span class="l-line" data-line="628"><span class="l-markup-raw-block"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>```</span></span></span>
<span class="l-line" data-line="629"></span>
<span class="l-line" data-line="630"><span class="l-markup-heading-2">## Architecture</span></span>
<span class="l-line" data-line="631"></span>
<span class="l-line" data-line="632"><span class="l-markup-raw-block"><span class="l-markup-raw-block">```</span></span></span>
<span class="l-line" data-line="633"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>Elixir API (lib/)</span></span>
<span class="l-line" data-line="634"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    │</span></span>
<span class="l-line" data-line="635"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>LlamaCppEx.NIF (@on_load, stubs)</span></span>
<span class="l-line" data-line="636"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    │</span></span>
<span class="l-line" data-line="637"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>C++ NIF layer (c_src/) — fine.hpp for RAII + type encoding</span></span>
<span class="l-line" data-line="638"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    │</span></span>
<span class="l-line" data-line="639"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>llama.cpp static libs (vendor/llama.cpp, built via CMake)</span></span>
<span class="l-line" data-line="640"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>    │</span></span>
<span class="l-line" data-line="641"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span>Hardware (CPU / Metal / CUDA / Vulkan)</span></span>
<span class="l-line" data-line="642"><span class="l-markup-raw-block"><span class="l-punctuation-special"></span><span class="l-markup-raw-block">```</span></span></span>
<span class="l-line" data-line="643"></span>
<span class="l-line" data-line="644"><span class="l-markup-heading-2">## License</span></span>
<span class="l-line" data-line="645"></span>
<span class="l-line" data-line="646">Apache License 2.0 — see <span class="l-markup-link">[</span><span class="l-markup-link-label">LICENSE</span><span class="l-markup-link">](</span><span class="l-markup-link-url">LICENSE</span><span class="l-markup-link">)</span>.</span>
<span class="l-line" data-line="647"></span>
<span class="l-line" data-line="648">llama.cpp is licensed under the MIT License.</span></code></pre>
          </div>
          
        </section>
      </div>
    </div>
  
          </div>
        </div>

        
        
      </div>
    </div>
  </div>
</div>
    </main>
  </section>

  <footer class="bg-grey-800 text-grey-200 font-sans">
  <div class="max-w-7xl mx-auto px-4 pt-12 pb-10 flex flex-col gap-10">
    <div class="flex flex-col gap-10 lg:flex-row lg:items-start lg:gap-24 xl:gap-28">
      <div class="flex w-full items-start justify-between gap-6 lg:w-auto lg:flex-col lg:items-start lg:justify-start lg:gap-6">
  <div class="flex items-center gap-3">
    <img src="/images/hex-full-a8183c4f9adac71516516d107d402b18.svg?vsn=d" alt="hex logo" class="h-8 w-auto">
    <span class="text-white text-2xl font-bold tracking-tight">
      Hex
    </span>
  </div>
  <div class="flex gap-3 lg:mt-4">
  <a href="https://github.com/hexpm" class="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-grey-700 text-slate-200 hover:bg-grey-600 transition duration-200 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-grey-500" target="_blank" rel="noopener noreferrer" aria-label="GitHub">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" class="h-4 w-4" aria-hidden="true">
  <path fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.528 2 12.07c0 4.449 2.865 8.222 6.839 9.558.5.095.683-.219.683-.487 0-.24-.01-1.034-.014-1.876-2.782.609-3.369-1.193-3.369-1.193-.454-1.166-1.11-1.477-1.11-1.477-.908-.625.07-.612.07-.612 1.004.071 1.532 1.045 1.532 1.045.893 1.55 2.341 1.103 2.91.844.091-.656.35-1.103.636-1.357-2.22-.257-4.555-1.117-4.555-4.969 0-1.098.388-1.995 1.025-2.698-.103-.259-.445-1.296.098-2.704 0 0 .84-.27 2.75 1.03A9.517 9.517 0 0 1 12 6.844a9.5 9.5 0 0 1 2.5.341c1.91-1.3 2.749-1.03 2.749-1.03.544 1.408.202 2.445.1 2.704.64.703 1.024 1.6 1.024 2.698 0 3.861-2.339 4.708-4.566 4.961.359.313.678.928.678 1.872 0 1.352-.013 2.442-.013 2.775 0 .27.18.586.688.486C19.138 20.287 22 16.517 22 12.07 22 6.528 17.523 2 12 2Z" fill="currentColor"></path>
</svg>
</a>
  <a href="https://x.com/hexpm" class="inline-flex h-10 w-10 items-center justify-center rounded-lg bg-grey-700 text-slate-200 hover:bg-grey-600 transition duration-200 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-grey-500" target="_blank" rel="noopener noreferrer" aria-label="X">
  <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" class="h-4 w-4" aria-hidden="true">
  <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z" fill="currentColor"></path>
</svg>
</a>
</div>
</div>
      <div class="flex-1">
  <div class="grid grid-cols-1 gap-y-10 gap-x-12 md:grid-cols-3 lg:gap-x-16 xl:gap-x-24">
    <div class="flex flex-col gap-3 font-medium leading-4">
  
      <a href="/about" class="text-grey-200 hover:text-white transition-colors">
  About
</a>
      <a href="/blog" class="text-grey-200 hover:text-white transition-colors">
  Blog
</a>
      <a href="/sponsors" class="text-grey-200 hover:text-white transition-colors">
  Sponsors
</a>
      <a href="https://status.hex.pm" class="text-grey-200 hover:text-white transition-colors" target="_blank" rel="noopener noreferrer">
  Status
</a>
      <a href="https://osv.dev/list?ecosystem=Hex" class="text-grey-200 hover:text-white transition-colors" target="_blank" rel="noopener noreferrer">
  Advisories
</a>
    
</div>

    <div class="flex flex-col gap-3 font-medium leading-4">
  
      <a href="/docs" class="text-grey-200 hover:text-white transition-colors">
  Documentation
</a>
      <a href="/docs/faq" class="text-grey-200 hover:text-white transition-colors">
  FAQ
</a>
      <a href="https://github.com/hexpm/specifications" class="text-grey-200 hover:text-white transition-colors" target="_blank" rel="noopener noreferrer">
  Specifications
</a>
      <a href="https://github.com/hexpm/hex/issues" class="text-grey-200 hover:text-white transition-colors" target="_blank" rel="noopener noreferrer">
  Report Client Issue
</a>
      <a href="https://github.com/hexpm/hexpm/issues" class="text-grey-200 hover:text-white transition-colors" target="_blank" rel="noopener noreferrer">
  Report General Issue
</a>
      <a href="mailto:security@hex.pm" class="text-grey-200 hover:text-white transition-colors">
  Report Security Issue
</a>
      <a href="/policies/abuse" class="text-grey-200 hover:text-white transition-colors">
  Report Abuse
</a>
      <a href="mailto:support@hex.pm" class="text-grey-200 hover:text-white transition-colors">
  Contact Support
</a>
    
</div>

    <div class="flex flex-col gap-3 font-medium leading-4">
  
      <a href="/policies/codeofconduct" class="text-grey-200 hover:text-white transition-colors">
  Code of Conduct
</a>
      <a href="/policies/termsofservice" class="text-grey-200 hover:text-white transition-colors">
  Terms of Service
</a>
      <a href="/policies/privacy" class="text-grey-200 hover:text-white transition-colors">
  Privacy Policy
</a>
      <a href="/policies/copyright" class="text-grey-200 hover:text-white transition-colors">
  Copyright Policy
</a>
      <a href="/policies/package-transfer" class="text-grey-200 hover:text-white transition-colors">
  Package Transfer Policy
</a>
      <a href="/policies/account-recovery" class="text-grey-200 hover:text-white transition-colors">
  Account Recovery Policy
</a>
      <a href="/policies/abuse" class="text-grey-200 hover:text-white transition-colors">
  Abuse Policy
</a>
    
</div>
  </div>
</div>
    </div>
  </div>
  <div class="bg-grey-700">
  <div class="max-w-7xl mx-auto px-4 py-4 flex flex-col items-center gap-3 text-sm text-grey-200 md:flex-row md:justify-between">
    <p class="text-center leading-[14px] md:text-left">
      Copyright 2015. Six Colors AB.
    </p>
    <p class="text-center leading-[18px] md:text-right">
      Powered by the
      <a href="https://www.erlang.org/" class="underline hover:text-grey-300">Erlang VM</a>
      and the
      <a href="https://elixir-lang.org/" class="underline hover:text-grey-300">
        Elixir Programming Language
      </a>
    </p>
  </div>
</div>
</footer>
  <div id="search-cheatsheet" class="fixed inset-0 z-50 hidden " aria-labelledby="search-cheatsheet-title">
  
  <div id="search-cheatsheet-backdrop" class="fixed inset-0 bg-grey-900/25 dark:bg-grey-950/60 transition-opacity hidden" aria-hidden="true" phx-click="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]">
  </div>

  
  <div class="fixed inset-0 z-10 overflow-y-auto">
    <div class="flex min-h-full items-center justify-center p-4">
      
      <div id="search-cheatsheet-content" class="relative w-full bg-white dark:bg-grey-800 border border-grey-200 dark:border-grey-700 rounded-[20px] flex flex-col max-h-[calc(100vh-2rem)] p-6 shadow-[0px_15px_50px_0px_rgba(3,9,19,0.4)] hidden max-w-2xl" role="dialog" aria-modal="true" phx-click-away="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" phx-window-keydown="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" phx-key="escape">
        
        <div class="absolute top-6 right-6">
          <button type="button" class="p-2 rounded transition-colors cursor-pointer text-grey-400 hover:text-grey-700 hover:bg-grey-100 disabled:hover:text-grey-400 disabled:hover:bg-transparent dark:text-grey-300 dark:hover:text-grey-100 dark:hover:bg-grey-800 dark:disabled:hover:text-grey-300 disabled:opacity-50 disabled:cursor-not-allowed " phx-click="[[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-backdrop&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;],[&quot;opacity-0&quot;]]}],[&quot;add_class&quot;,{&quot;names&quot;:[&quot;hidden&quot;],&quot;to&quot;:&quot;#search-cheatsheet-content&quot;,&quot;transition&quot;:[[&quot;transition-all&quot;,&quot;transform&quot;,&quot;ease-in&quot;,&quot;duration-200&quot;],[&quot;opacity-100&quot;,&quot;translate-y-0&quot;,&quot;sm:scale-100&quot;],[&quot;opacity-0&quot;,&quot;translate-y-4&quot;,&quot;sm:translate-y-0&quot;,&quot;sm:scale-95&quot;]]}],[&quot;remove_class&quot;,{&quot;names&quot;:[&quot;overflow-hidden&quot;],&quot;to&quot;:&quot;body&quot;}]]" aria-label="Close modal">
  <svg aria-hidden="true" class="heroicon heroicon-x-mark" fill="none" height="16" title="x-mark" version="1.1" viewBox="0 0 24 24" width="16"><g title="x-mark"><path d="M6 18L18 6M6 6L18 18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" /></g></svg>
</button>
        </div>

        
        
          <div class="mb-4 pr-10">
            
              <h2 id="search-cheatsheet-title" class="text-lg font-semibold text-grey-900 dark:text-white">
                Search filters
              </h2>
            
          </div>
        

        
        <div class="flex-1 overflow-y-auto p-1.5">
          
  <p class="text-sm text-grey-600 dark:text-grey-300 mb-3">
    Type any of these into the search box. They can be combined with free text
    which searches package names and descriptions.
  </p>
  <table class="w-full text-sm">
    <thead>
      <tr class="text-left border-b">
        <th class="py-1 pr-3">Operator</th>
        <th class="py-1 pr-3">Description</th>
        <th class="py-1">Example</th>
      </tr>
    </thead>
    <tbody>
      <tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">name:</td>
        <td class="py-1 pr-3">Match package name. Supports * wildcards and repo/package form</td>
        <td class="py-1 font-mono">name:phx* or name:hexpm/phoenix</td>
      </tr><tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">description:</td>
        <td class="py-1 pr-3">Full-text search of package descriptions</td>
        <td class="py-1 font-mono">description:auth</td>
      </tr><tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">depends:</td>
        <td class="py-1 pr-3">Packages depending on a given package. Supports repo:package form</td>
        <td class="py-1 font-mono">depends:ecto or depends:hexpm:ecto</td>
      </tr><tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">build_tool:</td>
        <td class="py-1 pr-3">Filter by build tool</td>
        <td class="py-1 font-mono">build_tool:mix</td>
      </tr><tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">updated_after:</td>
        <td class="py-1 pr-3">Packages updated after an ISO8601 datetime</td>
        <td class="py-1 font-mono">updated_after:2025-01-01T00:00:00Z</td>
      </tr><tr class="border-b last:border-b-0">
        <td class="py-1 pr-3 font-mono">extra:</td>
        <td class="py-1 pr-3">Match custom metadata (key,value). Nested keys are separated by commas</td>
        <td class="py-1 font-mono">extra:license,MIT</td>
      </tr>
    </tbody>
  </table>
  <p class="text-sm text-grey-600 dark:text-grey-300 mt-4">
    Wrap values in double quotes to include spaces, e.g. <code class="font-mono">name:"my package"</code>.
  </p>

        </div>

        
        
      </div>
    </div>
  </div>
</div>
</div></div>

    <script phx-track-static src="/assets/app-d8fe0b045a7acb0661df04827c336218.js?vsn=d" nonce="j-Gn6wvA7_K-098D5TQ4JdbMRtndBYIqdimte3uYpDY">
    </script>
  </body>
</html>
