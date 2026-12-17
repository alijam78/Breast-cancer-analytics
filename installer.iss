
#define MyAppName "Breast Cancer Analytics"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "Breast Cancer Analytics"
#define MyAppExeName "BreastCancerAnalytics.exe"

[Setup]
AppId={{A7B2C9D1-5E4F-4A8B-9C3D-6F1E2B8A9D40}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}

DefaultDirName={autopf}\Breast Cancer Analytics
DefaultGroupName={#MyAppName}

UninstallDisplayIcon={app}\{#MyAppExeName}
SetupIconFile=BreastCancerAnalytics.ico

OutputDir=installer_output
OutputBaseFilename=BreastCancerAnalytics_Setup

Compression=lzma
SolidCompression=yes
WizardStyle=modern

ArchitecturesInstallIn64BitMode=x64

DisableProgramGroupPage=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "dist\BreastCancerAnalytics.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon; IconFilename: "{app}\{#MyAppExeName}"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName}"; Flags: postinstall nowait skipifsilent
