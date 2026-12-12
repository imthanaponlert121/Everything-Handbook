# Idea and goal
One public place for notes, guides, code snippets and sources, so they can be found again and shared. Success: a new page takes minutes and the checks stay green.
Out of scope: blog posts, diaries and private writing.

# Stack
Pages: Markdown
Tooling: Python 3, Bash
API: no. Database: no. Tests: yes. Deploy target: no.

# Features
Must
F1 Pages grouped into notes, guides, code and sources.
F2 One command creates a page from a template.
F3 Folder lists are generated.
F4 Checks catch missing fields and broken links.
Later
F5 A searchable website.

# User case scenarios
S1 (F2): User must be able to start a page so that writing begins at once. Done when: the file exists with today's date.
S2 (F4): User must be able to trust links so that readers hit no dead ends. Done when: CI fails on a broken relative link.

# Decisions log
- Blog posts live in personal-website-blog - one job per repo.
- Writing CC BY 4.0, code MIT - fits each kind.
- No diaries folder - owner keeps diaries separately.

# Open questions
None
