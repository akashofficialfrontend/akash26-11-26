try {
    $ps = New-Object -ComObject Photoshop.Application.210
    $doc = $ps.Documents.Add(1440, 900, 72, "Test_PS", 2, 1) # 2 = RGB, 1 = White
    $group = $doc.LayerSets.Add()
    $group.Name = "01 Header"
    $textLayer = $group.ArtLayers.Add()
    $textLayer.Kind = 2
    $textLayer.TextItem.Contents = "GUTSTER TOOLS - COM TEST"
    $textLayer.TextItem.Size = 28
    $textLayer.TextItem.Position = @(100, 100)
    
    $saveOptions = New-Object -ComObject Photoshop.PhotoshopSaveOptions
    $doc.SaveAs("D:\Guster website\test_ps.psd", $saveOptions)
    $doc.Close(2)
    Write-Host "SUCCESS: PSD Created at D:\Guster website\test_ps.psd"
} catch {
    Write-Host "ERROR: $_"
}
