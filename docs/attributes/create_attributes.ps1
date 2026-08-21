$elements = @(
"P1022 has category of carrier",
"P1023 has extent of manifestation",
"P1024 has intended audience of manifestation",
"P1027 has use rights",
"P1218 has media type",
"P1221 has material",
"P1222 has base material",
"P1223 has applied material",
"P1224 has playing speed",
"P1225 has recording method",
"P1228 has number of recording tracks",
"P1229 has track configuration",
"P1230 has number of sound channels",
"P1231 has equalization",
"P1232 has noise reduction",
"P1237 has dimensions",
"P1238 has terms of availability",
"P1240 has bibliographic format",
"P1241 has binding",
"P1242 has physical characteristic",
"P1243 has reduction ratio",
"P1256 has manufacturing process",
"P1262 has unitary structure",
"P1263 has category of manifestation",
"P1264 has category of embodied content",
"P1275 has extent of unitary structure",
"P1276 has extent of unit",
"P1277 has extent of embodied content",
"P1278 has extent of aggregated content",
"P1281 has image resolution",
"P1283 has regional encoding",
"P1285 has designation of number of sound channels",
"P1287 has playing time",
"P1289 has encoding format"
)

foreach ($element in $elements) {
    New-Item -ItemType Directory -Force -Path $element | Out-Null

    $id = ($element -split ' ')[0]
    New-Item -ItemType File -Force `
        -Path (Join-Path $element "$id.md") | Out-Null
}