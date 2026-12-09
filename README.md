# Braid Translation

[RU](README_RU.md) | [<b>EN</b>](README.md)

<b>README доступно на русском, [нажмите здесь для перехода](README_RU.md)</b>
A collection of tools that makes it easier to translate Braid: Anniversary Edition.
To prevent copyright issues - you have to use your own licensed copy of game. And download some external tools. See `Requirements` section.

## Requirements

- OS Windows
- Copy of game
- Python runtime (tested v. 3.14.7)
- Poedit [https://github.com/vslavik/poedit](https://github.com/vslavik/poedit) (tested v. 3.10)
  - or GNU GetText tools
- HDiffPatch [https://github.com/sisong/HDiffPatch](https://github.com/sisong/HDiffPatch) (tested v. 5.1.3)
- BraidDatTool [https://github.com/Thief1987/BraidDatTool](https://github.com/Thief1987/BraidDatTool) (tested v. 2.0)
- (optional) Inno Setup (tested v. 7.1.1)

## Installation

- Clone repo or download repo .zip archive and unpack it
- Place HdiffPatch (hdiffz.exe, hpatchz.exe), BraidDatTool.exe files in `external` folder
- Specify some paths in top of `config.py`:
  - Game folder at `path_to_game` variable
  - Poedit folder at `path_to_poedit` variable
- Open CMD or PowerShell in repo folder.
- To get readable game files execute `python unpacker.py`. <b>You should only need to do this once.</b>
- If everything is okay, look `output` folder.
- You would see `deserialized_subtitles.json` and `deserialized_static_text.po`. You can translate this files in any way you want, but i need to warn about this:
  - Don't touch fields `offset` and `length` in `deserialized_subtitles.json`. It used to recreate binary data with translated fields. And if this change - game maybe crash.
- To check translation in game build:
  - Execute `python build.py`.
  - If all is okay - game will start
  - If not - the screen may flash black

## Patch generation

To generate translation patch:

- Execute `python patcher.py --locale [ your-locale ]`
- Wait some time (it takes 6-7 minutes on my system). It needs to generate small sized patch
- Check folder `output/patch`.
- If all is okay, there will 4 files.
  - Two of them, used to install translation in game
  - And another two, used to revert translation changes
- With these files (+ hpatchz.exe) you can apply translation to original game.
  - Place these files in `data` folder in game folder.
  - Start `install.bat`
  - If all is okay, translation will be applied
  - To revert, start `uninstall.bat`
- To generate one file installer:
  - Open `installer_generator.iss` in Inno Setup.
  - Configure it (it need make only once for one language):
    - Change line `#define UsedLocale "##"` where ## is [ your-locale ].
    - Change AppName in [Setup] section.
    - Add your language in [Languages] section. See Inno Setup docs for it.
    - Add new messages for your language in [CustomMessages] section. See how this performed on another languages.
  - Compile script.
  - Result will be in `output` folder. Ready for distribute.

## Troubleshooting

If after another `build.py` executing you will not see worked game, and you didn't remember what you did, you can repair game only through `Check game integrity` in Steam, or reinstall whole game.
Make more backups, and remember what you do.
Some backups will produced after unpacking game data archive. But usually these backups fully original and needed for correct work with binaries. This is (braid.dat.back and en.subtitles.bin.back)

## Additional tools

To smooth work with AI to translate large amount of text i've write some tool scripts to split deserialized data to acceptable format to AI, and merge it back. Because AI can make mistakes on a long distance, i've tried to translate whole `deserialized_subtitles.json` file and AI corrupt this file everytime. File partitioning help with this. Check `additional_tools` folder for this.

```
  - extractor.py [ deserialized_subtitles.json ] -- compact text data
  - splitter.py [ extractor.py output file ] -- split text into many files, places output in `additional_tools/splitted_original` folder
  - merger.py -- merge all files into one extractor.py output file type
  - to_deserialized_format.py [ extractor.py output file ] [ original_deserialized_subtitles.json ] -- format extractor.py output file according deserealized_subtitles file type
```

## Additional notes

Translation maked this way will physically replace english localization files. Usually, it works fine.
Font, which used in game, may not contain glyphs of your language. As a result, game will not display these glyps. For example, russian text is completely invisible with the original font.
To fix it, follow to unpacked game data archive folder in `fonts` folder. Replace `KarminaBold.mod_otf` for common text and `KarminaBoldItalic.mod_otf` for italic text, with your font, which contain glyphs of your language.

## Status

General development is ended. Adding new features stopped. If any you catch a bug, open issue, and maybe i will make fix for it in the future. I've did what i want - completely translate Braid on Russian.

AI assisted.

## License

(с) MIT 2026
