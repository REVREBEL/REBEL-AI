# REVREBEL Persona Database — Decision Flowcharts

## 🎯 Visual Decision Guides

These ASCII flowcharts help you quickly determine the correct approach for your use case.

---

## 📊 Flowchart 1: Which API Protocol Should I Use?

```
┌─────────────────────────────────────────────┐
│   QUESTION: What are you building?          │
└─────────────────┬───────────────────────────┘
                  │
         ┌────────┴────────┐
         │                 │
    ┌────▼─────┐      ┌────▼─────┐
    │   GPT    │      │  Other   │
    │ Custom   │      │  (Claude,│
    │ Action?  │      │  Script, │
    │          │      │   Web)   │
    └────┬─────┘      └────┬─────┘
         │                 │
         │           ┌─────┴──────┐
         │           │            │
         │      ┌────▼─────┐ ┌────▼─────┐
         │      │  Python  │ │   Any    │
         │      │  Script  │ │   Other  │
         │      │    or    │ │ Language │
         │      │  Claude  │ │          │
         │      │          │ │          │
         │      └────┬─────┘ └────┬─────┘
         │           │            │
    ┌────▼───────────▼────┐  ┌────▼──────────────┐
    │   USE REST API V2    │  │ USE PYTHON SDK OR │
    │                      │  │   REST API V2     │
    │  • camelCase fields  │  │                   │
    │  • id (not primary_  │  │ Choose based on:  │
    │    key)              │  │ • Language fit    │
    │  • All endpoints     │  │ • Team expertise  │
    │    start with /v2/   │  │ • Performance     │
    │                      │  │   needs           │
    └──────────────────────┘  └───────────────────┘
```

**Key Decision Points:**
1. **GPT Custom Actions?** → MUST use REST API V2 (GPTs cannot execute Python)
2. **Python Environment?** → Python SDK recommended (better dev experience)
3. **Other Language?** → REST API V2 (universal HTTP)

---

## 🔍 Flowchart 2: Field Name Decision Tree

```
┌────────────────────────────────────────────┐
│   QUESTION: Which field name do I use?    │
└────────────────┬───────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
   ┌────▼─────┐      ┌────▼─────┐
   │   Using  │      │  Using   │
   │   REST   │      │  Python  │
   │   API?   │      │   SDK?   │
   └────┬─────┘      └────┬─────┘
        │                 │
        │                 │
   ┌────▼──────────┐ ┌────▼──────────┐
   │  camelCase    │ │  snake_case   │
   │               │ │               │
   │ collectionName│ │collection_name│
   │ annsField     │ │anns_field     │
   │ outputFields  │ │output_fields  │
   │               │ │               │
   │ PRIMARY KEY:  │ │ PRIMARY KEY:  │
   │    id         │ │  primary_key  │
   └───────────────┘ └───────────────┘
```

**Quick Memory Aid:**
- REST = JSON conventions = **camelCase**
- Python = PEP 8 style = **snake_case**

---

## 🚀 Flowchart 3: Implementation Workflow

```
┌──────────────────────────────────────────┐
│   START: New Integration                │
└───────────────┬──────────────────────────┘
                │
           ┌────▼─────┐
           │  Step 1: │
           │ Choose   │
           │ Protocol │
           └────┬─────┘
                │
           ┌────▼─────┐
           │  Step 2: │
           │ Gather   │
           │ Endpoint │
           │ & Token  │
           └────┬─────┘
                │
           ┌────▼─────┐
           │  Step 3: │
           │   Test   │
           │Connection│
           └────┬─────┘
                │
          ┌─────┴──────┐
          │            │
     ┌────▼────┐  ┌────▼────┐
     │SUCCESS? │  │ FAILED? │
     └────┬────┘  └────┬────┘
          │            │
          │       ┌────▼─────────────┐
          │       │ Check:           │
          │       │ • Correct URL?   │
          │       │ • Valid token?   │
          │       │ • Network OK?    │
          │       └──────────────────┘
          │
     ┌────▼─────┐
     │  Step 4: │
     │Try Simple│
     │  Query   │
     └────┬─────┘
          │
          │
     ┌────▼─────┐
     │  Step 5: │
     │  Insert  │
     │Test Data │
     └────┬─────┘
          │
          │
     ┌────▼─────┐
     │  Step 6: │
     │  Search  │
     │   Test   │
     └────┬─────┘
          │
          │
     ┌────▼─────┐
     │  Step 7: │
     │ Delete   │
     │Test Data │
     └────┬─────┘
          │
     ┌────▼──────────┐
     │  PRODUCTION   │
     │     READY!    │
     └───────────────┘
```

