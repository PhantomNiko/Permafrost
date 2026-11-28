# Core WinterScript Functions

## Basic Functions

### array()

Returns an empty array to a variable.

```Winter
var = array()
```

### assert(value, "message")

Returns a soft error `"message"` when `value` is false.

```Winter
assert((not false) == false, "not false should be true")
```

### clear(container)

Clears the contents of an array or table.

```Winter
clear(var)
```

### collectGarbage(), collectgarbage()

Prunes the engine's dead table-cache entries. This is a lightweight cache cleanup hook, not a full language garbage collector.

```Winter
collectGarbage()
```

### contains(container, "key")

Checks membership in an array or key existence in a table.

```Winter
contains(tbl, "name")
```

### dofile("path"), runFile("path")

Loads and runs a WinterScript file from disk.

```Winter
runFile("scripts/example.ws")
```

### erase(container, "key")

Removes a single array element or table key.

```Winter
erase(tbl, "name")
```

### error(message)

Raises a soft script error with the supplied message.

```Winter
error("skill issue")
```

### get(container, "key", "default value")

Fetches an indexed value from an array, table, or string. Returns The found value, or `default value` when provided and the lookup is missing.

```Winter
get(tbl, "name", "fallback")
```

### getTimeMs()

Returns milliseconds elapsed since the WinterScript virtual machine started.

```Winter
getTimeMs()
```

### ipairs(container)

Returns an array of `{index, value}` rows for numeric entries. This is not an iterator function.

```Winter
local rows = ipairs({10, 20, 30})
print(rows[1][1], rows[1][2])
```

### keys(table)

Returns a sorted key list for a table.

```Winter
keys(tbl)
```

### kill()

Terminates the currently active decay function or clears the active decay slot. Returns `not`.

```Winter
kill()
```

### len(value)

Returns the length of an array, table, or string.

```Winter
len("this string will return 26")
```

### loadstring("script", "chunk name"), load("script", "chunk name")

Compiles a source string into a callable script chunk. Returns A callable chunk, or `not, "error"` when compilation fails.

```Winter
local chunk, err = load("return 420 + 69", "inline")
if chunk
	print(chunk())
end
```

### loadfile("path"), loadFile("path")

Loads and compiles a script file into a callable chunk. Returns A callable chunk, or `not, "error"` when the file cannot be opened or compiled.

```Winter
local chunk, err = loadFile("scripts/example.ws")
if chunk
	print(chunk())
end
```

### next(container, "key")

Returns the next key-value pair from an array or table. Returns `key, value` as a multivalue result, or `not` when iteration is finished.

```Winter
local k, v = next({a = 1, b = 2})
```

### pairs(container)

Returns an array of `{key, value}` rows for an array or table. This is not an iterator function.

```Winter
local rows = pairs({name = "Winter", version = 1})
print(rows[1][1], rows[1][2])
```

### pcall(function, ...)

Calls a function in protected mode and captures failures instead of throwing them. Returns `true, ...results` on success or `false, errorMessage` on failure.

```Winter
local ok, value = pcall(function() return 67 end)
```

### pop(array)

Removes and returns the last array element.

```Winter
pop(arr)
```

### print(value, ...)

Writes its arguments to stdout, separated by spaces.

```Winter
print("Hello", 67, true)
```

### push(array, value)

Appends a value to an array and returns the new length.

```Winter
push(arr, 123864987581516114968077682) @@this is an 88bit number, you cannot actually use this number
```

### reserve(array, capacity)

Reserves array capacity and returns the resulting capacity.

```Winter
reserve(arr, 32)
```

### select(index, value, ...)

Returns values starting at the given position. The second argument may also be an array or multivalue bundle.

```Winter
local second, third = select(2, "a", "b", "c")
```

### set(container, "key", value)

Writes through an array, table, or string index. Returns The written value, or a new string when the target container is a string.

```Winter
local s = set("sixtyNine", 1, "sixSeven")
```

### toNumber(value), tonumber(value)

Converts numbers, booleans, or numeric strings to a number. Returns A number or `not` when conversion fails.

```Winter
toNumber("12")
```

### toString(value), tostring(value)

Converts a value to a string.

```Winter
toString(420)
```

### typeOf(value), type(value)

Returns One of `not`, `number`, `string`, `boolean`, `table`, `function`, or `userdata`.

```Winter
type(67)
```

### values(container)

Returns array values directly or copies table values into a new array.

```Winter
values(tbl)
```

## String Module

### string["byte"](s, i, j)

Returns numeric byte values for one position or a range. Returns A number, multiple numbers, or `not`.

```Winter
local a, z = string["byte"]("AZ", 1, 2)
```

### string["char"](...)

Builds a string from numeric byte values.

```Winter
string["char"]("a", "b", "c")
```

### string["find"](s, pattern, init, plain)

Finds the first matching span in a string. Returns `startIndex, endIndex` as a multivalue result, or `not` when no match is found.

```Winter
local i, j = string["find"]("six seven", "%d+")
```

### string["gmatch"](s, pattern)

Returns every match as an array. This returns a materialized array rather than an iterator.

```Winter
local matches = string["gmatch"]("a1 b22 c333", "%d+")
print(matches[1], matches[2], matches[3])
```

### string["gsub"]("source", "pattern", "replacement"), gsub("source", "pattern", "replacement")

Performs global string substitution using partial regex pattern support. `replacement` may be a string or a table lookup source.

```Winter
string["gsub"]("a1b2", "%d", "#")
```

### string["len"](s)

Returns the  length of a string.

```Winter
string["len"]("I want to give Azur Lane Fusou a hug")
```

### string["lower"](s)

Returns a lowercase copy of a string.

```Winter
string["lower"]("UK")
```

### string["match"](s, pattern, init)

Returns the first match or its capture groups. Returns A string, multiple capture values, or `not`.

