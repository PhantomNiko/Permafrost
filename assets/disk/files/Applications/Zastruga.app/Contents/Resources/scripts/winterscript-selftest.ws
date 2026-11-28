@@ WinterScript self-test for 0.6 beta

assert(WINTER_VERSION == 0.6, "WINTER_VERSION should be 0.6")
assert(WINTER_RELEASE == "Beta", "WINTER_RELEASE should be Beta")
assert(typeOf(not) == "not", "standalone not should be the not value")
assert((not) == not, "standalone not should work before a closing parenthesis")
assert(select(1, not) == not, "standalone not should work before a function-call closing parenthesis")
notBoundaryArray = {not, 1}
assert(notBoundaryArray[1] == not and notBoundaryArray[2] == 1, "standalone not should work before a comma")
notBoundaryBracketArray = [not]
assert(notBoundaryBracketArray[1] == not, "standalone not should work before a closing bracket")
notBoundaryTable = {empty: not}
assert(notBoundaryTable["empty"] == not, "standalone not should work before a closing brace")
assert(missingValue == not, "missing variables should resolve to not")
assert((not false) == true, "not false should be true")

native shared = 12
local hidden = 77
local bareA, bareB, bareC
semiA = 1; semiB = 2; semiC = semiA + semiB

assert(bareA == not and bareB == not and bareC == not, "bare local declarations should default to not")
assert(semiA == 1 and semiB == 2 and semiC == 3, "semicolon-separated statements should work")
assert(shared == 12, "native variables should be visible in their declaring block")

function readShared()
	return shared
end

function readHidden()
	return hidden
end

assert(readShared() == not, "native variables should not be captured by functions")
assert(readHidden() == 77, "local variables should be visible inside nested functions")

if true
	assert(shared == not, "native variables should not be visible in nested blocks")
	assert(hidden == 77, "local variables should remain visible in nested if blocks")
end

for i = 1, 1
	assert(shared == not, "native variables should not be visible in loops")
	assert(hidden == 77, "local variables should remain visible in loops")
end

assert(hidden == 77, "local variables should remain visible in the current block")

if true
	native scopedBlockNative = 21
	local scopedBlockLocal = 22
	scopedBlockNativeValue = scopedBlockNative
	scopedBlockLocalValue = scopedBlockLocal
end

assert(scopedBlockNativeValue == 21 and scopedBlockLocalValue == 22, "native and local declarations should be readable in their declaring block")
assert(scopedBlockNative == not and scopedBlockLocal == not, "native and local declarations should not leak out of nested blocks")

function scopedNativeCaptureProbe()
	native scopedFunctionNative = 31
	local scopedFunctionLocal = 32
	function readScopedFunctionNative()
		return scopedFunctionNative
	end
	function readScopedFunctionLocal()
		return scopedFunctionLocal
	end
	return scopedFunctionNative, scopedFunctionLocal, readScopedFunctionNative(), readScopedFunctionLocal()
end

scopedNativeDirect, scopedLocalDirect, scopedNativeCaptured, scopedLocalCaptured = scopedNativeCaptureProbe()
assert(scopedNativeDirect == 31 and scopedLocalDirect == 32, "native and local declarations should be readable in their declaring function")
assert(scopedNativeCaptured == not and scopedLocalCaptured == 32, "nested functions should capture locals but not scoped native variables")
assert(scopedFunctionNative == not and scopedFunctionLocal == not, "native and local declarations should not leak out of functions")
assert(readScopedFunctionNative() == not, "scoped native variables should remain unavailable after return")

function scopedNativeFunctionProbe()
	native function scopedNativeFunction()
		return 61
	end
	local function scopedLocalFunction()
		return 62
	end
	return scopedNativeFunction(), scopedLocalFunction()
end

scopedNativeFunctionValue, scopedLocalFunctionValue = scopedNativeFunctionProbe()
assert(scopedNativeFunctionValue == 61 and scopedLocalFunctionValue == 62, "scoped native and local functions should be callable in their declaring function")
assert(scopedNativeFunction == not and scopedLocalFunction == not, "scoped native and local function declarations should not leak")

function add(x, y)
	return x + y
end

native function nativeMul(x, y)
	return x * y
end

local function localOnly()
	return 123
end

function readNativeMul()
	return nativeMul
