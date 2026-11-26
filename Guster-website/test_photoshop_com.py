import win32com.client
import os

print("Connecting to Photoshop...")
ps = win32com.client.Dispatch("Photoshop.Application.210")
print("Photoshop Version:", ps.Version)

doc = ps.Documents.Add(1440, 900, 72, "Test_PSD", 2, 1) # 2 = RGB, 1 = White background
print("Document created:", doc.Name)

# Create a layer group
group = doc.LayerSets.Add()
group.Name = "01 Header"

# Add a text layer inside group
text_layer = group.ArtLayers.Add()
text_layer.Kind = 2 # 2 = LayerKind.TEXT
text_item = text_layer.TextItem
text_item.Contents = "GUTSTER TOOLS"
text_item.Size = 24
text_item.Position = [100, 100]

psd_path = r"D:\Guster website\test_com.psd"
if os.path.exists(psd_path):
    os.remove(psd_path)

psd_options = win32com.client.Dispatch("Photoshop.PhotoshopSaveOptions")
doc.SaveAs(psd_path, psd_options)
doc.Close(2) # 2 = Don't save changes
print("Saved PSD to:", psd_path)