```Winter
local word, num = string["match"]("im-bored", "(%a+)%-(%d+)")
```

### string["rep"](s, n, sep)

Repeats a string with an optional separator.

```Winter
string["rep"]("Six Seven", 6, " ")
```

### string["sub"](s, i[, j])

Returns a substring using 1-based indices and Lua-style negative indexing.

```Winter
string["sub"]("Winter", 1, 2)
```

### string["upper"](s)

Returns an uppercase copy of a string.

```Winter
string["upper"]("us")
```

## Table Module

### table["concat"](table, sep, i, j)

Concatenates a numeric range into a string.

```Winter
table["concat"](tbl, sep, 1, 2)
```

### table["insert"](table, pos, value)

Inserts a value into an array or numeric table.

```Winter
table["insert"](tbl, 1, 42)
```

### table["remove"](table, pos)

Removes and returns one element from an array or numeric table. Returns The removed value or `not` when the position is invalid.

```Winter
table["remove"](tbl, 1)
```

### table["sort"](table)

Sorts an array or numeric table.

```Winter
local items = {3, 1, 2}
table["sort"](items)
```

## math module functions

### math["abs"](x)

Returns the absolute value of a number.

```Winter
math["abs"](-69)
```

### math["ceil"](x)

Rounds a number up to the nearest integer.

```Winter
math["ceil"](6.7)
```

### math["cos"](x)

Returns the cosine of a value in radians.

```Winter
math["cos"](10)
```

### math["floor"](x)

Rounds a number down to the nearest integer.

```Winter
math["floor"](6.9)
```

### math.log(x, base)

Returns the natural logarithm or a logarithm in the requested base.

```Winter
math["log"](10, 10)
```

### math["max"](...)

Returns the largest of the supplied values.

```Winter
math["max"](10, 20, 30)
```

### math["min"](...)

Returns the smallest of the supplied values.

```Winter
math["min"](10, 20, 30)
```

### math["rad"](x)

Converts degrees to radians.

```Winter
math["rad"](10)
```

### random(m, n), math["random"](m, n)

Returns a random number.

```Winter
local roll = random(1, 6)         @@2 args = number between arg 1 and arg 2
local roll = random(6)            @@1 arg = number between 1 and arg
local roll = ((random() * 6) \ 1) @@no args = float between 0 and 1
```

### math["randomSeed"](seed), math["randomseed"](seed)

Seeds the random number generator.

```Winter
math["randomSeed"](seed)
```

### math["sin"](x)

Returns the sine of a value in radians.

```Winter
math["sin"](10)
```

### math["sqrt"](x)

Returns the square root of a number.

```Winter
math["sqrt"](10)
```

## UTF-8 Module

### utf8["len"](s)

Counts UTF-8 codepoints in a string.

```Winter
utf8["len"]("Fusou uoohhhh")
```

### utf8["offset"](s, n, i)

Bro idfk it just works and gives me a character position.

```Winter
utf8["offset"]("Fusou so pretty", 6, 1)
```

# File IO Module

## ["close"](file)

Closes a file or pipe handle.

```Winter
f["close"](f)
```

## ["read"](file[, mode])

Reads one line by default or the entire stream with `"*a"`. Returns a string or `not` on EOF or invalid handle. Only `"*l"` and `"*a"` style reads are valid due to lazy.

```Winter
local text = f["read"](f, "*a")
```

## ["write"](file, value)

Writes one or more values to an open writable handle and flushes immediately.

```Winter
f["write"](f, "Fusou", "pretty")
```

## io["open"](path, mode)

Opens a filesystem path for reading and or writing. Returns A file handle table or `not` on failure.

```Winter
local f = io["open"]("tmp/example.txt", "w")
local f = io["open"]("tmp/example.txt", "r")
```

## io["popen"](path, mode)

Opens a shell pipe with `popen` and exposes the same file handle methods due to lazy. Returns A file handle table or `not` on failure.

```Winter
local f = io["popen"]("uname -s", "r")
local out = f["read"](f, "*a")
f["close"](f)
```

## OS Module

### os["clock"]()

Returns seconds elapsed since the WinterScript virtual machine started.

```Winter
os["clock"]()
```

### os["time"]()

Returns Unix time in whole seconds if running on a platform that is Unix compatible.

```Winter
os["time"]()
```

# Ruby/Lua era artifact functions

## add(one, two)

Adds two numeric values and preserves integer output when both inputs are integers.

```Winter
add(4, 5)
```

## calcHeight(feet)

Applies the project-specific `calcHeight` scaling formula to a feet value.

```Winter
calcHeight(5)
```

## dFeet(feet, inches)

Converts feet plus inches into a decimal-feet value.

```Winter
dFeet(5, 7)
```

## dMetres(metres, centimetres)

Converts metres plus centimetres into decimal feet.

```Winter
dMetres(1, 82)
```

# Zastruga Functions

## Winter["checkButton"](x, y)

Returns the `result` value of the first pushed button rectangle containing the point. Returns A numeric result code, or `0` when nothing matches.

```Winter
local hit = Winter["checkButton"](WINTER_MOUSE_X, WINTER_MOUSE_Y)
```

## Winter["checksum"](text)

Returns the engine's rolling checksum for a string.

```Winter
Winter["checksum"]("Hello")
```

## Winter["clearButtons"]()

Removes every registered button rectangle.

```Winter
Winter["clearButtons"]()
```

## Winter["getClock"]()

Returns the milliseconds since the previous lock read, then resets the clock.

```Winter
Winter["getClock"]()
```

## Winter["getGlobalTime"]()

Returns milliseconds since the process timer started.

```Winter
Winter["getGlobalTime"]()
```

## Winter["getPath"]()

Returns the engine runtime path prefix used by bundled scripts.

```Winter
Winter["getPath"]()
```

## Winter["pushButton"](x1, x2, y1, y2, result)

Registers a clickable rectangle and its result code.

