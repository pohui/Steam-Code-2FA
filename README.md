# Steam-Code-2FA

A tiny utility to extract 2FA URI(s) from SDA maFile (Steam Desktop Authenticator -- mobile authenticator file) `.maFile` exports and generate QR codes for importing into authenticator apps.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

This script looks for any `*.maFile` JSON files in the same folder as `main.py`, pulls the `uri` field, writes all URIs to `combined_uris.txt`, and generates PNG QR images inside a `qrcodes/` folder.

## Prerequisites

- Python 3.8 or newer
- The `*.maFile` (from Steam Desktop Authenticator) you want to extract 2FA information from

## Dependencies

The Python packages required are provided in `requirements.txt`. Install them with:

```powershell
python -m pip install -r requirements.txt
```

## Quick start

1. Place your `.maFile` file(s) in the same folder as `main.py`.
2. Run the script:

```powershell
python main.py
```

## What the script does

- Scans the current directory for `*.maFile` files.
- Loads each file as JSON and looks for a top-level `uri` key.
- Appends each URI to `combined_uris.txt` (one URI per line).
- Generates a QR code PNG for each URI and saves it to `qrcodes/<maFile_basename>_qr.png`.
- Prints a small progress line for each generated QR.

## Outputs

- `combined_uris.txt` — a newline-separated list of the extracted otpauth URIs.
- `qrcodes/` — folder with PNG QR images for each URI.

## Notes & known issues

- The script currently reads whatever `uri` is present in the `.maFile` and does not convert `otpauth://totp/` to `otpauth://steam/` by default. If you need Steam-style URIs you can modify the script:

  - In `main.py`, uncomment or add a replacement like:

    uri_value = uri_value.replace("otpauth://totp/", "otpauth://steam/")

  - Be aware some authenticator apps show different UI fields depending on the scheme.

- If a `.maFile` is not valid JSON it will be skipped with a console message.

## Security & privacy

- The extracted URIs and generated QR images contain secrets for 2FA. Treat them as sensitive data and remove them when no longer needed.

## Contributing

If you find bugs or want to improve Steam/TOTP handling or add features (batch rename, Steam-specific formatting, better error handling), please open an issue or a pull request.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