**Estimated Time:**
- Steps 1-3: 5 minutes
- Steps 4-7: 10-15 minutes
- **Total:** ~20 minutes

---

## 🐛 Flowchart 4: Error Troubleshooting

```
┌──────────────────────────────────────────┐
│   ERROR OCCURRED                         │
└───────────────┬──────────────────────────┘
                │
         ┌──────┴──────┐
         │  Error Type │
         └──────┬──────┘
                │
    ┌───────────┼───────────┐
    │           │           │
┌───▼────┐ ┌───▼────┐ ┌───▼────┐
│ Field  │ │ Auth   │ │Vector  │
│ Name   │ │ Error  │ │Dimension│
│ Error  │ │        │ │ Error  │
└───┬────┘ └───┬────┘ └───┬────┘
    │          │          │
    │          │          │
┌───▼──────────────┐ ┌───▼──────────────┐ ┌───▼──────────────┐
│ Check:           │ │ Check:           │ │ Check:           │
│                  │ │                  │ │                  │
│ 1. Using REST?   │ │ 1. Token format  │ │ 1. Text = 1536   │
│    Use camelCase │ │    correct?      │ │    dimensions    │
│                  │ │                  │ │                  │
│ 2. Using Python? │ │ 2. Bearer header │ │ 2. Image = 512   │
│    Use snake_case│ │    present?      │ │    dimensions    │
│                  │ │                  │ │                  │
│ 3. Primary key:  │ │ 3. Token valid?  │ │ 3. Using correct │
│    REST = id     │ │                  │ │    embedding     │
│    Python = key  │ │ 4. URL correct?  │ │    model?        │
└──────────────────┘ └──────────────────┘ └──────────────────┘
```

---

## 📋 Flowchart 5: Filter Expression Builder

```
┌──────────────────────────────────────────┐
│   GOAL: Build Filter Expression         │
└───────────────┬──────────────────────────┘
                │
         ┌──────┴──────┐
         │  What do I  │
         │   want to   │
         │   filter?   │
         └──────┬──────┘
                │
    ┌───────────┼───────────┐
    │           │           │
┌───▼────┐ ┌───▼────┐ ┌───▼────┐
│Single  │ │Multiple│ │Complex │
│Condition│ │Conditions│ │Logic  │
└───┬────┘ └───┬────┘ └───┬────┘
    │          │          │
    │          │          │
┌───▼──────────────┐ ┌───▼──────────────┐ ┌───▼──────────────┐
│ Pattern:         │ │ Pattern:         │ │ Pattern:         │
│                  │ │                  │ │                  │
│ field == "value" │ │ field1 == "val1" │ │ (field1 == "v1"  │
│                  │ │ && field2 == "v2"│ │  && field2 > 0.5)│
│ Examples:        │ │                  │ │ || field3 == "v3"│
│                  │ │ Examples:        │ │                  │
│ status == "act.."│ │                  │ │ Use parentheses  │
│ weight > 0.8     │ │ status == "act.."│ │ for grouping!    │
│ module contains  │ │ && weight > 0.8  │ │                  │
│   "Brand"        │ │ && created_ym >= │ │                  │
│                  │ │   "2025-10"      │ │                  │
└──────────────────┘ └──────────────────┘ └──────────────────┘
```

**Filter Operators:**
- Equality: `==` (NOT `=`)
- Inequality: `!=`
- Greater/Less: `>`, `<`, `>=`, `<=`
- Array: `in`, `contains`
- Logic: `&&` (AND), `||` (OR), `not`

---

## 🎯 Flowchart 6: Collection Selection