```Winter
Winter["pushButton"](100, 200, 300, 340, 7)
```

## Winter["sleep"](milliseconds)

Sleeps the host thread for the requested number of milliseconds.

```Winter
Winter["sleep"](16)
```

# Window Manager Functions

This module is named Metal as it was originally only using the Metal backend, but works on all platforms and is essentially Window[].

## Metal["checkClose"]()

Returns whether the window should close.

```Winter
Metal["checkClose"]()
```

## Metal["clearBuffer"](r, g, b)

Clears the native window buffer to an RGB colour.

```Winter
Metal["clearBuffer"](255, 0, 255)
```

## Metal["clearTouchBar"]()

Clears the touch bar button strip.

```Winter
Metal["clearTouchBar"]()
```

## Metal["forceUpdate"]()

Flushes the native window update.

```Winter
Metal["forceUpdate"]()
```

## Metal["getTitle"]()

Returns the current window title string.

```Winter
Metal["getTitle"]()
```

## Metal["getWindow"]()

Captures the current window contents into a new Plush image. Returns An image handle or `not` when no window exists.

```Winter
local screenshot = Metal["getWindow"]()
```

## Metal["killWindow"]()

Destroys the window.

```Winter
Metal["killWindow"]()
```

## Metal["renderImage"](image)

Pushes a PlushImage into the window backbuffer.

```Winter
Metal["renderImage"](image)
```

## Metal["setTitle"](title)

Renames the native window.

```Winter
Metal["setTitle"]("Fusou headpat simulator")
```

## Metal["setTouchBarButton"](button, value, activeValue)

Sets a touch bar button to text, image, blank space, or active-state content. `value` may be a string, an image pointer, or `not`, and the special strings `"space"` and `"active"` trigger alternate behaviour.

```Winter
Metal["setTouchBarButton"](3, "Version " + WINTER_ENGINE_VERSION)
```

## Metal["setTouchBarButtonImage"](button, image)

Sets a touch bar button image directly.

```Winter
Metal["setTouchBarButtonImage"](1, img)
```

## Metal["spawnWindow"](width, height, title)

Creates the main window and refreshes input globals.

```Winter
Metal["spawnWindow"](960, 544, "Fusou headpat simulator plus)
```

## Metal["updateInput"]()

Refreshes mouse, keyboard, and touch bar globals.

```Winter
Metal["updateInput"]()
```

# Audio Module Functions

## Audio["clear"]()

Stops all currently playing audio.

```Winter
Audio["clear"]()
```

## Audio["add"](targetTrack, sourceTrack, offsetMS)

Adds one track into another at the requested offset. Audio past the end of the target track is clipped.

```Winter
Audio["add"](target, source, 250)
```

## Audio["free"](track)

Releases an audio track handle.

```Winter
Audio["free"](track)
```

## Audio["form"](frequency, lengthMS, shape, side)

Creates a waveform track. `frequency` is an integer in hertz, `shape` is `square`, `sine`, or `saw`, and `side` is `left`, `right`, or `both`. A frequency of `0` creates silence for later edits.

```Winter
local tone = Audio["form"](15000, 1000, "sine", "both")
```

## Audio["findFrequency"](track, frequency[, toleranceHZ, minimumDurationMS, threshold])

Searches a loaded WAV track for matching frequency ranges and returns a table of rows containing `startMS` and `endMS` offsets. `toleranceHZ` defaults to the larger of `5` or `2%` of the requested frequency, `minimumDurationMS` defaults to `0`, and `threshold` defaults to `0.55`.

```Winter
local matches = Audio["findFrequency"](track, 440)
```

## Audio["open"](path)

Opens an audio track. Returns `trackHandle, bool`.

```Winter
local track, ok = Audio["open"](Winter["getPath"]() + "../Resources/package/audio/click.wav")
```

## Audio["pause"](track)

Stops playback and returns the stopped position. Returns An integer or float offset, depending on the mixer return value.

```Winter
local offset = Audio["pause"](track)
```

## Audio["play"](track, loop, offset)

Starts playback for a track, optionally looping or resuming at an offset.

```Winter
Audio["play"](track, true, 0)
```

## Audio["pitch"](track, factor)

Changes a track's pitch in place while keeping the current track length. A factor of `1.0` leaves it unchanged.

```Winter
Audio["pitch"](track, 1.25)
```

## Audio["save"](track, path)

Saves a track as a WAV file.

```Winter
Audio["save"](track, Winter["getPath"]() + "../Resources/volatile/tone.wav")
```

## Audio["speed"](track, factor)

Changes track playback speed in place and adjusts the track length. A factor of `1.0` leaves it unchanged.

```Winter
Audio["speed"](track, 0.75)
```

## Audio["trim"](track, startOffsetMS, endOffsetMS)

Cuts a track down to the audio between the start and end offsets.

```Winter
Audio["trim"](track, 100, 900)
```

# Font Module Functions

## Font["killFont"](font)

Releases a font handle.

```Winter
Font["killFont"](font)
```

## Font["loadFont"](path, size)

Loads a font file at the requested point size. Returns A font handle or `not` on failure. Supports TrueType and PostScript 1.

```Winter
Font["loadFont"]("tmp/example.ps", 24)
```

## Font["renderText"](text, font, r, g, b, a)

Renders text into a new PlushImage. Returns An image handle or `not` on failure.

```Winter
local surface = Font["renderText"]("Fusou", font, 255, 255, 255, 255)
```

## Font["resizeFont"](font, newSize)

Resizes an existing font handle.

```Winter
Font["resizeFont"](font, 32)
```

# Jade Module Functions

## Jade["centre"](quads)

Returns the centre of a table of quad tables as `x, y, z`, in the same axes as the quad corners. Returns three `not` values for an empty table.

```Winter
local cx, cy, cz = Jade["centre"]({face})
```

