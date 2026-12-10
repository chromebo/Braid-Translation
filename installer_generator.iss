; Set the target game locale here, or pass it to the compiler with ISCC /DUsedLocale=ru.
#ifndef UsedLocale
  #define UsedLocale "ru"
#endif

[Setup]
AppName=Русификатор Braid: Anniversary Edition
AppVersion=1.0
AppPublisher=chromebo
; Use the default Steam installation path for the game.
DefaultDirName={autopf32}\Steam\steamapps\common\Braid Anniversary Edition\
AppendDefaultDirName=no
DirExistsWarning=no
DisableProgramGroupPage=yes
; Store the uninstaller files in the game folder.
UninstallFilesDir={app}\_localization_uninstall
OutputBaseFilename="Braid_AE_{#UsedLocale}_patch_Setup"
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
LicenseFile=third_party_license.txt

[Languages]
Name: "russian"; MessagesFile: "compiler:Languages\Russian.isl"
Name: "english"; MessagesFile: "compiler:Default.isl"

[CustomMessages]

english.GameArchiveNotFound=Could not find braid.dat. Select the game's installation folder.
english.BackupFailed=Could not create a backup. Check write permissions.
english.PatchFailed=Could not apply the patch. Verify the integrity of the game files.
english.HpatchLaunchFailed=[ERROR] Could not start hpatchz.exe. System error:
english.UninstallSuccess=The translation patch was removed and the original game files were restored.

russian.GameArchiveNotFound=Не найден файл braid.dat. Укажите папку установленной игры.
russian.BackupFailed=Не удалось создать резервную копию. Проверьте права доступа.
russian.PatchFailed=Не удалось применить патч. Проверьте целостность файлов игры.
russian.HpatchLaunchFailed=Не удалось запустить hpatchz.exe. Системная ошибка:
russian.UninstallSuccess=Русификатор удалён, оригинальные файлы игры восстановлены.

[Files]
; Store hpatchz and the reverse patch alongside the uninstaller so they remain available during removal.
Source: "external\hpatchz.exe"; DestDir: "{app}\_localization_uninstall"; Flags: ignoreversion
Source: "output\patch\{#UsedLocale}_reverse_patch.hdiff"; DestDir: "{app}\_localization_uninstall"; Flags: ignoreversion
; The forward patch is only needed during installation, so extract it to the temporary folder.
Source: "output\patch\{#UsedLocale}_patch.hdiff"; DestDir: "{tmp}"; Flags: deleteafterinstall

[UninstallDelete]
; Remove any temporary backup left behind after the reverse patch is applied.
Type: files; Name: "{app}\braid.dat.bak"

[Code]
// 1. Validate the selected game folder before installation.
function NextButtonClick(CurPageID: Integer): Boolean;
begin
  Result := True;
  if CurPageID = wpSelectDir then
  begin
    if not FileExists(ExpandConstant('{app}\data\braid.dat')) then
    begin
      MsgBox(CustomMessage('GameArchiveNotFound'), mbError, MB_OK);
      Result := False;
    end;
  end;
end;

// Apply an HDiff patch during installation or uninstallation.
function ApplyHDiffPatch(PatchFilePath: String; IsUninstall: Boolean): Boolean;
var
  ExePath, DatFile, BakFile, Params: String;
  ResultCode: Integer;
begin
  Result := False;
  ExePath := ExpandConstant('{app}\_localization_uninstall\hpatchz.exe');
  DatFile := ExpandConstant('{app}\data\braid.dat');
  BakFile := ExpandConstant('{app}\data\braid.dat.bak');

  if not FileExists(DatFile) then
  begin
    MsgBox(CustomMessage('GameArchiveNotFound'), mbError, MB_OK);
    Exit;
  end;

  // Create a backup if one does not already exist.
  if not FileExists(BakFile) then
  begin
    if not CopyFile(DatFile, BakFile, False) then
    begin
      MsgBox(CustomMessage('BackupFailed'), mbError, MB_OK);
      Exit;
    end;
  end;

  // Build the arguments: hpatchz.exe -f "braid.dat.bak" "patch.hdiff" "braid.dat".
  Params := '-f "' + BakFile + '" "' + PatchFilePath + '" "' + DatFile + '"';

  // Run hpatchz.exe and wait for it to finish.
  if Exec(ExePath, Params, ExpandConstant('{app}\data'), SW_SHOW, ewWaitUntilTerminated, ResultCode) then
  begin
    if ResultCode = 0 then
    begin
      // On success, remove the backup.
      DeleteFile(BakFile);
      Result := True;
    end
    else
    begin
      // On failure, restore the original file from the backup and notify the user.
      CopyFile(BakFile, DatFile, False);
      DeleteFile(BakFile);
      MsgBox(CustomMessage('PatchFailed'), mbError, MB_OK);
    end;
  end
  else
  begin
    MsgBox(CustomMessage('HpatchLaunchFailed') + ' ' + SysErrorMessage(ResultCode), mbError, MB_OK);
  end;
end;

// 2. Installation logic (runs after the files have been extracted).
procedure CurStepChanged(CurStep: TSetupStep);
var
  PatchPath: String;
begin
  if CurStep = ssPostInstall then
  begin
    PatchPath := ExpandConstant('{tmp}\{#UsedLocale}_patch.hdiff');
    if not ApplyHDiffPatch(PatchPath, False) then
    begin
      // If patching fails, close Setup to avoid leaving a broken uninstaller behind.
      WizardForm.Close;
    end;
  end;
end;

// 3. Uninstallation logic (runs before the uninstaller removes hpatchz.exe and the reverse patch).
procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  ReversePatchPath: String;
begin
  if CurUninstallStep = usUninstall then
  begin
    ReversePatchPath := ExpandConstant('{app}\_localization_uninstall\{#UsedLocale}_reverse_patch.hdiff');
    if ApplyHDiffPatch(ReversePatchPath, True) then
    begin
      MsgBox(CustomMessage('UninstallSuccess'), mbInformation, MB_OK);
    end;
  end;
end;