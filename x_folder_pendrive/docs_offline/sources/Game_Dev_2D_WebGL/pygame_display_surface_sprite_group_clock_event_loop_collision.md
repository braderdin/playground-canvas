# pygame — display surface sprite group clock event loop collision

- Category: Game_Dev_2D_WebGL
- Library ID: /pygame/pygame
- Source: Context7 MCP

### pygame.sprite.spritecollide()

Source: https://github.com/pygame/pygame/blob/main/docs/es/ref/sprite.md

Find sprites in a group that intersect another sprite. Returns a list of colliding sprites, optionally removing them from the group.

```APIDOC
## spritecollide(sprite, group, dokill, collided = None) -> Sprite_list

### Description
Return a list containing all Sprites in a Group that intersect with another Sprite. Intersection is determined by comparing the `Sprite.rect` attribute of each Sprite. The dokill argument controls whether colliding sprites are removed from the group. The collided argument is an optional callback function to calculate collision.

### Parameters
- **sprite** (Sprite) - Required - The sprite to test collisions against.
- **group** (Group) - Required - The group of sprites to check for collisions.
- **dokill** (bool) - Required - If True, colliding sprites are removed from the group.
- **collided** (callable) - Optional - A callback function that takes two sprites and returns a bool indicating collision. If not provided, sprites must have a 'rect' attribute.

### Return Value
- **Sprite_list** (list) - A list of all sprites in the group that collide with the given sprite.

### Example
```python
# See if the Sprite block has collided with anything in the Group block_list
# The True flag will remove the sprite in block_list
blocks_hit_list = pygame.sprite.spritecollide(player, block_list, True)

# Check the list of colliding sprites, and add one to the score for each one
for block in blocks_hit_list:
    score +=1
```

```

--------------------------------

### pygame.sprite > pygame.sprite.groupcollide()

Source: https://github.com/pygame/pygame/blob/main/docs/es/ref/sprite.md

### pygame.sprite.groupcollide()

Find all sprites that collide between two groups.
<br/>
groupcollide(group1, group2, dokill1, dokill2, collided = None) -> Sprite_dict
<br/>

This will find collisions between all the Sprites in two groups.
Collision is determined by comparing the `Sprite.rect` attribute of
each Sprite or by using the collided function if it is not None.

Every Sprite inside group1 is added to the return dictionary. The value for
each item is the list of Sprites in group2 that intersect.

If either dokill argument is True, the colliding Sprites will be removed
from their respective Group.

The collided argument is a callback function used to calculate if two sprites are
colliding. It should take two sprites as values and return a bool value
indicating if they are colliding. If collided is not passed, then all
sprites must have a "rect" value, which is a rectangle of the sprite area,
which will be used to calculate the collision.

--------------------------------

### Collision Detection

Source: https://github.com/pygame/pygame/blob/main/docs/reST/tut/SpriteIntro.rst

### Collision Detection

The sprite module also comes with two very generic collision detection
functions.  For more complex games, these really won't work for you, but you
can easily grab the source code for them, and modify them as needed.

Here's a summary of what they are, and what they do.

> [`spritecollide(sprite, group, dokill, collided = None) -> list`](../ref/sprite.md#pygame.sprite.spritecollide)

> > This checks for collisions between a single sprite and the sprites in a group.
> > It requires a "rect" attribute for all the sprites used. It returns a list of
> > all the sprites that overlap with the first sprite. The "dokill" argument is a
> > boolean argument. If it is true, the function will call the `kill()` method
> > on all the sprites. This means the last reference to each sprite is probably in
> > the returned list. Once the list goes away so do the sprites.  A quick example
> > of using this in a loop

> > ```default
> > >>> for bomb in sprite.spritecollide(player, bombs, 1):
> > ...     boom_sound.play()
> > ...     Explosion(bomb, 0)
> > ```

> > This finds all the sprites in the "bomb" group that collide with the player.
> > Because of the "dokill" argument it deletes all the crashed bombs. For each
> > bomb that did collide, it plays a "boom" sound effect, and creates a new
> > `Explosion` where the bomb was. (Note, the `Explosion` class here knows to
> > add each instance to the appropriate class, so we don't need to store it in a
> > variable, that last line might feel a little "funny" to you python programmers.)

--------------------------------

### pygame.sprite.spritecollideany()

Source: https://github.com/pygame/pygame/blob/main/docs/es/ref/sprite.md

Simple test if a sprite intersects anything in a group. Returns a single sprite from the group on collision, or None if no collision.

```APIDOC
## pygame.sprite.spritecollideany()

### Description
Simple test if a sprite intersects anything in a group. If the sprite collides with any single sprite in the group, a single sprite from the group is returned. On no collision None is returned.

### Method
Function

### Signature
spritecollideany(sprite, group, collided = None) -> Sprite
spritecollideany(sprite, group, collided = None) -> None

### Parameters
- **sprite** (Sprite) - Required - The sprite to test for collision.
- **group** (Group) - Required - The group of sprites to test against.
- **collided** (callable) - Optional - A callback function used to calculate if two sprites are colliding. It should take two sprites as values and return a bool value indicating if they are colliding. If not passed, all sprites must have a "rect" value.

### Returns
- **Sprite** - A single sprite from the group that collides with the given sprite.
- **None** - If no collision.

### Behavior
- If you don't need all the features of the `pygame.sprite.spritecollide()` function, this function will be a bit quicker.
```

--------------------------------

### pygame.sprite.collide_mask()

Source: https://github.com/pygame/pygame/blob/main/docs/es/ref/sprite.md

Collision detection between two sprites using masks. Returns the first point of intersection or None if no collision.

```APIDOC
## pygame.sprite.collide_mask()

### Description
Collision detection between two sprites, using masks. Tests for collision by checking if their bitmasks overlap. Returns the first point of intersection or None if no collision.

### Method
Function

### Signature
collide_mask(sprite1, sprite2) -> (int, int)
collide_mask(sprite1, sprite2) -> None

### Parameters
- **sprite1** (Sprite) - Required - The first sprite to test for collision.
- **sprite2** (Sprite) - Required - The second sprite to test for collision.

### Behavior
- If the sprites have a `mask` attribute, it is used as the mask; otherwise, a mask is created from the sprite's `image` using `pygame.mask.from_surface()`.
- Sprites must have a `rect` attribute; the `mask` attribute is optional.
- The collision point is offset from `sprite1`'s mask's topleft corner (which is always (0, 0)). It is a position within the mask and not related to the actual screen position of `sprite1`.
- This function is intended to be passed as a `collided` callback to group collide functions.

### Returns
- **tuple(int, int)** - First point of collision between the masks.
- **None** - If no collision.

### Notes
- To increase performance, create and set a `mask` attribute for all sprites that will use this function. Otherwise, each call creates new masks.
- A new mask needs to be recreated each time a sprite's image is changed (e.g., if a new image is used or the existing image is rotated).

### Example
```default
# Example of mask creation for a sprite.
sprite.mask = pygame.mask.from_surface(sprite.image)
```

### Version
New in pygame 1.8.0.
```
