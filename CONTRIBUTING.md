<!--
     Copyright (C) 2026 FundamentalOS

     Licensed under the Apache License, Version 2.0 (the "License");
     you may not use this file except in compliance with the License.
     You may obtain a copy of the License at

          http://www.apache.org/licenses/LICENSE-2.0

     Unless required by applicable law or agreed to in writing, software
     distributed under the License is distributed on an "AS IS" BASIS,
     WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
     See the License for the specific language governing permissions and
     limitations under the License.
-->

# Rules for changes to FundamentalOS

They hold for every repository that comes from AOSP or LineageOS.

## Resources

A resource that we add goes into a file of our own in the same directory, `fundamental_*.xml`, and
not into the file of AOSP: `res/values/fundamental_strings.xml`, `fundamental_config.xml`,
`fundamental_bools.xml`, `fundamental_dimens.xml`, `fundamental_styles.xml`,
`fundamental_symbols.xml` for `java-symbol`, and so on.

- This is for all kinds (strings, bools, integers, dimensions, colors, styles, arrays, …) and for
  translations: `res/values-zh-rCN/fundamental_strings.xml`.
- An overlay puts the value of one of our resources into a file with such a name, too.
- To change the value of a resource that AOSP already has, change it where it is.

That way a merge of a new AOSP release has fewer conflicts, and it is easy to see what is ours.

`vendor/fundamental/common/tools/check-resources.py`, run at the top of the source tree, lists the
commits that break this.
