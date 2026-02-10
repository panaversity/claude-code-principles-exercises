# Employee Directory Page Specification

## Data Source

- Input: `company-data.json`
- Each employee record contains: `name`, `role`, `department`, `email`, `phone`, `location`, `start_date`, `photo_url`, `reports_to`

## Layout

- Page title: "Team Directory"
- Grouping: By department, alphabetical within each group
- Department order: Engineering, Product, Design, Marketing, Operations, Finance
- Card layout: 3 columns on desktop, 2 on tablet, 1 on mobile

## Employee Card Contents

Display in this exact order:

1. Photo (120x120px circle crop, fallback: initials on colored background)
2. Full name (bold, 16px)
3. Role title (regular, 14px, gray)
4. Department badge (colored pill: Engineering=#2563eb, Product=#7c3aed, Design=#db2777, Marketing=#ea580c, Operations=#059669, Finance=#ca8a04)
5. Email (linked, 13px)
6. Phone (13px, format: +1 (XXX) XXX-XXXX)
7. Office location (13px, with map pin icon)
8. Tenure: "Joined [Month Year]" (13px, light gray)

## Search

- Single search bar at top of page
- Searches: name, role, department, location
- Real-time filtering (no submit button)
- Show result count: "Showing X of Y team members"

## Missing Data Handling

- No photo: Show initials (first letter of first + last name) on department-colored circle
- No phone: Hide phone row entirely (do not show "N/A")
- No location: Show "Remote" with laptop icon instead of map pin

## Output Format

- Single HTML file with embedded CSS
- No external dependencies (no CDN links)
- Responsive design using CSS Grid