## Jade["contains"](box, x, y, z)

Returns true when the point lies inside a box made of 6 quad tables.

```Winter
if Jade["contains"](box, x, y, z)
```

## Jade["height"](quad, x, y)

Returns the height of the quad's surface at x/y, or `not` when the point is not over the quad.

```Winter
local height = Jade["height"](surface["quad"], x, y)
```

## Jade["sync"](quads, globaltextures[, textures])

Merges a model package into the renderer's shared texture table. Every quad's `texture` index in `quads` is rebased by the number of textures already in `globaltextures`, then the model's `textures` (image handles or `not`) are appended to `globaltextures` so the rebased indices point at them. Both tables are updated in place and returned as `quads, globaltextures`.

`globaltextures` uses the `Plush["setMap"]` layout, with `not` in slot 1 so that a texture index of N reads slot N + 1; an empty table has that slot inserted. The offset is the count of textures after the leading `not`: with `{not, t1, ..., t9}` a quad texture of 4 becomes 13, and the model's first image lands in slot 14, which index 13 reads. Indices of 0 or below are rebased the same way, so a model exported without graphics (every index 0) uses the last texture already in the table, -1 the one before, and so on. Grouped models (tables of quad tables) are walked recursively and a quad with no `texture` field counts as 0. `textures` may be omitted or `not` when the model brings no images.

```Winter
local modelQuads, modelTextures = runFile("packages/lamp/lamp.ws")
Jade["sync"](modelQuads, textures, modelTextures)
for i = 1, #modelQuads
	table["insert"](quads, modelQuads[i])
end
Plush["setMap"](walls, floors, roofs, roofsOff, floorsOff, textures, quads)
```

## Jade["visible"](x1, x2, y1, y2, direction, fov)

Returns true when the point (x1, y1), seen from (x2, y2), lies within `fov` degrees of `direction` (both in degrees). `fov` is an angular radius, so pass half the camera's field of view.

```Winter
if Jade["visible"](cx, playerx, cy, playery, direction, fov / 2)
```

# Plush3D Module Functions

## Plush["bilinear"](image, factor)

Upscales an image in place with bilinear filtering.

```Winter
Plush["bilinear"](img, 2.0)
```

## Plush["bilinearSolid"](image)

Runs in-place bilinear smoothing on a solid image.

```Winter
Plush["bilinearSolid"](img)
```

## Plush["blitImage"](target, image, x, y, blend, scale, rotation)

Blits one image into another with optional alpha blending, scaling, and rotation.

```Winter
Plush["blitImage"](canvas, img, 10, 20, true, 1.0, 0.0)
```

## Plush["checkImage"](image)

Returns whether an image handle is still valid.

```Winter
Plush["checkImage"](img)
```

## Plush.["clearLights"]()

Removes every light source from the current scene.

```Winter
Plush["clearLights"]()
```

## Plush["compileShader"](shader)

Compiles a CPU shader once and returns a shader handle for `Plush["shader"]` and `Plush["modifyImage"]`. `shader` may be shader source (see "CPU shaders" below), a built-in processor id such as `WINTER_GREYSCALE`, or a WinterScript function. A function is compiled natively from its body; if the body uses something the shader language does not have (loops, other functions, script globals) this raises an error saying why, whereas `Plush["shader"]` would silently fall back to calling the function once per pixel.

```Winter
local sepia = Plush["compileShader"]("local grey = (r + g + b) / 3\nr = grey * 1.2\ng = grey\nb = grey * 0.8")
Plush["shader"](img, sepia)
Plush["killShader"](sepia)
```

## Plush["createImage"](width, height, r, g, b, a)

Creates a solid-colour PlushImage.

```Winter
local img = Plush["createImage"](64, 64, 0, 0, 0, 255)
```

## Plush["dither"](image, amount, flag)

Runs the built-in dithering pass on an image. The third flag is passed through directly to the engine dither routine.

```Winter
Plush["dither"](img, amount, flag)
```

## Plush["dontMovePlayer"](distance, xAxis)

Computes the next player position without mutating the current player state. Returns `x, y` as integers.

```Winter
local x, y = Plush["dontMovePlayer"](8, true)
```

## Plush["fog"](r, g, b)

Sets the scene fog colour.

```Winter
Plush["fog"](255, 255, 255)
```

## Plush["getAccuracy"]()

Returns the current ray step accuracy.

```Winter
Plush["getAccuracy"]()
```

## Plush["getFov"]()

Returns the field of view in degrees as an integer.

```Winter
Plush["getFov"]()
```

## Plush["getPixel"](image, x, y)

Returns the red, green, blue, and alpha channels of one pixel as integers from 0 to 255. Coordinates outside the image raise a script error.

```Winter
local r, g, b, a = Plush["getPixel"](img, 10, 20)
```

## Plush["getPlayerHeight"]()

Returns the current camera height.

```Winter
Plush["getPlayerHeight"]()
```

## Plush["getPlayerPosition"]()()

Returns the current player position. Returns `x, y` as integers.

```Winter
local x, y = Plush["getPlayerPosition"]()
```

## Plush["getPlayerRotation"]()

Returns the current player rotation.

```Winter
Plush["getPlayerRotation"]()
```

## Plush["getRenderDistance"]()

Returns the current render distance. Returns An integer.

```Winter
Plush["getRenderDistance"]()
```

## Plush["getTilt"]()

Returns the current camera tilt.

```Winter
Plush["getTilt"]()
```

## Plush["imageSize"](image)

Returns an image's dimensions. Returns `width, height`.

```Winter
local w, h = Plush["imageSize"](img)
```

## Plush["insertReflection"](image, reflectmap)

Copies a reflectivity map into an image. The map's alpha is how much of the scene the surface mirrors (scaled by `Plush["setReflection"]`) and its colour tints the surface. A mirrored surface may also be transparent: the raycaster traces the mirrored view as a separate ray leg and blends it over the surface while the primary ray carries on through, so a 25% alpha water texture with a 65% reflectivity map shows both the sea bed and the reflection. Fog is applied once, by the distance each leg travelled.

