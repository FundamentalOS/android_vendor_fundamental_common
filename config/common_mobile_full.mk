#
# Copyright (C) The LineageOS Project
# Copyright (C) 2026 FundamentalOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#

# Inherit common FundamentalOS stuff
$(call inherit-product, vendor/fundamental/common/config/common_mobile.mk)

PRODUCT_SIZE := full

# Apps carried over from LineageOS (FundamentalOS forks)
PRODUCT_PACKAGES += \
    Camelot \
    Etar \
    Recorder

# Google apps still ask for GoogleSansFlex
$(call inherit-product-if-exists, external/google-fonts/google-sans-flex/fonts.mk)

# Fonts
PRODUCT_PACKAGES += \
    fonts_customization.xml \
    FontFundamentalSansOverlay \
    FundamentalNumerals.otf \
    FundamentalSans.ttf \
    FundamentalSans-Italic.ttf

# Include the LatinIME dictionaries
PRODUCT_PACKAGE_OVERLAYS += vendor/fundamental/common/overlay/dictionaries
PRODUCT_ENFORCE_RRO_EXCLUDED_OVERLAYS += vendor/fundamental/common/overlay/dictionaries