end

runner = add
box = {run: runner}
assert(box["run"](4, 5) == 9, "functions should be first-class values")
assert(nativeMul(3, 4) == 12, "native function declarations should work")
assert(localOnly() == 123, "local functions should be callable in the current block")
assert(readNativeMul() == not, "native function declarations should not be visible inside functions")

if true
	assert(nativeMul == not, "native function declarations should not be visible in nested blocks")
	assert(localOnly() == 123, "local functions should remain visible in nested blocks")
end

decayValue = 0
decay function stepDecay()
	decayValue = 1
	decayValue = 11
end

stepDecay()
assert(decayValue == 1, "decay functions should start in the background after the calling statement")
assert(decayValue == 11, "decay functions should keep advancing between regular script statements")

priorityValue = 0
decay function priorityDecay()
	priorityValue = 10
	priorityValue *= 10
end

priorityDecay()
priorityValue += 1
assert(priorityValue == 110, "regular script writes should happen before the coroutine takes its turn")

replaceValue = 0
decay function firstDecay()
	replaceValue = 1
	replaceValue = 2
end

decay function secondDecay()
	replaceValue = 99
end

firstDecay()
secondDecay()
assert(replaceValue == 99, "starting a new decay function should replace the old coroutine")

killedValue = 0
decay function killTarget()
	killedValue = 5
	killedValue = 50
end

killTarget()
kill()
assert(killedValue == 5, "kill() should stop the active coroutine before its next turn")

varargHead = not
varargTail = not
decay function varargDecay(head, ...)
	varargHead = head
	varargTail = select(2, ...)
end

varargDecay(7, 8, 9)
assert(varargHead == 7 and varargTail == not, "decay functions should accept regular parameters before varargs")
assert(varargTail == 9, "decay functions should parse trailing varargs")

inlineDecay = 0
decay function inlineDecayStep()
	inlineDecay += 1
	inlineDecay += 1
	inlineDecay += 1
end

inlineDecayStep()
inlineLoop = 0
while inlineLoop < 2
	inlineLoop += 1
	inlineLoop += 1
end
assert(inlineDecay == 3, "decay functions should keep advancing inside inline bytecode loop bodies")

function triple()
	return 1, 2, 3
end

a, b, c, d = triple()
assert(a == 1 and b == 2 and c == 3 and d == not, "multi-value returns and assignments should work")

function buildNestedAccessor()
	local hiddenTable = {{hp: 7}}
	local hiddenText = "nest"
	function nestedRead(i)
		return hiddenTable[i]["hp"], hiddenText
	end
	return nestedRead(1)
end

nestedHp, nestedText = buildNestedAccessor()
assert(nestedHp == 7 and nestedText == "nest", "nested functions should capture outer locals")

branch = 0
for i = 1, 6
	if i == 2
		branch += 1
	elseif i == 4
		branch += 10
		break
	else
		branch += 100
	end
end
assert(branch == 211, "elseif and break should work")

nestedFlow = "before/"
nest("plain-nest")
	nestedFlow = nestedFlow + "plain/"
end
nestedFlow = nestedFlow + "after"
assert(nestedFlow == "before/plain/after", "nest blocks should execute in normal flow")

forwardJumpFlow = "before/"
jumpTo("forward-jump-target")
forwardJumpFlow = forwardJumpFlow + "skipped/"
nest("forward-jump-target")
	forwardJumpFlow = forwardJumpFlow + "target/"
end
forwardJumpFlow = forwardJumpFlow + "after"
assert(forwardJumpFlow == "before/target/after", "jumpTo should jump forward to a nest label and skip intervening statements")

backwardJumpFlow = ""
backwardJumpCount = 0
nest("backward")
	backwardJumpCount += 1
	backwardJumpFlow = backwardJumpFlow + toString(backwardJumpCount)
	if backwardJumpCount < 3
		jumpTo("backward")
	end
end
backwardJumpFlow = backwardJumpFlow + "/after"
assert(backwardJumpFlow == "123/after", "jumpTo should support bounded backward jumps")

nestedJumpFlow = "before/"
nest("outer-jump-target")
	nestedJumpFlow = nestedJumpFlow + "outer-start/"
	jumpTo("inner-jump-target")
	nestedJumpFlow = nestedJumpFlow + "skipped/"
	nest("inner-jump-target")
		nestedJumpFlow = nestedJumpFlow + "inner/"
	end
	nestedJumpFlow = nestedJumpFlow + "outer-end/"
