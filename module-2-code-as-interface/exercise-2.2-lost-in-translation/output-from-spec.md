<!-- NOTE: This is a simplified representation. The actual output from the code spec
     would be a full HTML file with embedded CSS, responsive grid layout, search
     functionality, photo circles, department badges, and proper missing-data handling.

     Below is a text summary of what the spec-based output contains, for comparison
     with the prose-based output. -->

# Output Summary: Spec-Based Employee Directory

## Format

- Single HTML file with embedded CSS (no external dependencies)
- Responsive CSS Grid: 3 columns desktop, 2 tablet, 1 mobile
- Live search bar at top with result count

## Department Order (as specified)

1. Engineering (4 people)
2. Product (3 people)
3. Design (3 people)
4. Marketing (3 people)
5. Operations (3 people)
6. Finance (2 people)

## Card Content for Each Employee (example: Sara Hashmi)

- **Photo**: Initials "SH" on blue (#2563eb) circle (no photo available)
- **Name**: Sara Hashmi (bold, 16px)
- **Role**: VP of Engineering (regular, 14px, gray)
- **Badge**: Blue "Engineering" pill
- **Email**: sara@company.com (linked)
- **Phone**: +1 (212) 555-1001
- **Location**: New York (map pin icon)
- **Tenure**: "Joined March 2021"

## Missing Data Handling Examples

- **Priya Sharma**: No phone -> phone row hidden (not "N/A"), No location -> shows "Remote" with laptop icon
- **Tariq Abbas**: No photo -> initials "TA" on pink (#db2777) Design-colored circle, No phone -> hidden, No location -> "Remote"
- **David Kim**: No photo -> initials "DK" on purple (#7c3aed) Product-colored circle

## Search

- Filters in real-time as you type
- Shows: "Showing 18 of 18 team members" (updates as filtered)
- Searches across: name, role, department, location

## Key Differences from Prose Output

1. HTML page vs markdown table
2. Visual cards with photos vs text-only rows
3. Search functionality vs static page
4. Department-colored badges vs no visual distinction
5. Responsive layout vs fixed-width tables
6. Graceful missing data handling vs "N/A" strings
7. Specified department order vs alphabetical
8. Tenure shown vs not included
9. Location shown vs not included