```
┌──────────────────────────────────────────┐
│   QUESTION: Which collection do I need? │
└───────────────┬──────────────────────────┘
                │
         ┌──────┴──────┐
         │  What type  │
         │  of data?   │
         └──────┬──────┘
                │
    ┌───────────┼──────────────┬─────────────┐
    │           │              │             │
┌───▼────┐ ┌───▼────┐ ┌───────▼──────┐ ┌───▼────┐
│Brand   │ │Conver- │ │   Visual     │ │ Best   │
│Person- │ │sation  │ │   Assets     │ │Practice│
│ality   │ │Insights│ │              │ │ Advice │
└───┬────┘ └───┬────┘ └───────┬──────┘ └───┬────┘
    │          │              │             │
    │          │              │             │
┌───▼──────────────┐ ┌────▼──────────┐ ┌───▼──────────────┐
│persona_revrebel  │ │prod_doc_search│ │prod_recommenda..│
│                  │ │               │ │                  │
│ • 1536-dim       │ │ • 1536-dim    │ │ • 1536-dim       │
│ • Brand voice    │ │ • Discoveries │ │ • Strategic      │
│ • Personality    │ │ • Insights    │ │   guidance       │
│ • Cultural DNA   │ │ • Chat logs   │ │ • Tips           │
└──────────────────┘ └───────────────┘ └──────────────────┘
                             │
                    ┌────────▼──────────┐
                    │prod_asset_embed...│
                    │                   │
                    │ • 512-dim         │
                    │ • Logos           │
                    │ • Colors          │
                    │ • Visual style    │
                    └───────────────────┘
```

**Quick Guide:**
- **Brand personality/voice?** → `persona_revrebel`
- **Past conversations?** → `prod_doc_search`
- **Visual assets?** → `prod_asset_embeddings`
- **Strategic advice?** → `prod_recommendations`

---

## 🔄 Flowchart 7: Update vs Insert Decision

```
┌──────────────────────────────────────────┐
│   QUESTION: Does this entity exist?      │
└───────────────┬──────────────────────────┘
                │
         ┌──────┴──────┐
         │   Query     │
         │ by primary  │
         │    key      │
         └──────┬──────┘
                │
          ┌─────┴──────┐
          │            │
     ┌────▼────┐  ┌────▼────┐
     │ EXISTS  │  │NOT FOUND│
     └────┬────┘  └────┬────┘
          │            │
          │            │
     ┌────▼─────┐ ┌────▼─────┐
     │ Do you   │ │   Use    │
     │  want to │ │  INSERT  │
     │ update?  │ │          │
     └────┬─────┘ └──────────┘
          │
    ┌─────┴──────┐
    │            │
┌───▼───┐   ┌───▼───┐
│  YES  │   │  NO   │
└───┬───┘   └───┬───┘
    │           │
┌───▼─────┐ ┌───▼────────┐
│  Use    │ │  Leave as  │
│ UPSERT  │ │  is (do    │
│   or    │ │  nothing)  │
│ UPDATE  │ │            │
└─────────┘ └────────────┘
```

**Operation Guide:**
- **New entity?** → Use `insert`
- **Update existing?** → Use `upsert` or query + update
- **Not sure if exists?** → Use `upsert` (safe)

---

## 📖 How to Use These Flowcharts

### **For Quick Decisions:**
1. Find relevant flowchart
2. Follow the decision path
3. Implement the outcome

### **For Learning:**
1. Review all flowcharts
2. Trace different paths
3. Understand decision logic

### **For Training:**
1. Print or bookmark this page
2. Reference during implementation
3. Share with team members

---

## 🎓 Legend

### **Flowchart Symbols:**

```
┌──────┐
│ Box  │  = Decision point or action
└──────┘

   │
   ▼     = Flow direction

 ┌─┴─┐
 │   │   = Split/branch in path

┌────┐
│▼▼▼▼│  = Final outcome/result
└────┘
```

---

## 💡 Pro Tips

1. **Save this page** — Reference during development
2. **Print flowchart #1** — Keep near your desk
3. **Share with team** — Ensure alignment
4. **Update as needed** — Add project-specific decisions

---

**Document Version:** 1.0  
**Part Of:** REVREBEL Persona Database Documentation V2.0  
**Last Updated:** October 31, 2025