end
nestedJumpFlow = nestedJumpFlow + "after"
assert(nestedJumpFlow == "before/outer-start/inner/outer-end/after", "jumpTo should jump to nested nest labels in the active block")

badNestChunk, badNestError = load("nest(1)\nend")
assert(badNestChunk == not and string["find"](badNestError, "nest labels must be string literals") ~= not, "nest labels should require string literals")

emptyNestChunk, emptyNestError = load("nest(\"\")\nend")
assert(emptyNestChunk == not and string["find"](emptyNestError, "nest label must not be empty") ~= not, "nest labels should reject empty strings")

repeatCount = 0
repeat
	repeatCount += 1
until repeatCount == 3
assert(repeatCount == 3, "repeat/until should work")

iterSum = 0
for idx, value in ipairs({2, 4, 6})
	iterSum += idx + value
end
assert(iterSum == 18, "ipairs generic for loops should work")

map = {alpha: 1, beta: 2}
pairSum = 0
for key, value in pairs(map)
	pairSum += len(key) + value
end
assert(pairSum == 12, "pairs generic for loops should work")

nextKey1, nextValue1 = next(map)
nextKey2, nextValue2 = next(map, nextKey1)
assert(nextKey1 == "alpha" and nextValue1 == 1 and nextKey2 == "beta" and nextValue2 == 2, "next should iterate deterministically")

