# phaser — scene preload create update physics arcade sprite input

- Category: Game_Dev_2D_WebGL
- Library ID: /phaserjs/phaser
- Source: Context7 MCP

### Quick start: Arcade Physics scene with static platforms, player, and collider

Source: https://github.com/phaserjs/phaser/blob/master/skills/physics-arcade/SKILL.md

Sets up a Phaser scene with arcade physics, a static group for platforms, a player sprite with world bounds, and a collider. In update, uses cursor keys to set horizontal velocity and jump when blocked.down is true. Requires a game config with arcade physics and gravity.

```javascript
class Game extends Phaser.Scene
{
    create ()
    {
        const { width, height } = this.scale;

        this.platforms = this.physics.add.staticGroup();
        this.platforms.create(width / 2, height - 16, 'ground').setDisplaySize(width, 32).refreshBody();
        this.platforms.create(700, 500, 'ground');

        this.player = this.physics.add.sprite(100, height - 200, 'hero');
        this.player.setCollideWorldBounds(true);

        this.physics.add.collider(this.player, this.platforms);

        this.cursors = this.input.keyboard.createCursorKeys();
    }

    update ()
    {
        const { left, right, up } = this.cursors;

        this.player.setVelocityX(left.isDown ? -200 : right.isDown ? 200 : 0);

        //  blocked.down: resting on a static body, an immovable body, a tile or the world bounds
        if (up.isDown && this.player.body.blocked.down)
        {
            this.player.setVelocityY(-520);
        }
    }
}

new Phaser.Game({
    type: Phaser.AUTO,
    width: 1024,
    height: 768,
    physics: {
        default: 'arcade',
        arcade: { gravity: { y: 900 }, debug: false }
    },
    scene: Game
});
```

--------------------------------

### Quick start: load assets in preload with this.load

Source: https://github.com/phaserjs/phaser/blob/master/skills/loading-assets/SKILL.md

Use in a Scene's preload method to queue files; the Loader starts automatically after preload and assets are ready in create. setPath sets a base directory for all subsequent loads.

```javascript
class Game extends Phaser.Scene
{
    preload ()
    {
        this.load.setPath('assets/');
        this.load.image('sky', 'sky.png');
        this.load.spritesheet('dude', 'dude.png', { frameWidth: 32, frameHeight: 48 });
        this.load.atlas('ui', 'ui.png', 'ui.json');
        this.load.audio('jump', [ 'jump.ogg', 'jump.mp3' ]);
    }

    create ()
    {
        //  Everything queued in preload is ready here
        this.add.image(this.scale.width / 2, this.scale.height / 2, 'sky');
    }
}
```

--------------------------------

### Scene preload spritesheet

Source: https://github.com/phaserjs/phaser/blob/master/skills/loading-assets/SKILL.md

The standard Phaser Scene pattern: queue a sprite sheet in preload() with this.load.spritesheet() (fixed frame size), then use the loaded texture in create(). Directly answers how to preload a spritesheet in a scene.

```javascript
preload() {
    // Queue files - they don't load immediately
    this.load.image('sky', 'assets/sky.png');
    this.load.spritesheet('dude', 'assets/dude.png', { frameWidth: 32, frameHeight: 48 });
    this.load.audio('jump', 'assets/jump.mp3');
}

create() {
    // All assets above are now available
    this.add.image(400, 300, 'sky');
    this.add.sprite(100, 450, 'dude');
    this.sound.play('jump');
}
```

--------------------------------

### Load and create a Tiled tilemap with Arcade Physics

Source: https://github.com/phaserjs/phaser/blob/master/skills/tilemaps/SKILL.md

Sets up a platformer level from a Tiled JSON map, loading the map and textures in preload, then creating a tilemap, tileset, and ground layer in create. Enables collision by a custom property, adds a player sprite with a collider, and configures camera follow. The map, tileset, ground, and player are used by subsequent snippets.

```JavaScript
class Level extends Phaser.Scene {
    preload() {
        this.load.tilemapTiledJSON('level1', 'assets/level1.json');
        this.load.image('tiles', 'assets/tiles.png');
        this.load.image('player', 'assets/player.png');
    }

    create() {
        const map = this.make.tilemap({ key: 'level1' });
        const tileset = map.addTilesetImage('terrain', 'tiles');   // tileset name in Tiled, texture key
        const ground = map.createLayer('Ground', tileset);          // layer name in Tiled
        ground.setCollisionByProperty({ collides: true });          // a custom bool set in Tiled's tileset editor

        this.player = this.physics.add.sprite(100, 100, 'player');
        this.physics.add.collider(this.player, ground);

        this.physics.world.setBounds(0, 0, map.widthInPixels, map.heightInPixels);
        this.cameras.main.setBounds(0, 0, map.widthInPixels, map.heightInPixels);
        this.cameras.main.startFollow(this.player);
    }
}
```

--------------------------------

### this.physics.add.staticSprite(x, y, key)

Source: https://github.com/phaserjs/phaser/blob/master/skills/physics-arcade/SKILL.md

Creates a static physics sprite at the given position. Static bodies are never moved by physics and are ideal for platforms and walls.

```APIDOC
## [CREATE] this.physics.add.staticSprite(x, y, key)

### Description
Creates a static physics sprite at the given position. Static bodies are never moved by physics and are ideal for platforms and walls.

### Method
CREATE

### Endpoint
this.physics.add.staticSprite(x, y, key)

### Parameters
#### Path Parameters
- **x** (number) - Required - The horizontal position in pixels.
- **y** (number) - Required - The vertical position in pixels.
- **key** (string) - Required - The texture key of the sprite.

### Response
#### Success Response (200)
- **sprite** (Phaser.GameObjects.Sprite) - The created static physics sprite.
```
