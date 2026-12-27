# framer-motion — motion animate variants scroll layout transitions

- Category: IDE_Web_Editor_Desktop
- Library ID: /grx7/framer-motion
- Source: Context7 MCP

### Variants parent-child orchestration: delayChildren + staggerChildren

Source: https://github.com/grx7/framer-motion/blob/main/packages/framer-motion/src/types.ts

Official JSDoc (from the source types) showing the canonical reusable-variants pattern: a container variant object with delayChildren/staggerChildren defined on its transition, item variants for children, and labels passed to initial/animate on the parent so each motion.li animates in sequence.

```typescript
    /**
     * When using variants, children animations will start after this duration
     * (in seconds). You can add the `transition` property to both the `Frame` and the `variant` directly. Adding it to the `variant` generally offers more flexibility, as it allows you to customize the delay per visual state.
     *
     * ```jsx
     * const container = {
     *   hidden: { opacity: 0 },
     *   show: {
     *     opacity: 1,
     *     transition: {
     *       delayChildren: 0.5
     *     }
     *   }
     * }
     *
     * const item = {
     *   hidden: { opacity: 0 },
     *   show: { opacity: 1 }
     * }
     *
     * return (
     *   <motion.ul
     *     variants={container}
     *     initial="hidden"
     *     animate="show"
     *   >
     *     <motion.li variants={item} />
     *     <motion.li variants={item} />
     *   </motion.ul>
     * )
     * ```
     *
     * @public
     */
    delayChildren?: number

    /**
     * When using variants, animations of child components can be staggered by this
     * duration (in seconds).
     *
     * For instance, if `staggerChildren` is `0.01`, the first child will be
     * delayed by `0` seconds, the second by `0.01`, the third by `0.02` and so
     * on.
     *
     * The calculated stagger delay will be added to `delayChildren`.
     *
     * ```jsx
     * const container = {
     *   hidden: { opacity: 0 },
     *   show: {
     *     opacity: 1,
     *     transition: {
     *       staggerChildren: 0.5
     *     }
     *   }
     * }
     *
     * const item = {
     *   hidden: { opacity: 0 },
     *   show: { opacity: 1 }
     * }
     *
     * return (
     *   <motion.ol
     *     variants={container}
     *     initial="hidden"
     *     animate="show"
     *   >
     *     <motion.li variants={item} />
     *     <motion.li variants={item} />
     *   </motion.ol>
     * )
     * ```
     *
     * @public
     */
    staggerChildren?: number
```

--------------------------------

### Layout transition with the layout prop

Source: https://github.com/grx7/framer-motion/blob/main/dev/react/src/examples/Animation-layout-size.tsx

Minimal dev example of layout transitions: a motion.div with the layout prop animates its size (height) change using a custom transition, showing how layout changes are turned into animations via Framer Motion's layout projection.

```typescript
export const App = () => {
    const [open, cycle] = useCycle(false, true)

    return (
        <div
            onClick={() => cycle()}
            style={{
                position: "fixed",
                top: 0,
                left: 0,
                right: 0,
                bottom: 0,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
            }}
        >
            <motion.div
                layout
                transition={{ duration: 2 }}
                initial={{ borderRadius: 20 }}
                style={{
                    ...style,
                    height: open ? 300 : 100,
                }}
            />
        </div>
    )
}
```

--------------------------------

### applyTransform: re-applying scroll offset during projection animation

Source: https://github.com/grx7/framer-motion/blob/main/packages/framer-motion/src/projection/node/create-projection-node.ts

During a layout animation inside a scroll container, applyTransform re-applies each layoutScroll ancestor's negative scroll offset to the target box while building the projection transform, so the animated element is rendered at the correct position relative to the scrolled container rather than at the unscrolled position.

```typescript
        applyTransform(box: Box, transformOnly = false): Box {
            const withTransforms = createBox()
            copyBoxInto(withTransforms, box)
            for (let i = 0; i < this.path.length; i++) {
                const node = this.path[i]

                if (
                    !transformOnly &&
                    node.options.layoutScroll &&
                    node.scroll &&
                    node !== node.root
                ) {
                    transformBox(withTransforms, {
                        x: -node.scroll.offset.x,
                        y: -node.scroll.offset.y,
                    })
                }

                if (!hasTransform(node.latestValues)) continue
                transformBox(withTransforms, node.latestValues)
            }

            if (hasTransform(this.latestValues)) {
                transformBox(withTransforms, this.latestValues)
            }

            return withTransforms
        }
```

--------------------------------

### Child motion components inherit initial and animate labels from MotionContext

Source: https://github.com/grx7/framer-motion/blob/main/packages/framer-motion/src/motion/utils/use-visual-state.ts

When a child is a variant node that is not itself controlling variants and inherit is not false, its undefined initial and animate props are filled in from the parent's MotionContext (i.e. the variant labels passed down the tree), and initial===false blocks the initial animation.

```typescript
    let { initial, animate } = props
    const isControllingVariants = checkIsControllingVariants(props)
    const isVariantNode = checkIsVariantNode(props)

    if (
        context &&
        isVariantNode &&
        !isControllingVariants &&
        props.inherit !== false
    ) {
        if (initial === undefined) initial = context.initial
        if (animate === undefined) animate = context.animate
    }
```

--------------------------------

### Reduced motion makes transform reveals snap instantly instead of animating

Source: https://github.com/grx7/framer-motion/blob/main/packages/framer-motion/src/animation/interfaces/visual-element-target.ts

When reduced motion is active (e.g. `reducedMotion="user"` on a device with the setting enabled), any transform prop targeted by a `whileInView` reveal (like `y`) is animated with `{ type: false }`, meaning it jumps straight to its final value rather than tweening, while non-transform values such as `opacity` still animate. The viewport/once trigger itself is unaffected — the reveal still happens, just without the transform animation.

```typescript
        value.start(
            animateMotionValue(
                key,
                value,
                valueTarget,
                visualElement.shouldReduceMotion && transformProps.has(key)
                    ? { type: false }
                    : valueTransition,
                visualElement,
                isHandoff,
                addValueToWillChange(visualElement, key)
            )
        )
```
