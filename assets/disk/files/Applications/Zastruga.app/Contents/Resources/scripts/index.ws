Metal["spawnWindow"](WINTER_SCREEN_X, WINTER_SCREEN_Y, 'No game | Zastruga Engine ' + WINTER_ENGINE_VERSION + ' | ' + WINTER_ENGINE_POSTFIX)

WINTER_FRAMERATE = 1000 / 120

local screenW = WINTER_SCREEN_X
local screenH = WINTER_SCREEN_Y

local function fraction(value)
	return value - (value \ 1)
end

local skyBands = 16
local skyBandH = ((screenH / skyBands) \ 1) + 1
local sky = Plush["createImage"](screenW, screenH, 8, 10, 18, 255)
local skyBandLast = skyBands - 1
for i = 0, skyBandLast
	local t = i / skyBandLast
	local band = Plush["createImage"](screenW, skyBandH, ((8 + (44 * t)) \ 1), ((10 + (50 * t)) \ 1), ((18 + (60 * t)) \ 1), 255)
	Plush["blitImage"](sky, band, 0, (i * skyBandH), false, 1.0, 0.0)
	Plush["killImage"](band)
end

local function ridgeShape(t)
	if (t < 0.22)
		return t / 0.22
	end
	return 1.0 - ((t - 0.22) / 0.78)
end

local function buildRidgeLayer(width, height, r, g, b, baseline, wave1, amp1, wave2, amp2, wave3, amp3, phase)
	local layer = Plush["createImage"](width, height, 0, 0, 0, 0)
	local lastColumn = width - 1
	for x = 0, lastColumn
		local t1 = fraction((x + phase) / wave1)
		local t2 = fraction((x + (phase * 3)) / wave2)
		local swell = 0.5 + (0.5 * math["sin"](((x + phase) / wave3) * 6.283185))
		local snowHeight = baseline + (amp1 * ridgeShape(t1)) + (amp2 * ridgeShape(t2)) + (amp3 * swell)
		snowHeight = (snowHeight \ 1)
		if (snowHeight < 1)
			snowHeight = 1
		end
		if (snowHeight > height)
			snowHeight = height
		end
		local column = Plush["createImage"](1, snowHeight, r, g, b, 255)
		Plush["blitImage"](layer, column, x, (height - snowHeight), false, 1.0, 0.0)
		Plush["killImage"](column)
	end
	return layer
end

local farRidgeH  = 210
local midRidgeH  = 180
local nearRidgeH = 150

local farRidge  = buildRidgeLayer(screenW, farRidgeH,   58,  66,  86, 60, 480, 44, 120, 16, 960, 22, 130)
local midRidge  = buildRidgeLayer(screenW, midRidgeH,  116, 126, 146, 44, 320, 54,  80, 20, 480, 18,  40)
local nearRidge = buildRidgeLayer(screenW, nearRidgeH, 200, 210, 224, 34, 240, 62,  60, 24, 320, 16, 210)

local farRidgeY  = screenH - farRidgeH
local midRidgeY  = screenH - midRidgeH
local nearRidgeY = screenH - nearRidgeH

local streakLong  = Plush["createImage"](36, 2, 232, 238, 246, 150)
local streakShort = Plush["createImage"](18, 1, 232, 238, 246, 110)

local driftActive = {}
local driftRecycleQueue = {}
local driftSeed = 45
local driftStart = 0 - 40
local driftEnd = screenW + 40

local function spawnDrift()
	if (math["random"](100) > driftSeed)
		return
	end

	local driftRow = not
	if (#driftRecycleQueue > 0)
		driftRow = table["remove"](driftRecycleQueue, #driftRecycleQueue)
	else
		driftRow = {}
	end

	driftRow["x"] = driftStart
	driftRow["y"] = math["random"](60, screenH - 10)
	driftRow["gust"] = math["random"](9, 16)
	driftRow["lift"] = math["random"](0, 2) - 1
	if (math["random"](3) == 1)
		driftRow["surface"] = streakShort
	else
		driftRow["surface"] = streakLong
	end
	driftRow["front"] = (math["random"](2) == 1)
	table["insert"](driftActive, driftRow)
end

local function driftStep(drawFront)
	local driftIndex = 1
	while (driftIndex <= #driftActive)
		local driftRow = driftActive[driftIndex]
		if (driftRow["front"] == drawFront)
			Plush["blitImage"](WINTER_FRAMEBUFFER, driftRow["surface"], driftRow["x"], driftRow["y"], true, 1.0, 0.0)
			driftRow["x"] = driftRow["x"] + driftRow["gust"]
			driftRow["y"] = driftRow["y"] + driftRow["lift"]
		end

		if (driftRow["x"] > driftEnd) or not (Winter["between"](driftRow["y"], 0, screenH))
			table["insert"](driftRecycleQueue, table["remove"](driftActive, driftIndex))
		else
			driftIndex += 1
		end
	end
end

local titleFont = Font["loadFont"](Winter["getPath"]() + '../Resources/package/fonts/runetest.ps', 80)
local titleText = Font["renderText"]("No Game", titleFont, 255, 255, 255, 255)
local titleW, titleH = Plush["imageSize"](titleText)
local titleX = ((screenW - titleW) / 2) \ 1
local titleY = 170

local farScroll = 0
local midScroll = 0
local nearScroll = 0

local function wrapScroll(value)
	if (value >= screenW)
		return value - screenW
	end
	return value
end

local function blitWrapped(layer, scroll, y)
	local offset = (scroll \ 1)
	Plush["blitImage"](WINTER_FRAMEBUFFER, layer, offset, y, true, 1.0, 0.0)
	Plush["blitImage"](WINTER_FRAMEBUFFER, layer, (offset - screenW), y, true, 1.0, 0.0)
end

while not Metal["checkClose"]()
	local frameTime = Winter["getClock"]()

	farScroll = wrapScroll(farScroll + 0.25)
	midScroll = wrapScroll(midScroll + 0.6)
	nearScroll = wrapScroll(nearScroll + 1.2)
	spawnDrift()

	Plush["blitImage"](WINTER_FRAMEBUFFER, sky, 0, 0, false, 1.0, 0.0)
	blitWrapped(farRidge, farScroll, farRidgeY)
	Plush["blitImage"](WINTER_FRAMEBUFFER, titleText, titleX, titleY, true, 1.0, 0.0)
	driftStep(false)
	blitWrapped(midRidge, midScroll, midRidgeY)
	blitWrapped(nearRidge, nearScroll, nearRidgeY)
	driftStep(true)

	Metal["renderImage"](WINTER_FRAMEBUFFER, 0, 0, 1.0, 0.0)
	Metal["forceUpdate"]()

	if (frameTime <= WINTER_FRAMERATE)
		Winter["sleep"](((WINTER_FRAMERATE - frameTime + 0.5) \ 1))
	end
end

Metal["killWindow"]()
kill()
