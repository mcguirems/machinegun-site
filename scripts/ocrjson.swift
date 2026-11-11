import Foundation
import PDFKit
import Vision
import AppKit

// Read-only on the PDF. Usage: ocrjson <pdf> <firstPage> <lastPage> <outdir>
// Writes p<NN>.json: [{text, conf, x, y, w, h}] with y measured from the top (0..1).
let args = CommandLine.arguments
let pdf = PDFDocument(url: URL(fileURLWithPath: args[1]))!
let first = Int(args[2])!, last = min(Int(args[3])!, pdf.pageCount)
let outDir = URL(fileURLWithPath: args[4])

for n in first...last {
    let page = pdf.page(at: n - 1)!
    let box = page.bounds(for: .mediaBox)
    let scale = 3300.0 / max(box.width, box.height)
    let thumb = page.thumbnail(of: CGSize(width: box.width * scale, height: box.height * scale), for: .mediaBox)
    var rect = CGRect(origin: .zero, size: thumb.size)
    let cg = thumb.cgImage(forProposedRect: &rect, context: nil, hints: nil)!
    let req = VNRecognizeTextRequest()
    req.recognitionLevel = .accurate
    req.usesLanguageCorrection = true
    req.recognitionLanguages = ["en-US"]
    try VNImageRequestHandler(cgImage: cg).perform([req])
    var rows: [[String: Any]] = []
    for o in req.results ?? [] {
        guard let c = o.topCandidates(1).first else { continue }
        let b = o.boundingBox
        rows.append(["text": c.string, "conf": c.confidence, "x": b.minX, "y": 1 - b.maxY, "w": b.width, "h": b.height])
    }
    let data = try JSONSerialization.data(withJSONObject: rows)
    try data.write(to: outDir.appendingPathComponent(String(format: "p%02d.json", n)))
    print("p\(n): \(rows.count) lines")
}
