from pathlib import Path
import subprocess
import os
import shutil

guiIconContainerPath = Path( '.', 'guiIcon' )
guiIconAssetFolderPath = Path( '.', 'assets', 'ui', 'gui_icons' )


#######################################################################################################################

def filterGuiIconBundles( decodedBundleStrings ):
  list = []
  for bundleString in decodedBundleStrings:
    if ( "/icongui" in bundleString ) or ( "/gui1" in bundleString ) or ( "/rangegui" in bundleString ):
      list.append( bundleString.split( '_' )[ -1 ] )
  return list


#######################################################################################################################

def clearContainer():
  if os.path.exists( guiIconContainerPath ):
    shutil.rmtree( guiIconContainerPath )
  os.mkdir( guiIconContainerPath )

  if os.path.exists( guiIconAssetFolderPath ):
    shutil.rmtree( guiIconAssetFolderPath )
  os.mkdir( guiIconAssetFolderPath )


#######################################################################################################################

def copyBundleFolders( guiIconFolderPaths ):
  for path in guiIconFolderPaths:
    folderName = os.path.basename( os.path.normpath( path ) )
    targetPath = Path( guiIconContainerPath, folderName )
    shutil.copytree( path, targetPath )


#######################################################################################################################

def removedExcessFolderEntries():
  for entry in os.listdir( guiIconAssetFolderPath ):
    currentEntryPath = Path( guiIconAssetFolderPath, entry )
    if ( "Uncompressed" in entry or "_#" in entry ):
      os.remove( currentEntryPath )

  shutil.rmtree( guiIconContainerPath )


#######################################################################################################################

def extractGuiIcons( guiIconFolderPaths ):
  clearContainer()

  copyBundleFolders( guiIconFolderPaths )

  print( "Extracting Sprites from GuiIconBundles..." )

  assetExtractorPath = Path( '.', 'asset_extractor', 'third_party', 'ArknightsStudioCLI', 'ArknightsStudioCLI.exe' )
  command = [
    assetExtractorPath,
    guiIconContainerPath.__str__(),
    '-o',
    guiIconAssetFolderPath.__str__(),
    '--asset-type',
    'sprite,tex2d',
    '--unity-version',
      '2022.3.22f1'
  ]
  subprocess.run(
    command,
    shell=True,
    capture_output=True,
    text=True
  )

  print( "Extract complete! Deleting not needed folders and files..." )

  removedExcessFolderEntries()

  print( "GuiIcon extraction and clean up complete!" )