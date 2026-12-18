# Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo (Thiết kế bảng dữ liệu doanh nghiệp hỗ trợ sửa trực tiếp, thao tác hàng loạt và hoàn tác)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-table-crud-bulk-actions-ux` | **License:** MIT

- **EN:** Designs high-productivity enterprise data tables supporting sorting, column management, inline editing, multi-row bulk actions, keyboard navigation, and safe undo flows.
- **VI:** **Thiết kế bảng dữ liệu doanh nghiệp hỗ trợ sửa trực tiếp, thao tác hàng loạt và hoàn tác** - Thiết kế bảng dữ liệu doanh nghiệp năng suất cao hỗ trợ sắp xếp, quản lý cột, chỉnh sửa nội tuyến, thao tác hàng loạt trên nhiều dòng, điều hướng bàn phím và cơ chế hoàn tác an toàn.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo** (**Thiết kế bảng dữ liệu doanh nghiệp hỗ trợ sửa trực tiếp, thao tác hàng loạt và hoàn tác**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing admin consoles, CRM/ERP lists, inventory managers, or financial ledgers.
- Fixing clunky tables that force full-page reloads for simple edits or lack multi-select bulk actions.
- Standardizing row selection, destructive bulk delete, and responsive horizontal scroll patterns.

**Sample Prompts (EN / VI):**
- *"Use `uxd-table-crud-bulk-actions-ux` to execute Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo for my current project."*
- *"Áp dụng skill `uxd-table-crud-bulk-actions-ux` (Thiết kế bảng dữ liệu doanh nghiệp hỗ trợ sửa trực tiếp, thao tác hàng loạt và hoàn tác) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing Enterprise Tables with Inline Edits, Bulk Actions, and Undo."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Design for fast visual scanning: left-align text, right-align numbers with tabular-nums, and keep row actions consistent.
- Surface contextual bulk action bars only when >= 1 row is selected, showing exact selection count and clear exit.
- Protect high-volume edits and deletes with non-blocking Undo toasts or explicit impact summaries before execution.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Row & Column Schema** | Columns, data types (text, currency, status, date, avatar), and typical row volume. |
| **CRUD & Bulk Operations** | Supported actions (create, inline edit, drawer edit, bulk status change, export, delete). |
| **Pagination / Virtualization** | Server-side pagination vs. infinite scroll vs. virtualized table. |
| **Density & Viewport Needs** | Compact vs. comfortable row density and mobile/tablet fallback requirements. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Row & Column Schema": "<Columns, data types (text, currency, status, dat>",
  "CRUD & Bulk Operations": "<Supported actions (create, inline edit, drawer e>",
  "Pagination / Virtualization": "<Server-side pagination vs. infinite scroll vs. v>",
  "Density & Viewport Needs": "<Compact vs. comfortable row density and mobile/t>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Structure Columns, Alignment, and Sticky Chrome
  - Pin selection checkbox and primary identifier column on the left, and row action menu ('...') on the right when horizontal scrolling is needed.
  - Use sticky table headers on vertical scroll and clear sort-direction indicators on sortable columns.

### Step 2: Design Multi-Select & Contextual Bulk Action Bar
  - Support header 'Select all on page' (with optional banner to 'Select all N matching items across pages') and Shift+Click range selection.
  - Display a floating or top contextual bar ('12 selected' + Edit Status, Export, Delete + Clear selection) without shifting page layout.

### Step 3: Specify Inline Editing & Validation
  - Indicate editable cells clearly on hover/focus; commit on Enter/blur and cancel on Escape.
  - Show inline cell spinner/error state if a save fails, keeping the user's edited value intact for retry.

### Step 4: Implement Safe Delete & Undo Flows
  - For single low-risk deletes or status changes, execute optimistically and show a 5-8s Undo toast.
  - For bulk deletes (> 1 item) or irreversible actions, require a confirmation modal stating exact item count and consequences.

### Step 5: Handle Density, Empty/Loading States, and Mobile
  - Provide Compact (36-40px row) vs. Default (48-52px row) density options when power users scan large sets.
  - Define skeleton rows matching column widths and a mobile card-list fallback for narrow viewports.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Alignment Rule: Left-align text/IDs/dates (ISO), right-align numbers/currencies/counts, center-align only compact icons/checkboxes.
- Bulk Confirmation Threshold: Single reversible action = optimistic + Undo toast; Bulk destructive action (>= 2 items) = explicit confirmation modal with count.
- Row Action Hygiene: Keep <= 2 primary inline icon actions + 1 overflow menu ('...') to avoid visual noise.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Losing row selection when changing sort order or navigating back from a detail drawer.
- [!] Center-aligning all columns, creating ragged zig-zag scanning lines.
- [!] Using hover-only row action buttons with no keyboard-focus reveal.

### Verification Checklist
- [ ] Table anatomy spec (header, sticky columns, alignment, density presets).
- [ ] Multi-select & contextual bulk-action bar interaction spec.
- [ ] Inline edit state machine (Idle -> Editing -> Saving -> Error/Saved) with keyboard shortcuts.
- [ ] Undo toast and bulk-delete confirmation guardrail spec.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-table-crud-bulk-actions-ux.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-table-crud-bulk-actions-ux` (Windows) or `~/.gemini/config/plugins/uxd-table-crud-bulk-actions-ux` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-table-crud-bulk-actions-ux/` into `.agents/skills/uxd-table-crud-bulk-actions-ux` or `.claude/skills/uxd-table-crud-bulk-actions-ux`.

### Repository Layout / Cấu trúc tệp
```text
uxd-table-crud-bulk-actions-ux/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-table-crud-bulk-actions-ux/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
