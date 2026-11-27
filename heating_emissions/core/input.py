from datetime import datetime
from typing import Annotated, Optional

from climatoology.base.i18n import N_
from pydantic import BaseModel, Field
from pydantic.json_schema import SkipJsonSchema

from heating_emissions.core.settings import FeatureFlags

feature_flags = FeatureFlags()


class ComputeInput(BaseModel):
    include_direct_emissions: Annotated[
        Optional[bool],
        Field(
            title=N_('Include direct emission estimates'),
            description=N_(
                'By default, the tool estimates life cycle emissions (including upstream and downstream '
                'emissions in the life cycle of the fuels). Select if you additionally want estimates of '
                'scope 1 carbon dioxide emitted directly from buildings.'
            ),
            default=False,
            json_schema_extra={'x-mark-important': True},
        ),
    ]
    temporal_emission_year: Annotated[
        Optional[int],
        Field(
            title=N_('Temporal Downscaling'),
            description=N_(
                'Specify the year to be used for temporal flexible simulation of heating emissions. '
                'If `None` (the default) then do not apply temporal downscaling. '
                'The emissions are calculated based on '
                'simulated heating demand profiles derived from ERA5 weather data. '
                'Warning: The download of the ERA5 weather data may take a long time. '
            ),
            ge=2017,
            le=datetime.now().year - 1,
            examples=[2022],
            default=None,
            json_schema_extra={'x-mark-important': True},
        ),
        None if feature_flags.temporal_downscaling else SkipJsonSchema(),
    ]
