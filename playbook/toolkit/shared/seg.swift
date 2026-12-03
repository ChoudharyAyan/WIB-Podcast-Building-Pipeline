import Foundation
import Vision
import CoreImage
import AppKit
let a=CommandLine.arguments; let dir=a[1], out=a[2]
let ctx=CIContext()
let files=try! FileManager.default.contentsOfDirectory(atPath:dir).filter{$0.hasSuffix(".png")}.sorted()
for f in files { autoreleasepool {
 let img=CIImage(contentsOf:URL(fileURLWithPath:dir+"/"+f))!
 let r=VNGeneratePersonSegmentationRequest(); r.qualityLevel = .accurate; r.outputPixelFormat=kCVPixelFormatType_OneComponent8
 try! VNImageRequestHandler(ciImage:img).perform([r])
 var m=CIImage(cvPixelBuffer:r.results![0].pixelBuffer)
 m=m.transformed(by:CGAffineTransform(scaleX:img.extent.width/m.extent.width,y:img.extent.height/m.extent.height))
 let b=CIFilter(name:"CIBlendWithMask",parameters:["inputImage":img,"inputBackgroundImage":CIImage(color:.clear).cropped(to:img.extent),"inputMaskImage":m])!.outputImage!
 try! ctx.writePNGRepresentation(of:b,to:URL(fileURLWithPath:out+"/"+f),format:.RGBA8,colorSpace:CGColorSpace(name:CGColorSpace.sRGB)!)
}}
