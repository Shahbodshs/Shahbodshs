# Customizing your profile

Edit config/profile.json to change the name, role, contact email, interests, project links and palette. Run the commands below to rebuild the README and animation.

    python -m pip install -r requirements.txt
    python scripts/generate_assets.py
    python scripts/validate_assets.py

The generator creates README.md, assets/profile.gif, and assets/profile-static.png. The profile GIF is a single ten-second looping banner with decorative token connections. The still image offers an alternative for reduced motion. The renderer uses Arial and Consolas on Windows and DejaVu fonts on Linux, so generated text can vary slightly by system. Pillow is pinned in requirements.txt.

The validation workflow runs on pushes, pull requests and manual requests, with read-only repository permissions. It does not publish changes. Existing attention data in assets/data and scripts/generate_data.py is a separate illustrative fixture and does not supply the decorative banner.
