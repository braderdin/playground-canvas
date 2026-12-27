# shadcn-ui — components dialog table form tailwind radix install

- Category: IDE_Web_Editor_Desktop
- Library ID: /shadcn-ui/ui
- Source: Context7 MCP

### Install Dialog via shadcn CLI

Source: https://github.com/shadcn-ui/ui/blob/main/apps/v4/content/docs/components/aria/dialog.mdx

Add the Dialog component to your project using the shadcn CLI.

```bash
npx shadcn@latest add dialog
```

--------------------------------

### Install Table component via CLI

Source: https://github.com/shadcn-ui/ui/blob/main/apps/v4/content/docs/components/aria/table.mdx

Add the table component to your project using the shadcn CLI.

```bash
npx shadcn@latest add table
```

--------------------------------

### Install Radix UI dependency manually

Source: https://github.com/shadcn-ui/ui/blob/main/apps/v4/content/docs/components/radix/alert-dialog.mdx

Install the required Radix UI dependency for manual component setup.

```bash
npm install radix-ui
```

--------------------------------

### Manual install of radix-ui based components (Button/Popover/Dialog)

Source: https://github.com/shadcn-ui/ui/blob/main/apps/v4/content/docs/components/radix/button.mdx

The Manual installation tab of the Button component docs. The same steps apply to Popover and Dialog: install the `radix-ui` dependency, copy the component source (e.g. components/ui/button.tsx, components/ui/popover.tsx, components/ui/dialog.tsx) into your React project, and update the import paths to match your setup. These are the React components that internally use Radix UI primitives.

```markdown
<Step>Install the following dependencies:</Step>

```bash
npm install radix-ui
```

<Step>Copy and paste the following code into your project.</Step>

<ComponentSource
  name="button"
  title="components/ui/button.tsx"
  styleName="radix-nova"
/>

<Step>Update the import paths to match your project setup.</Step>
```

--------------------------------

### Radix dialog registry component source (manual installation)

Source: https://github.com/shadcn-ui/ui/blob/main/apps/v4/registry/bases/radix/ui/dialog.tsx

This is the authored dialog.tsx that the docs' Manual installation tab tells you to copy into components/ui/dialog.tsx for the radix (new-york-style) registry. Dialog spreads all props onto DialogPrimitive.Root, so controlled open/onOpenChange and nested Dialog roots pass through unchanged; DialogTrigger/DialogClose wrap the Radix primitives so asChild composes with other elements; and the default close button is rendered with the registry's Button via DialogPrimitive.Close asChild. Its registry metadata (registryDependencies: ["button"]) means installing dialog manually also requires button.tsx from the same folder (input.tsx is a standalone plain <input>, also in registry/bases/radix/ui/).

```typescript
"use client"

import * as React from "react"
import { cn } from "cn"
import { Dialog as DialogPrimitive } from "radix-ui"

import { Button } from "@/registry/bases/radix/ui/button"
import { IconPlaceholder } from "@/app/(create)/components/icon-placeholder"

function Dialog({
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Root>) {
  return <DialogPrimitive.Root data-slot="dialog" {...props} />
}

function DialogTrigger({
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Trigger>) {
  return <DialogPrimitive.Trigger data-slot="dialog-trigger" {...props} />
}

function DialogPortal({
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Portal>) {
  return <DialogPrimitive.Portal data-slot="dialog-portal" {...props} />
}

function DialogClose({
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Close>) {
  return <DialogPrimitive.Close data-slot="dialog-close" {...props} />
}

function DialogOverlay({
  className,
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Overlay>) {
  return (
    <DialogPrimitive.Overlay
      data-slot="dialog-overlay"
      className={cn("cn-dialog-overlay fixed inset-0 isolate z-50", className)}
      {...props}
    />
  )
}

function DialogContent({
  className,
  children,
  showCloseButton = true,
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Content> & {
  showCloseButton?: boolean
}) {
  return (
    <DialogPortal>
      <DialogOverlay />
      <DialogPrimitive.Content
        data-slot="dialog-content"
        className={cn(
          "cn-dialog-content fixed top-1/2 left-1/2 z-50 w-full -translate-x-1/2 -translate-y-1/2 outline-none",
          className
        )}
        {...props}
      >
        {children}
        {showCloseButton && (
          <DialogPrimitive.Close data-slot="dialog-close" asChild>
            <Button variant="ghost" className="cn-dialog-close" size="icon-sm">
              <IconPlaceholder
                lucide="XIcon"
                tabler="IconX"
                hugeicons="Cancel01Icon"
                phosphor="XIcon"
                remixicon="RiCloseLine"
              />
              <span className="sr-only">Close</span>
            </Button>
          </DialogPrimitive.Close>
        )}
      </DialogPrimitive.Content>
    </DialogPortal>
  )
}

function DialogHeader({ className, ...props }: React.ComponentProps<"div">) {
  return (
    <div
      data-slot="dialog-header"
      className={cn("cn-dialog-header flex flex-col", className)}
      {...props}
    />
  )
}

function DialogFooter({
  className,
  showCloseButton = false,
  children,
  ...props
}: React.ComponentProps<"div"> & {
  showCloseButton?: boolean
}) {
  return (
    <div
      data-slot="dialog-footer"
      className={cn(
        "cn-dialog-footer flex flex-col-reverse gap-2 sm:flex-row sm:justify-end",
        className
      )}
      {...props}
    >
      {children}
      {showCloseButton && (
        <DialogPrimitive.Close asChild>
          <Button variant="outline">Close</Button>
        </DialogPrimitive.Close>
      )}
    </div>
  )
}

function DialogTitle({
  className,
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Title>) {
  return (
    <DialogPrimitive.Title
      data-slot="dialog-title"
      className={cn("cn-dialog-title cn-font-heading", className)}
      {...props}
    />
  )
}

function DialogDescription({
  className,
  ...props
}: React.ComponentProps<typeof DialogPrimitive.Description>) {
  return (
    <DialogPrimitive.Description
      data-slot="dialog-description"
      className={cn("cn-dialog-description", className)}
      {...props}
    />
  )
}

export {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogOverlay,
  DialogPortal,
  DialogTitle,
  DialogTrigger,
}
```
