
var doc = app.documents.add(800, 600, 72, 'TestDoc');
var textLayer = doc.artLayers.add();
textLayer.kind = LayerKind.TEXT;
textLayer.textItem.contents = 'Hello Photoshop';
var file = new File('D:/Guster website/test.psd');
doc.saveAs(file);
doc.close(SaveOptions.DONOTSAVECHANGES);
app.quit();
