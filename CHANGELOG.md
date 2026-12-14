# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project mostly adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/compare/3.1.1...main)

### Changed

- Reduce AOI size limit to 1000 km² ([#93](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/93))
- Update Climatoology to 7.6.0 to prevent warning about s3 user agent

### Fixed

- Fix some bugs based on feedback from Lemonade test ([#97](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/97)), ([#98](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/98)), ([#99](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/99))

## [3.1.1](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/3.1.1) - 2026-10-21

### Added

- Distinct reference German average values for the histograms life-cycle and direct emission factors and emissions per capita ([#89](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/89))

## [3.1.0](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/3.1.0) - 2026-10-20

### Added

- Histogram of average living space per person

### Changed

- Made direct emission estimates an optional result
- Fixed how ties are displayed in dominant building age and energy source maps
- Change color of "Wood" dominant energy carrier to lighter color
- Switch colormap in emission maps to `viridis` and add anchor points to legend ([#83](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/83))

- Update Climatoology to 7.4.1
- reduced size of docker image by using python-slim, multi-stage build, and including only the required files
- Update CI and dockerfile to simplify and correct poetry installing location

## [3.0.0](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/3.0.0) - 2026-09-08

### Added

- Total life cycle emission
  artifacts ([#31](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/31))
- stand-alone mode to run the plugin without the need of the CA platform.
- Add future roadmap & explain temporal downscaling is not available in the current version of the plugin in the README ([#63](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/63))
- Clarify the data year '2022' & add scope 1 & life-cycle in purpose.md ([#63](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/63))
- Add how this plugin relates to climate action in purpose.md ([#76](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/76))
- Add cdsapi_client authentication check ([#78](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/78))
- Translation to German ([#65](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/65))
- Add AOI constraints to avoid errors ([#85](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/85))

### Changed

- Disable temporal downscaling in the demo computation ([#72](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/72))
- Use geojson in projected CRS for check if AOI is in Germany ([#57](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/57))
- Simplify runtime_limit, define it in get_era5_data_4_energy_estimation ([#70](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/70))
- Set retry time for cdsapi_client to 60 sec, set max number of tries to 20 ([#78](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/78))
- Update Climatoology to 7.4.0

### Fixed

- Fixed bug of temporal downscaling computation which is broken by added life cycle emission
  estimation ([#66](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/work_items/66))
- Fixed bug of temporal downscaling computation when request area is smaller than ERA5 grid size

## [2.0.1](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/2.0.1) - 2026-02-12

- Updated the plugin to use the climatoology version 7.0.3

### Fixed

- Added a 2km buffer to Germany boundary for AOI within checking, avoiding "Germany is outside Germany"
  error ([#36](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/36))

### Removed

- All the shenanigans around accessing a private climatoology repository because that is now public

## [2.0.0](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/2.0.0) - 2025-11-19

### Fixed

- rename results' index from 'raster_id_100m' to 'index' to support the grid value visualization in
  dashboard ([41](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/41)

### Changed

- Introduced artifact tags ([40](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/40))
- Changed the database connection to read tables from the `census_de`
  schema ([#32](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/32))
- Ignore total_buildings column from census when computing emission factors and heating
  consumption ([#39](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/39))
- Changed colormap of construction year and energy carrier artifacts to
  coolwarm_r ([#48](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/48))
- Changed default waiting time for downloading era5 data to 120
  minutes ([#51](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/51))

### Added

- Maps of dominant building ages and energy
  carriers ([28](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/28))
- Tests for gridded artifact functions, several functions in utils, and
  get_clipped_census_grid ([24](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/24), [38](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/38))
- Paragraph on uncertainty sources to methodology
  description ([#44](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/44))
- Temporal flexible emission simulation: Provide yearly emission maps with daily emission line chart (Deactivated in
  production due to long runtime) ([#6](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/6))
- Line with mean emission factor in emission factor
  histogram ([#45](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/45))
- Description of 'estimated' information in plugin purpose and layer's
  description([#49](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/49))
- Highlight Scope 1 emissions and its effect of emissions associated with district heating, and Description of Scope 1,
  2, and 3 emissions in
  methodology ([#50](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/50))

## [1.1.1](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/1.1.1) - 2025-06-04

### Fixed

- use a `NullPool` connection with our database engine to avoid intermittent database connection failures

### Changed

- Updated climatoology to 6.4.2

### Added

- Information about emission factors and their source to the
  methodology ([29](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/29))

## [1.1.0](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/1.1.0) - 2025-06-03

### Changed

- Mapped emissions are now in vector (geoJSON) format, allowing better display and downloading of actual emissions
  data ([18](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/18))
- Expanded methodology with more context for non-technical
  users ([19](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/19))
- Simplified legend annotation to avoid capitalization
  typos ([15](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/15))
- Capped maximum values for color maps of per capita and absolute
  emissions ([25](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/25))

### Added

- Gridded maps of emission drivers: emission factor, energy consumption, and living space per
  capita ([26](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/26))
- Reference lines for histograms of per capita emissions and energy
  consumption ([10](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/10))
- Safety check and error message for AOIs without residential buildings

- Test for check_aoi() to see if it correctly catches AOIs outside of
  Germany ([16](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/issues/16))

## [1.0.1](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/1.0.1) - 2025-05-14

### Changed

- New icon matching style of other assessment tools in the Climate Action Navigator

## [1.0.0](https://gitlab.heigit.org/climate-action/plugins/heating-emissions/-/releases/1.0.0)

### Added

- Absolute Heating Emissions Artifact
- Per Capita Heating Emissions Artifact
- Histograms of:
    - per capita CO2 emissions
    - energy consumption
    - emission factors
