# tanstack-table — useReactTable getCoreRowModel getSortedRowModel filter

- Category: Web_Browser_SQL_State_JS
- Library ID: /tanstack/table
- Source: Context7 MCP

### Full migration example: v8 useReactTable to v9 tableFeatures and useTable

Source: https://github.com/tanstack/table/blob/main/docs/framework/preact/guide/migrating.md

Shows the complete migration from v8's `useReactTable` with `getCoreRowModel`, `getFilteredRowModel`, `getSortedRowModel`, `getPaginationRowModel`, `sortingFns`, and `filterFns` to v9's `tableFeatures` with feature slots and row model factories. The v8 code uses the React adapter through preact/compat; the v9 code uses `@tanstack/preact-table`.

```tsx
// v8 / before: React adapter through preact/compat
import {
  getCoreRowModel,
  getFilteredRowModel,
  getPaginationRowModel,
  getSortedRowModel,
  sortingFns,
  filterFns,
  useReactTable,
} from '@tanstack/react-table'

const table = useReactTable({
  columns,
  data,
  getCoreRowModel: getCoreRowModel(),
  getFilteredRowModel: getFilteredRowModel(),
  getSortedRowModel: getSortedRowModel(),
  getPaginationRowModel: getPaginationRowModel(),
  sortingFns,
  filterFns,
})
```

```tsx
// v9
import {
  columnFilteringFeature,
  createFilteredRowModel,
  createPaginatedRowModel,
  createSortedRowModel,
  filterFns,
  rowPaginationFeature,
  rowSortingFeature,
  sortFns,
  tableFeatures,
  useTable,
} from '@tanstack/preact-table'

const features = tableFeatures({
  columnFilteringFeature,
  rowPaginationFeature,
  rowSortingFeature,
  filteredRowModel: createFilteredRowModel(),
  sortedRowModel: createSortedRowModel(),
  paginatedRowModel: createPaginatedRowModel(),
  filterFns,
  sortFns,
})

const table = useTable({
  features,
  columns,
  data,
})
```

--------------------------------

### Replace useReactTable with useTable

Source: https://github.com/tanstack/table/blob/main/packages/react-table/skills/migrate-v8-to-v9/references/adapter-migration.md

Replaces useReactTable with useTable from @tanstack/react-table. Explicitly configures features, row models, filter and sort functions via tableFeatures. Prefer explicit features over stockFeatures; useLegacyTable is deprecated and only for temporary migration.

```tsx
import {
  columnFilteringFeature,
  createFilteredRowModel,
  createSortedRowModel,
  filterFn_includesString,
  rowSortingFeature,
  sortFn_alphanumeric,
  tableFeatures,
  useTable,
} from '@tanstack/react-table'

const features = tableFeatures({
  columnFilteringFeature,
  rowSortingFeature,
  filteredRowModel: createFilteredRowModel(),
  sortedRowModel: createSortedRowModel(),
  filterFns: { includesString: filterFn_includesString },
  sortFns: { alphanumeric: sortFn_alphanumeric },
})

const table = useTable({ features, columns, data })
```

--------------------------------

### Controlled sorting state: SortingState with onSortingChange and v8-style row models

Source: https://github.com/tanstack/table/blob/main/examples/react/basic-use-legacy-table/src/main.tsx

From the basic-use-legacy-table example: wires the classic v8-style sorting pattern requested by the user - SortingState held in React state, passed via state.sorting + onSortingChange, with getCoreRowModel()/getSortedRowModel() row model options. It uses useLegacyTable, the documented v9 compatibility hook that accepts the v8-style API in place of useReactTable.

```typescript
  const [sorting, setSorting] = React.useState<SortingState>([])
// ...
  // Using useLegacyTable with the v8-style API!
  // Notice how we use get*RowModel() options instead of rowModels
  // and we don't need to define features
  const table = useLegacyTable({
    key: 'basic-use-legacy-table', // needed for devtools
    columns,
    data,
    // V8-style row model options (these are mapped to v9 rowModels under the hood)
    getCoreRowModel: getCoreRowModel(),
    getFilteredRowModel: getFilteredRowModel(), // client side filtering
    getSortedRowModel: getSortedRowModel(), // client side sorting
    getPaginationRowModel: getPaginationRowModel(),
    state: {
      columnFilters,
      pagination,
      sorting,
    },
    onColumnFiltersChange: setColumnFilters,
    onPaginationChange: setPagination,
    onSortingChange: setSorting,
    // Debug options work the same
    debugTable: true,
    debugColumns: true,
  })
```

--------------------------------

### Core Breaking Changes > New Required `features` Table Option

Source: https://github.com/tanstack/table/blob/main/docs/framework/react/guide/migrating.md

### New Required `features` Table Option

In Table V9, you must explicitly declare which features your table uses. Features, Row Models, and Row Model processing "Fns" are defined on the new `features` table option.

In Table V8, all features were bundled and included in the `useReactTable` hook. In Table V9, you import only what you need.

```tsx
// Table V8
import {
  useReactTable,
  getCoreRowModel,
  getSortedRowModel,
  sortingFns,
} from '@tanstack/react-table'

const table = useReactTable({
  columns,
  data,
  getCoreRowModel: getCoreRowModel(),
  getSortedRowModel: getSortedRowModel(),
  sortingFns,
})

// Table V9
import {
  useTable,
  tableFeatures,
  rowSortingFeature,
  createSortedRowModel,
  sortFns,
} from '@tanstack/react-table'

// All table options that concern including code modules (features, row models, Fns, etc.)
const features = tableFeatures({
  rowSortingFeature, // new - import and pass the feature you want to use
  sortedRowModel: createSortedRowModel(), // now row models are defined on the features object
  sortFns, // now Fns are defined on the features object
  // ...more features, row models, etc.
})

const table = useTable({
  features, // new required option
  columns,
  data,
})
```

--------------------------------

### getCoreRowModel

Source: https://github.com/tanstack/table/blob/main/docs/reference/index/interfaces/Table_Internal.md

Returns the core row model before any processing has been applied.

```APIDOC
## getCoreRowModel

### Description
Returns the core row model before any processing has been applied.

### Method
Function

### Signature
```ts
getCoreRowModel: () => RowModel<TFeatures, TData>;
```

### Returns
- `RowModel<TFeatures, TData>` - The core row model.

### Inherited From
`Table_RowModels.getCoreRowModel`
```
