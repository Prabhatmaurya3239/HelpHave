from django import template
from django.utils.safestring import mark_safe

register = template.Library()

ICONS = {
    # Hero & Dashboard KPI icons (duotone)
    "posts": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<rect x="3" y="4" width="18" height="16" rx="4" fill="currentColor" opacity="0.16"/>'
        '<path d="M7 9h10M7 13h7M7 17h4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
        '</svg>'
    ),
    "members": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<circle cx="9" cy="8" r="3.5" fill="currentColor" opacity="0.22" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M3.5 19c0-2.8 2.5-4.5 5.5-4.5s5.5 1.7 5.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '<circle cx="16.5" cy="9.5" r="2.5" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M16.5 14.5c2.2 0 4 1.3 4 3.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "exchanges": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9" fill="currentColor" opacity="0.14"/>'
        '<path d="M7 9h9l-2.5-2.5M17 15H8l2.5 2.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "eco": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<path d="M19 4C11 4 5 9 5 17c0 1.1.9 2 2 2 8 0 13-6 12-15Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M5 19c3-3 6-6 10-9" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "pending": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M12 7v5l3.5 2" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "completed": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M8.5 12.5l2.5 2.5 5-5" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    # Post Types
    "all": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<rect x="3" y="3" width="8" height="8" rx="2" fill="currentColor" opacity="0.25" stroke="currentColor" stroke-width="1.8"/>'
        '<rect x="13" y="3" width="8" height="8" rx="2" stroke="currentColor" stroke-width="1.8"/>'
        '<rect x="3" y="13" width="8" height="8" rx="2" stroke="currentColor" stroke-width="1.8"/>'
        '<rect x="13" y="13" width="8" height="8" rx="2" fill="currentColor" opacity="0.25" stroke="currentColor" stroke-width="1.8"/>'
        '</svg>'
    ),
    "lend": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9L12 3Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M12 12l8-4.5M12 12v9M12 12L4 7.5" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "borrow": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<circle cx="12" cy="12" r="9" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M12 8v8m0 0l-3-3m3 3l3-3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "sell": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M4 12V6a2 2 0 0 1 2-2h6l8 8-6 6-8-8Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<circle cx="8.5" cy="8.5" r="1.3" fill="currentColor"/>'
        '</svg>'
    ),
    "request": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4m0-4a1.5 1.5 0 0 1 3 0v4m0-3a1.5 1.5 0 0 1 3 0v5.5a5.5 5.5 0 0 1-11 0V11a1.5 1.5 0 0 1 2 0Z" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "lost": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<circle cx="11" cy="11" r="7" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M20 20l-4-4M11 8v3m0 2.5h.01" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "found": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M12 3l2.2 4.5 5 .7-3.6 3.5.9 5-4.5-2.4-4.5 2.4.9-5L4.8 8.2l5-.7L12 3Z" fill="currentColor" opacity="0.2" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "news": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M13.7 21a2 2 0 0 1-3.4 0" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    # Categories
    "Food & Essential": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M5 10h14l-1.5 9h-11L5 10Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M9 10V7a3 3 0 0 1 6 0v3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "Books & Education": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21V5.5Z" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '<path d="M4 18.5A2.5 2.5 0 0 1 6.5 16H20" stroke="currentColor" stroke-width="1.8"/>'
        '</svg>'
    ),
    "Electronics & Gadgets": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<rect x="3" y="5" width="18" height="12" rx="2" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M2 20h20" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "Clothing & Household": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M4 11l8-6 8 6v9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1v-9Z" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "Transport & Tools": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8Z" fill="currentColor" opacity="0.18" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "Sports & Fitness": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<path d="M6 7v10M18 7v10M3 9v6M21 9v6M6 12h12" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'
        '</svg>'
    ),
    "Community Events": (
        '<svg viewBox="0 0 24 24" fill="none" class="hh-svg-icon-sm" aria-hidden="true">'
        '<rect x="3" y="5" width="18" height="16" rx="3" fill="currentColor" opacity="0.16" stroke="currentColor" stroke-width="1.8"/>'
        '<path d="M3 10h18M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
}


@register.simple_tag
def hh_icon(name, extra_class=""):
    svg = ICONS.get(name, ICONS["posts"])
    if extra_class:
        svg = svg.replace('class="', f'class="{extra_class} ', 1)
    return mark_safe(svg)