arr = {10, 20, 30}
assert(arr[1] == 10 and arr[3] == 30 and arr[4] == not, "arrays should be 1-based and return not on missing entries")
arr[4] = 40
assert(arr[4] == 40 and #arr == 4, "array writes and # should work")

mixed = {1, 2, ["name"] = "winter"}
assert(mixed[1] == 1 and mixed[2] == 2 and mixed["name"] == "winter" and len(mixed) == 2, "mixed brace literals should preserve numeric entries")

tree[1]["branch"][1] = "leaf"
assert(tree[1]["branch"][1] == "leaf", "indexed assignment should auto-create nested containers")

hybrid = {4, 5}
hybrid[0] = 3
assert(hybrid[0] == 3 and hybrid[1] == 4 and hybrid[2] == 5, "array-to-table promotion should preserve existing values")

assert((10 / 4) > 2.4 and (10 / 4) < 2.6, "slash division should be floating-point")
assert((10 \ 4) == 2, "backslash division should be integer division")
assert((2 ^ 3) == 8, "exponentiation should work")
assert(("hi" and 7) == 7, "and should return the right operand when the left side is truthy")
assert((not or 9) == 9, "or should return the fallback operand when the left side is not")
assert((5 != 6) == true and (5 != 5) == false and (5 ~= 6) == true and (5 ~= 5) == false, "not-equal operators should work")
assert((false && error("&& should short-circuit")) == false, "&& should short-circuit false left operands")
assert((true || error("|| should short-circuit")) == true, "|| should short-circuit true left operands")
assert(("hi" && 7) == 7, "&& should return the right operand when the left side is truthy")
assert(((not) || 9) == 9, "|| should return the fallback operand when the left side is not")

compoundValue = 10
compoundValue += 5
assert(compoundValue == 15, "+= should work")
compoundValue -= 4
assert(compoundValue == 11, "-= should work")
compoundValue *= 3
assert(compoundValue == 33, "*= should work")

compoundFloat = 10.0
compoundFloat /= 4
assert(compoundFloat > 2.49 and compoundFloat < 2.51, "/= should work on floating-point values")

compoundValue = 17
compoundValue \= 5
assert(compoundValue == 3, "\\= should work")
compoundValue %= 5
assert(compoundValue == 3, "%= should work")
compoundValue = 2
compoundValue ^= 5
assert(compoundValue == 32, "^= should work")

indexedCompound = {10, score: 5, nested: {value: 2}}
indexedCompound[1] += 7
indexedCompound["score"] *= 3
indexedCompound["nested"]["value"] ^= 4
indexedCompound[2] = 10.0
indexedCompound[2] /= 4
indexedCompound[3] = 17
indexedCompound[3] \= 5
indexedCompound[4] = 17
indexedCompound[4] %= 5
assert(indexedCompound[1] == 17 and indexedCompound["score"] == 15 and indexedCompound["nested"]["value"] == 16, "compound assignment should work on indexed table values")
assert(indexedCompound[2] > 2.49 and indexedCompound[2] < 2.51 and indexedCompound[3] == 3 and indexedCompound[4] == 2, "compound assignment should work on indexed numeric values")

assert("winter"["upper"]() == "WINTER", "bound string methods should work")
assert(string["len"]("winter") == 6, "string len should work")
assert(string["lower"]("WS") == "ws", "string lower should work")
assert(string["sub"]("winter", 2, 4) == "int", "string sub should work")
assert(string["sub"]("winter", 1, 0) == "", "string sub with an end index of 0 should be empty")
assert(string["sub"]("winter", 0) == "winter", "string sub with a start index of 0 should clamp to 1")
assert(string["sub"]("winter", 3, 0) == "", "string sub with end before start should be empty")
assert(string["sub"]("winter", -3) == "ter", "string sub with a negative start should count from the end")
assert(string["sub"]("winter", 2, -2) == "inte", "string sub with a negative end should count from the end")
assert(string["sub"]("winter", -10, 2) == "wi", "string sub with a start before the string should clamp to 1")
assert(string["sub"]("winter", 1, -10) == "", "string sub with an end before the string should be empty")

findStart, findEnd = string["find"]("winter 42", "%d+")
assert(findStart == 8 and findEnd == 9, "string find should return match bounds")

findOnly = string["find"]("winter 42", "%d+")
assert(findOnly == 8, "single-target call assignment should keep only the first return value")

matchWord, matchNumber = string["match"]("cat-42", "(%a+)%-(%d+)")
assert(matchWord == "cat" and matchNumber == "42", "string match should return captures")

gmatchLen = 0
for _, piece in ipairs(string["gmatch"]("1,22,333", "%d+"))
	gmatchLen += len(piece)
end
assert(gmatchLen == 6, "string gmatch should collect matches")

byteA, byteZ = string["byte"]("AZ", 1, 2)
assert(byteA == 65 and byteZ == 90, "string byte should return byte values")
assert(string["char"](119, 115) == "ws", "string char should construct strings from byte values")
assert(string["format"]("%s-%d", "ws", 3) == "ws-3", "string format should work")
assert(string["rep"]("ha", 3) == "hahaha", "string rep should work")

assert(gsub("item42 item7", "%d+", "[n]") == "item[n] item[n]", "gsub should use Lua-style patterns by default")
swap = {cat: "dog", fox: "wolf"}
assert(gsub("cat fox cat", "/cat|fox/", swap) == "dog wolf dog", "gsub should support regex replacements from tables")

nums = {3, 1, 2}
table["insert"](nums, 4)
removed = table["remove"](nums, 2)
table["sort"](nums)
assert(removed == 1 and table["concat"](nums, "-") == "2-3-4", "table library helpers should work")

plainTable = {}
table["insert"](plainTable, 3)
table["insert"](plainTable, 1)
table["insert"](plainTable, 2, 2)
plainRemoved = table["remove"](plainTable, 1)
table["sort"](plainTable)
assert(plainRemoved == 3 and table["concat"](plainTable, "-") == "1-2", "table helpers should accept plain tables too")

assert(math["floor"](3.9) == 3, "math floor should work")
assert(math["ceil"](3.1) == 4, "math ceil should work")
assert(math["abs"](-7) == 7, "math abs should work")
assert(math["min"](3, 1, 4) == 1, "math min should work")
assert(math["max"](3, 1, 4) == 4, "math max should work")
assert(math["sqrt"](81) == 9, "math sqrt should work")
assert(math["log"](1) == 0, "math log should work")
assert(math["pi"] > 3, "math pi should be populated")
assert(math["abs"](math["sin"](math["rad"](90)) - 1.0) < 0.001, "math sin/rad should work")
assert(math["abs"](math["cos"](math["rad"](0)) - 1.0) < 0.001, "math cos/rad should work")

math["randomSeed"](12345)
randomA = math["random"](100)
math["randomSeed"](12345)
randomB = math["random"](100)
assert(randomA == randomB, "math random should be deterministic after reseeding")
assert(randomA >= 1 and randomA <= 100, "math random with one argument should be 1-based and inclusive")

math["randomSeed"](54321)
randomC = math["random"](3, 3)
assert(randomC == 3, "math random with equal min/max should return that value")

math["randomSeed"](22222)
randomD = math["random"](2, 5)
assert(randomD >= 2 and randomD <= 5, "math random with two arguments should be inclusive")

assert(toNumber("ff", 16) == 255, "toNumber should support bases")
assert(toNumber("nope") == not, "toNumber should return not on failure")
assert(toString(not) == "not", "toString should render the not value as not")

ok, boom = pcall(error, "boom")
assert(ok == false and boom == "boom", "pcall should capture errors")

selectA, selectB = select(2, 10, 20, 30)
assert(selectA == 20 and selectB == 30, "select should return the requested tail values")
assert(select(5, 10, 20) == not, "select should return not when the index is out of range")
assert(collectGarbage() == not, "collectGarbage should be available")

chunk = load("return 8, 9")
chunkA, chunkB = chunk()
assert(chunkA == 8 and chunkB == 9, "load should return callable chunks")

runA, runB, runC, runD = runFile("ast/scripts/winterscript-selftest-loader.ws")
assert(runA == 5 and runB == 6 and runC == 42 and runD == 42, "runFile should execute scripts and preserve relative path loading")

loader = loadFile("ast/scripts/winterscript-selftest-loader.ws")
loadA, loadB, loadC, loadD = loader()
assert(loadA == 5 and loadB == 6 and loadC == 42 and loadD == 42, "loadFile should return callable script chunks")

assert(utf8["len"]("abc") == 3, "utf8 len should work")
assert(utf8["offset"]("abc", 2) == 2, "utf8 offset should work")

clockValue = os["clock"]()
timeValue = os["time"]()
assert(clockValue >= 0 and timeValue > 0, "os helpers should be available")

tempPath = "/tmp/winterscript-selftest.tmp"
if (WINTER_WINDOWS_ENABLED)
	tempPath = WINTER_TEMP_DIRECTORY + "winterscript-selftest.tmp"
end
writer = io["open"](tempPath, "w")
assert(typeOf(writer) == "table", "io open should return a file table")
assert(writer["write"]("alpha\nbeta") == true, "file write should succeed")
assert(writer["close"]() == true, "file close should succeed")

reader = io["open"](tempPath, "r")
assert(reader["read"]() == "alpha", "file read should read one line")
assert(reader["read"]("*a") == "beta", "file read *a should read the rest of the file")
assert(reader["close"]() == true, "file close should succeed after reading")

pipeCommand = "printf winter"
pipeExpected = "winter"
if (WINTER_WINDOWS_ENABLED)
	pipeCommand = "echo winter"
	pipeExpected = "winter\r\n"
end
pipe = io["popen"](pipeCommand, "r")
assert(typeOf(pipe) == "table", "io popen should return a pipe table")
assert(pipe["read"]("*a") == pipeExpected, "pipe read should capture command output")
assert(pipe["close"]() == true, "pipe close should succeed")

plushDeskModel = runFile("package/3d/plush-desk.ws")
assert(typeOf(plushDeskModel) == "table" and #plushDeskModel == 48, "plush-desk model should load as a 48-quad table")
assert(typeOf(plushDeskModel[1]) == "table", "plush-desk first quad should be a table")
assert(typeOf(plushDeskModel[1]["tl"]) == "table" and plushDeskModel[1]["texture"] == 1, "plush-desk quad data should preserve corners and texture ids")
deskXBefore = plushDeskModel[1]["tl"][1]
deskYBefore = plushDeskModel[1]["tl"][2]
deskZBefore = plushDeskModel[1]["tl"][3]
plushDeskModel[1]["tl"][1] = deskXBefore + 5
plushDeskModel[1]["tl"][2] = deskYBefore + 6
plushDeskModel[1]["tl"][3] = deskZBefore + 7
assert(plushDeskModel[1]["tl"][1] == deskXBefore + 5 and plushDeskModel[1]["tl"][2] == deskYBefore + 6 and plushDeskModel[1]["tl"][3] == deskZBefore + 7, "imported model quads should support nested coordinate mutation")

print("WinterScript self-test: PASS")
