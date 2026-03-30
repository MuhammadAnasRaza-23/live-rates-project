$base_path = "c:\Users\karakorum traders\OneDrive\Desktop\Pintoo's_Work_File\sample projects\baba website"
$index_path = Join-Path $base_path "index.html"

Write-Host "Reading $index_path"
$content = Get-Content $index_path -Raw -Encoding UTF8

# Update Links
$content = [regex]::Replace($content, 'href="#"([^>]*><span class="menu-text">Home</span>)', 'href="index.html"$1')
$content = [regex]::Replace($content, 'href="#"([^>]*><span class="menu-text">About us</span>)', 'href="about.html"$1')
$content = [regex]::Replace($content, 'href="#"([^>]*><span class="menu-text">Services</span>)', 'href="services.html"$1')
$content = [regex]::Replace($content, 'href="#"([^>]*><span class="menu-text">Contact Us</span>)', 'href="contact.html"$1')

$content | Set-Content $index_path -Encoding UTF8

$head_split = $content -split '<main id="main" class="clearfix width-100">'
if ($head_split.Length -lt 2) {
    Write-Host "Error: Could not find main tags in index.html"
    exit
}
$header = $head_split[0] + '<main id="main" class="clearfix width-100">' + "`n" + '<div class="fusion-row" style="max-width:100%;">' + "`n" + '<section id="content" class="full-width">' + "`n"

$foot_split = $head_split[1] -split '</main> <!-- #main -->'
$footer = "`n" + '</section>' + "`n" + '</div>' + "`n" + '</main> <!-- #main -->' + $foot_split[1]

function Extract-Block {
    param(
        [string]$html,
        [string]$class_marker
    )
    
    $marker_idx = $html.IndexOf($class_marker)
    if ($marker_idx -eq -1) {
        Write-Host "Warning: Could not find '$class_marker'"
        return ""
    }
    
    $div_starts = [Collections.Generic.List[int]]::new()
    $matches = [regex]::Matches($html, "<div\b")
    foreach ($m in $matches) {
        $div_starts.Add($m.Index)
    }
    
    $start_idx = -1
    for ($i = $div_starts.Count - 1; $i -ge 0; $i--) {
        if ($div_starts[$i] -le $marker_idx) {
            $start_idx = $div_starts[$i]
            break
        }
    }
    
    if ($start_idx -eq -1) { return "" }
    
    $open_count = 0
    $i = $start_idx
    $len = $html.Length
    while ($i -lt $len) {
        if ($i + 4 -le $len -and $html.Substring($i, 4) -eq '<div') {
            $open_count++
            $i += 4
        } elseif ($i + 6 -le $len -and $html.Substring($i, 6) -eq '</div>') {
            $open_count--
            $i += 6
            if ($open_count -eq 0) {
                return $html.Substring($start_idx, $i - $start_idx)
            }
        } else {
            $i++
        }
    }
    return ""
}

function Create-Page {
    param(
        [string]$filename,
        [string]$title,
        [string]$subtitle,
        [string]$bg_image,
        [string]$body_html
    )
    
    $html = $header + @"
    <div class="fusion-fullwidth fullwidth-box fusion-builder-row-3 fusion-flex-container has-pattern-background has-mask-background fusion-parallax-none"
        style="--awb-background-position:center top;--awb-padding-top:140px;--awb-padding-bottom:100px;--awb-min-height:400px;--awb-background-image:linear-gradient(180deg, rgba(255,255,255,0) 0%,hsla(var(--awb-color8-h),var(--awb-color8-s),calc(var(--awb-color8-l) - 5%),calc(var(--awb-color8-a) - 20%)) 100%);--awb-background-size:cover;--awb-flex-wrap:wrap;"
        data-bg="$bg_image">
        <div class="fusion-builder-row fusion-row fusion-flex-align-items-center fusion-flex-justify-content-center fusion-flex-content-wrap" style="max-width:1372.8px; margin: 0 auto;">
            <div class="fusion-layout-column fusion_builder_column fusion_builder_column_1_1 1_1 fusion-flex-column">
                <div class="fusion-column-wrapper fusion-flex-justify-content-flex-start fusion-content-layout-column">
                    <div class="fusion-title title fusion-title-center" style="--awb-text-color:var(--awb-color1);--awb-margin-bottom:30px;">
                        <h1 class="fusion-title-heading title-heading-center" style="margin:0;line-height:1.4;">$title</h1>
                    </div>
                    <div class="fusion-text fusion-text-no-margin" style="--awb-content-alignment:center;--awb-font-size:var(--awb-typography2-font-size);--awb-text-color:var(--awb-color1);">
                        <p>$subtitle</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
"@
    
    $html += $body_html
    $html += $footer
    
    $out_path = Join-Path $base_path $filename
    $html | Set-Content $out_path -Encoding UTF8
    Write-Host "Created $out_path"
}

Write-Host "Extracting blocks..."

# about.html
$team_block = Extract-Block -html $content -class_marker 'fusion-builder-row-8'
$values_block_1 = Extract-Block -html $content -class_marker 'fusion-builder-row-9'
$values_block_2 = Extract-Block -html $content -class_marker 'fusion-builder-row-10'
$stats_block = Extract-Block -html $content -class_marker 'fusion-builder-row-11'
$about_body = $team_block + "`n" + $values_block_1 + "`n" + $values_block_2 + "`n" + $stats_block

Write-Host "Generating about.html..."
Create-Page -filename "about.html" -title "About Us" -subtitle "We are dedicated to bridging the gap between complexity and success." -bg_image "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp" -body_html $about_body

# services.html
$advisory_cards = Extract-Block -html $content -class_marker 'fusion-builder-row-4'
$process_block = Extract-Block -html $content -class_marker 'fusion-builder-row-5'
$help_banner = Extract-Block -html $content -class_marker 'fusion-builder-row-7'
$services_body = $advisory_cards + "`n" + $process_block + "`n" + $help_banner

Write-Host "Generating services.html..."
Create-Page -filename "services.html" -title "Our Services" -subtitle "Tailored Solutions for Every Business Need" -bg_image "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp" -body_html $services_body

# contact.html
$subscribe_form = Extract-Block -html $content -class_marker 'fusion-builder-row-13'
$contact_info = Extract-Block -html $content -class_marker 'fusion-builder-row-14'

$contact_body = $subscribe_form + "`n" + $contact_info

Write-Host "Generating contact.html..."
Create-Page -filename "contact.html" -title "Contact Us" -subtitle "We're here to help and answer any questions you might have." -bg_image "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp" -body_html $contact_body

Write-Host "Site generation complete!"