```Winter
Plush["insertReflection"](img, reflect)
```

## Plush["killImage"](image)

Releases a PlushImage handle.

```Winter
Plush["killImage"](img)
```

## Plush["killShader"](shader)

Releases a shader handle returned by `Plush["compileShader"]`.

```Winter
Plush["killShader"](sepia)
```

## Plush["loadPlushImage"](path)

Loads a raw `.pmg` image file, including its reflectivity map. The extension is case-insensitive. Relative paths are also looked up next to the running script, as with `loadPNG`. Returns `image, width, height`, or `not, 0, 0` if the file cannot be read or is invalid. Existing PMGs from both little-endian and big-endian builds are supported.

```Winter
local img, w, h = Plush["loadPlushImage"]("tmp/image.pmg")
```

## Plush["loadPNG"](path)

Loads a PNG into a new Plush image. A relative path that does not exist from the working directory is looked up next to the running script, so a package script can load the images beside it with `Plush["loadPNG"]("1.png")`. Returns `image, height, width`. The multi-return order is `image, height, width`, which differs from `Plush["imageSize"]()`.

```Winter
local img, h, w = Plush["loadPNG"](Winter["getPath"]() + "../Resources/package/ui/blank.png")
```

## Plush["mirrorImage"](image, horizontal)

Mirrors an image in place.

```Winter
Plush["mirrorImage"](img, true)
```

## Plush["modifyImage"](image, process, r, g, b, a)

Runs a pixel process over an image with the colour `r, g, b, a` (0-255) available to it as the uniforms `tr, tg, tb, ta` (0-1). `process` is a built-in processor id, shader source, a compiled shader or a WinterScript function; see `Plush["shader"]`. The built-in processors are WINTER_GREYSCALE, WINTER_INACTIVE, WINTER_COLOUR_INVERT, WINTER_COLOUR_FILL, WINTER_AETHER_INVERT, WINTER_AETHER_CLEANUP, WINTER_AETHER_FILL and WINTER_AETHER_SET. They are themselves CPU shaders; `Plush["shaderSource"](WINTER_GREYSCALE)` returns the source of one.

```Winter
Plush["modifyImage"](img, WINTER_COLOUR_FILL, 255, 255, 255, 255)
Plush["modifyImage"](img, "r = tr\ng = tg\nb = tb", 255, 0, 0, 255)
```

## Plush["movePlayer"](distance, xAxis)

Moves the player forward/backward or strafes relative to the current rotation.

```Winter
Plush["movePlayer"](8, true)
```

## Plush["printImage"](image, width, height)

Prints an image as ASCII art to stdout.

```Winter
Plush["printImage"](img, 64, 64)
```

## Plush["project"](x, y, z, focus)

Projects a world-space point through the current player position and camera settings. Returns `screenX, screenY`.

```Winter
local sx, sy = Plush["project"](32, 32, 16, 90)
```

## Plush["projection"](output)

Renders the tile map and custom quads into an output image using triangle rasterisation. Uses the existing light sources, minimum/maximum brightness and fog settings. Point-light shadows use six 256 × 256 rasterised depth maps per light, rebuilt each frame (including off-screen geometry); no raycasts are used. Opaque texels cast shadows and fully transparent texels leave holes. Translucent texels do not cast coloured shadows in this renderer. Reflections remain a raycast-renderer feature.

`ast/scripts/renderer-comparison.ws` shows the same scene and camera side by side, with projection on the left and raycast on the right. Each buffer displays its render time in milliseconds; projection timing includes shadow-map construction and both timings exclude text and presentation. The scene includes warm/cool lights, solid and cutout walls, floor steps, a ramp and an elevated quad. Use W/S and A/D to move, arrows to turn/look, and Q to exit. Select `renderer-comparison.ws` as the startup script in a build containing the updated renderer. On macOS, run `sh tools/test-projection-renderer.sh` for the lighting/geometry regression checks and scene compilation check.

```Winter
Plush["projection"](output)
```

## Plush["hybrid"](output, reflectionScene)

Renders the current scene with projection, writes the visible surfaces' sampled reflectivity into `output`'s reflectivity map, then traces reflected rays only for marked pixels. It uses the projected surface position and normal directly: there are no primary camera raycasts. Unmarked colour pixels remain exactly as projection produced them. The reflectivity map is resized to the output dimensions when needed and cleared every frame, including empty/background pixels. RGB tints the projected surface and alpha scales `Plush["setReflection"]`, following the raycaster's material convention; black RGB or zero alpha disables reflection.

```Winter
Plush["hybrid"](output)
Plush["hybrid"](output, reflectionScene)
```

Omit `reflectionScene` or pass `not` to reflect the current environment. An optional table can override any of these fields; omitted fields inherit the current scene:

| Field | Format |
| --- | --- |
| `walls`, `floors`, `roofs` | Rectangular texture-index grids, using the same floor/roof convention as the `setMap` examples |
| `floorsOff`, `roofsOff` | Matching integer offset grids |
| `textures` | `{not, texture1, texture2, ...}`, as for `setMap` |
| `quads` | The usual `{tl, tr, br, bl, texture}` quad list; `{}` removes custom geometry |
| `lights` | A list of `{x, y, z, r, g, b, range}` entries, in the same coordinates/units as `spawnLight`; `{}` removes lights |

```Winter
local reflectionScene = {
	walls = otherWalls,
	floors = otherFloors,
	roofs = otherRoofs,
	floorsOff = otherFloorOffsets,
	roofsOff = otherRoofOffsets,
	textures = {not, otherWallTexture, otherFloorTexture},
	quads = otherQuads,
	lights = {{48, 64, 12, 255, 180, 100, 160}},
}
Plush["hybrid"](output, reflectionScene)
```

The alternate environment is read for this call only and never replaces the active map, lights or quad acceleration. Texture handles must remain alive during rendering. All five grids must share dimensions; supply all five when changing the grid size. Both environments share world coordinates, tile size, render distance, fog, brightness limits and reflection settings. Reflected rays start at the primary surface in those coordinates, so the alternate grid should contain the reflecting surfaces' positions. Nested reflected rays stay in the alternate environment. `setRaytrace(0)` disables tracing; the first reflected leg consumes one level of the existing depth limit. Hybrid reflection pixels are always resolved individually, regardless of `setAccuracy`.

The mask records the nearest visible surface at each pixel. Transparent holes reveal surfaces behind them; partially transparent surfaces scale reflectivity alpha by their coverage. Multiple overlapping translucent reflective layers are not individually resolved by this single-surface mask.

`ast/scripts/hybrid-comparison.ws` displays projection, raycast and hybrid from left to right in equal-width buffers with individual render-time overlays. Press R to switch the hybrid reflections between the current scene and a separate environment with its own grids, textures, quads and lights. Movement and camera controls match `renderer-comparison.ws`.

## Plush["raycast"](output)

Renders the current map with the raytracer into an output image.

```Winter
Plush["raycast"](output)
```

## Plush["setPixel"](image, x, y, r, g, b, a)

Sets one pixel's red, green, blue, and alpha channels. Coordinates outside the image and channel values outside 0 to 255 raise a script error.

```Winter
Plush["setPixel"](img, 10, 20, 255, 128, 0, 255)
```

## Plush["saveImage"](path, image)

Writes a PlushImage to a PMG file when the path ends in `.pmg` (case-insensitive), including the reflectivity map, and returns `true` on success or `false` on failure. Other paths use the existing PNG export, which does not save the reflectivity map or return a value.

```Winter
Plush["saveImage"]("tmp/example.png", img)
local saved = Plush["saveImage"]("tmp/example.pmg", img)
```

## Plush["savePlushImage"](image, path)

Writes a Plush image and its reflectivity map to the engine's raw `.pmg` format. The path must end in `.pmg` (case-insensitive). Returns `true` on success or `false` for an invalid image, extension or failed write. Exported dimensions use little-endian unsigned 64-bit integers on every platform; RGBA pixel bytes, including alpha, are preserved exactly.

```Winter
local saved = Plush["savePlushImage"](img, "tmp/image.pmg")
```

## Plush["setAccuracy"](accuracy)

Sets the Plush ray step accuracy.

```Winter
Plush["setAccuracy"](1)
```

## Plush["setFov"](fovDegrees)

Sets the horizontal field of view in degrees.

```Winter
Plush["setFov"](90)
```

## Plush["setLightLevel"](min, max)

Sets the minimum and maximum lighting levels used during raycast rendering.

```Winter
Plush["setLightLevel"](0.2, 1.0)
```

## Plush["setMap"](walls, roofs, floors, roofsOff, floorsOff, textures, quads)

Loads the current map grids, texture table, and quad list into the Plush3D renderer. `textures` must be a numeric table whose first element is `not`, followed by image handles or `not`.

```Winter
Plush["setMap"](walls, floors, roofs, roofsOff, floorsOff, textures, quads)
```

## Plush["setPlayerHeight"](height, offset)

Sets the camera height used by projection and raycast rendering.

```Winter
Plush["setPlayerHeight"](5.5, 4)
```

## Plush["setPlayerPosition"](x, y)

Sets the current player position.

```Winter
Plush["setPlayerPosition"](10, 20)
```

## Plush["setPlayerRotation"](rotation)

Sets the current player rotation in radians.

```Winter
Plush["setPlayerRotation"](0.0)
```

## Plush["setQuads"](quads)

Replaces the current projection-quad list.

```Winter
Plush["setQuads"](quads)
```

## Plush["setRaytrace"](depth)

Sets the maximum raytrace depth.

```Winter
Plush["setRaytrace"](8)
```

## Plush["setReflection"](intensity)

Sets the global reflection intensity.

```Winter
Plush["setReflection"](0.15)
```

## Plush["setRenderDistance"](distance)

Sets the maximum render distance in world units.

```Winter
Plush["setRenderDistance"](128)
```

## Plush["setSize"](tileSize)

Sets the global tile size in world units used by the Plush3D renderer.

```Winter
Plush["setSize"](16)
```

## Plush["setTilt"](tilt)

Sets the camera tilt in radians.

```Winter
Plush["setTilt"](0.0)
```

## Plush["shader"](image, process, uniforms, scale, legacy)

Runs a CPU shader over every pixel of an image, split across the render threads set with `Plush["threads"]`. `process` is one of:

- a built-in processor id (`WINTER_GREYSCALE` and friends)
- shader source as a string, compiled on first use and cached
- a shader handle from `Plush["compileShader"]`
- a WinterScript function `function(r, g, b, a, x, y, uniforms)` returning up to four values `r, g, b, a`; returning nothing leaves the pixel alone

`uniforms` is an optional table of numbers the shader reads by name (an array is exposed as `u1`, `u2`, ...). Every uniform a shader mentions must be supplied. A function process is compiled natively when its body fits the shader language and is otherwise called by the interpreter once per pixel, so the same function works either way; the interpreted path reads pixels from a copy of the image, so `Plush["getPixel"]` inside it always sees the source.

By default the shader renders into its own framebuffer: a new image of `image` size times `scale` (default 1) is created, each of its pixels starts from the nearest source pixel and `x, y, width, height` and the `sample*` functions all work in source coordinates, so a smaller scale lowers both the physical resolution and the sampling frequency across the image. The call returns `image, width, height` and the caller owns the new image (`Plush["killImage"]` it, or blit it back over the source with `Plush["blitImage"]`). The source is not modified.

`legacy = true` selects the old behaviour instead: the process runs in place on `image`, ignores `scale`, and returns nothing. `Plush["modifyImage"]` always behaves this way.

```Winter
@@ existing process, as a WinterScript function
function inactive(r, g, b, a, x, y, u)
	if a > 0
		local average = (r * WINTER_GREY_R + g * WINTER_GREY_G + b * WINTER_GREY_B) / 3
		r = (r + average) / 2
		g = (g + average) / 2
		b = (b + average) / 2
	end
	return r, g, b, a
end
Plush["shader"](img, inactive)

@@ a shader script with uniforms and sampling
local vignette = "local dx = (x / width) - 0.5\n"
vignette = vignette + "local dy = (y / height) - 0.5\n"
vignette = vignette + "local fade = 1 - smoothstep(0.2, 0.7, sqrt(dx * dx + dy * dy)) * strength\n"
vignette = vignette + "r = sampleR(x + 1, y) * fade\n"
vignette = vignette + "g = g * fade\n"
vignette = vignette + "b = b * fade\n"
Plush["shader"](WINTER_FRAMEBUFFER, vignette, {strength: 0.8}, 1.0, true)   @@ in place

@@ half-resolution glow layer, blended back over the framebuffer
local layer, layerW, layerH = Plush["shader"](WINTER_FRAMEBUFFER, "a = (sampleG(x + 2, y) + sampleB(x, y + 2)) * 0.5\nr = 0\ng = 1\nb = 1", not, 0.5)
Plush["bilinear"](layer, 2.0)
Plush["blitImage"](WINTER_FRAMEBUFFER, layer, 0, 0, true, 1.0, 0.0)
Plush["killImage"](layer)
```

### CPU shaders

Shader source is a WinterScript subset that runs once per pixel: assignments, multiple assignment, `local`, `if` / `elseif` / `else` / `end`, `return`, `@@` comments, `and` / `or` / `not`, `+ - * / % ^`, comparisons, and parentheses. Every value is a float; comparisons give 1 or 0. Loops, tables and calls to other functions are not available.

Variables:

- `r g b a` the pixel colour in 0-1, read and write. Channels a shader never assigns keep their input value.
- `x y` the pixel position, `width height` the image size (read only).
- `WINTER_GREY_R WINTER_GREY_G WINTER_GREY_B` the engine greyscale weights, `pi`.
- any other name is a uniform supplied by the caller (`tr tg tb ta` from `Plush["modifyImage"]`). Inside a function process, uniforms are read from the seventh parameter as `u["name"]` or `u.name` and unknown names are an error, so script globals never silently read as zero.

Functions: `abs floor ceil round sqrt sin cos tan atan atan2 exp log pow min max clamp mix lerp step smoothstep fract sign mod random`, plus `sampleR(x, y) sampleG(x, y) sampleB(x, y) sampleA(x, y)` which read the source image with clamped coordinates. `math["floor"](v)` and `math.floor(v)` spellings are accepted for the ones `math` has.

A shader that never reads the pixel, position or image (for example a fill) is evaluated once and the result is written to every pixel.

`ast/scripts/raycast-shader-test.ws` is a gallery of fifteen example shaders, one per file under `ast/scripts/shaders/*.wsh`. Each file's leading `@@ name`, `@@ about`, `@@ uniform <name> <min> <max>`, `@@ scale` and `@@ blend` lines describe it and the ranges its uniforms are randomised over.

## Plush["shaderSource"](process)

Returns the source of a built-in processor, a compiled shader, or the body of a WinterScript function, so an existing process can be copied and extended.

```Winter
print(Plush["shaderSource"](WINTER_AETHER_FILL))
```

## Plush["shaderUniforms"](process)

Returns an array of the uniform names a shader reads. A function that cannot be compiled natively returns an empty array.

```Winter
local needed = Plush["shaderUniforms"]("r = tint * r")   @@ ["tint"]
```

## Plush["skew"](input, output, ltx, lty, rtx, rty, lbx, lby, rbx, rby)

Warps one image into another using four destination corner points.

```Winter
Plush["skew"](img, output, 0, 0, 64, 0, 0, 64, 64, 64)
```

## Plush["spawnLight"](x, y, z, r, g, b, intensity)

Adds a light source to the current scene. `x` and `y` are flat world coordinates, and `z` is height.

```Winter
Plush["spawnLight"](10, 20, 5, 255, 255, 255, 32)
```

## Plush["threads"](count)

Sets the maximum thread count used by Plush3D image and render work.

```Winter
Plush["threads"](4)
```

## Plush["trimImage"](image, width, height)

Trims or resizes an image in place to the requested dimensions.

```Winter
Plush["trimImage"](img, 64, 64)
```

# WinterScript Startup Helper Functions

## Winter["appendDebugFile"](path, message)

Appends one line to a debug file.

```Winter
Winter["appendDebugFile"]("tmp/example.txt", "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
```

## Winter["between"](num, min, max)

Returns whether `num` lies between `min` and `max`, regardless of range order.

```Winter
Winter["between"](69, 0, 10)
```

## Winter["buildTextSurface"](text, font, colour)

Resolves a font and colour, renders text, and returns the resulting surface and size. Returns `surface, width, height`.

```Winter
local surface, w, h = Winter["buildTextSurface"]("Hello", font, {255, 255, 255, 255})
```

## Winter["capture"](cmd, raw)

Runs a shell command through `io["popen"]` and captures its stdout. Without `raw`, leading/trailing whitespace is trimmed and line breaks are collapsed to spaces.

```Winter
local who = Winter["capture"]("id -un")
```

## Winter["centreOn"](quadMap, x, y, z)

Translates a quad map onto a tile-centred world position and returns it.

```Winter
Winter["centreOn"](quadMap, 10, 20, 5)
```

## Winter["clamp"](num, min, max)

Clamps a number to the requested range.

```Winter
Winter["clamp"](67, 0, 10)
```

## Winter["cleanup"](skipbuffer)

Clears render surfaces, button state, slide-text caches, and input staging tables. This helper assumes bundled globals such as `renderQueue`, `prevBuffer`, and `input` exist.

```Winter
Winter["cleanup"](true)
```

## Winter["contents"](path)

Reads an entire file into a string.

```Winter
local text = Winter["contents"]("lua.ws")
```

## Winter["findID"](tbl, id)

Returns the first array index whose `identifier` field matches `id`.

```Winter
Winter["findID"](tbl, "Fusou")
```

## Winter["flushDebugLog"]()

Prints and clears the buffered debug log when debugging is enabled.

```Winter
Winter["flushDebugLog"]()
```

## Winter["fontYOffset"](fontSpec)

Returns the baseline offset stored in a resolved font tuple.

```Winter
Winter["fontYOffset"](font)
```

## Winter["hexDump"](str)

Builds a simple hexadecimal dump string for debugging.

```Winter
Winter["hexDump"]("awrsedtfyguh")
```

## Winter["jsonDecode"](jsonString)

Parses a JSON object or array string into WinterScript tables. The root value must be an object or array.

```Winter
Winter["jsonDecode"]("{\"ok\":true}")
```

## Winter["jsonEncode"](o)

Serialises a table-like value into the startup script's table-literal string format. Despite the name, the encoder emits a Lua-style table literal rather than strict JSON.

```Winter
Winter["jsonEncode"](o)
```

## Winter["loadPNGWithFallback"](primaryPath, fallbackPath)

Loads the first existing path, otherwise falls back to the bundled missing-image asset. Returns `image, height, width`.

```Winter
local img, h, w = Winter["loadPNGWithFallback"]("missing.png", Winter["getPath"]() + "../Resources/package/ui/no.png")
```

## Winter["logPush"](message)

Appends a message to the debug log buffer when `debugger == true`.

```Winter
Winter["logPush"]("i liek fusou")
```

## Winter["middle"](num, num2)

Returns the offset needed to centre `num2` on `num`.

```Winter
Winter["middle"](120, 40)
```

## Winter["orbit"](x, y, cx, cy, angle)

Rotates a 2D point around a centre point using degrees.

```Winter
Winter["orbit"](10, 20, 0, 0, 90)
```

## Winter["processAnglish"](inputString)

Replaces tagged substrings with their Anglish-translated form.

```Winter
Winter["processAnglish"]("This is a string <anglish>that has been processed into traditional English</anglish>")
```

## Winter["processGender"](t)

Applies the loaded gender wordbook substitutions. Returns the original input when the gender wordbook is unavailable.

```Winter
Winter["processGender"]("The user pronoun is p.he, and the opposite is o.he")
```

## Winter["processRunes"](inputString)

Replaces tagged substrings with their rune transliterated form. Assumes the runetest font is in use.

```Winter
Winter["processRunes"]("<runes>Hello World</runes>")
```

## Winter["renderStack"]()

Draws the current `renderQueue` into `WINTER_FRAMEBUFFER`. This helper is tightly coupled to startup globals such as `renderQueue`, `layers`, `framecolour`, and `WINTER_FRAMEBUFFER`.

```Winter
Winter["renderStack"]()
```

## Winter["round"](num[, numDecimalPlaces])

Rounds a number using string formatting semantics.

```Winter
Winter["round"](3.14159, 2)
```

## Winter["round90"](number, step)

Rounds a number to the nearest multiple of `step`.

```Winter
Winter["round90"](234, 90)
```

## Winter["saveGame"](slot)

Writes the current save slot and checksum files. This function defaults to a visual novel, but can be redefined as needed.

```Winter
Winter["saveGame"](0)
```

## Winter["within"](number, range, target)

Checks whether `number` lies within `range` of `target`. Returns `inRange, isBelowTarget`.

```Winter
Winter["within"](67, 2, 69)
```

## Plush["checkWall"](x, y, map)

Checks whether a tile grid position collides with a nonzero map cell.

```Winter
local blocked = Plush["checkWall"](playerx, playery, wallsVector)
```

## Plush["KsRGB"](kelvin, clamp)

Converts a colour temperature in Kelvin to RGB.

```Winter
local r, g, b = Plush["KsRGB"](6500, true)
```

## Plush["rotate"](quad, sx, sy, sz, rotX, rotY, rotZ)

Rotates every `tl` / `tr` / `bl` / `br` point in a quad array around a pivot, using degrees. This helper expects the bundled 3D asset corner format.

```Winter
local model = runFile(Winter["getPath"]() + "../Resources/package/3d/sphere.ws")
Plush["rotate"](model, 0, 0, 0, 15, 30, 45)
```

## Plush["translate"](quad, x, y, z)

Translates every `tl` / `tr` / `bl` / `br` point in a quad array in place. This helper expects the bundled 3D asset corner format.

```Winter
local model = runFile(Winter["getPath"]() + "../Resources/package/3d/sphere.ws")
Plush["translate"](model, 16, 24, 8)
```

# Floormap Module Functions

## Floormap["applyWallRules"](map, rules)

Rewrites nonzero wall cells based on neighbourhood-matching rules.

```Winter
Floormap["applyWallRules"](map, rules)
```

## Floormap["checkPath"](x1, y1, x2, y2, map)

Runs a flood-fill reachability check between two map cells.

```Winter
local ok = Floormap["checkPath"](2, 2, 14, 14, map)
```

## Floormap["genFloor"](xsize, ysize, rooms, extrahall, roomshapes, startx, starty, endx, endy, forceconnections)

Generates a dungeon-like room-and-hallway floor map.

```Winter
local map = Floormap["genFloor"](16, 16, 8, false, Floormap["roomshapes"], 2, 2, 14, 14, true)
```
