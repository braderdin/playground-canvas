# dagster — asset job op schedule sensor Definitions python

- Category: Workflow_SelfHost_Backup
- Library ID: /websites/dagster_io
- Source: Context7 MCP

### Asset sensor with custom RunRequest configuration

Source: https://dagster.io/docs/guides/automate/asset-sensors

Defines assets, a job, and an asset sensor that triggers the job with custom configuration based on materialization metadata. The sensor checks for a specific metadata property and passes it as a parameter to the job's op.

```python
import dagster as dg


class MyConfig(dg.Config):
    param1: str


@dg.asset
def daily_sales_data(context: dg.AssetExecutionContext):
    context.log.info("Asset to watch")
    # Materialization metadata
    yield dg.MaterializeResult(metadata={"specific_property": "value"})


@dg.asset
def weekly_report(context: dg.AssetExecutionContext, config: MyConfig):
    context.log.info(f"Running weekly report with param1: {config.param1}")


my_job = dg.define_asset_job(
    "my_job",
    [weekly_report],
    config=dg.RunConfig(ops={"weekly_report": MyConfig(param1="value")}),
)


@dg.asset_sensor(asset_key=dg.AssetKey("daily_sales_data"), job=my_job)
def daily_sales_data_sensor(context: dg.SensorEvaluationContext, asset_event):
    materialization: dg.AssetMaterialization = (
        asset_event.dagster_event.event_specific_data.materialization
    )

    # Custom logic that checks if the asset metadata has a specific property
    if "specific_property" in materialization.metadata:
        yield dg.RunRequest(
            run_key=context.cursor,
            run_config=dg.RunConfig(
                ops={
                    "weekly_report": MyConfig(
                        param1=str(materialization.metadata.get("specific_property"))
                    )
                }
            ),
        )
```

--------------------------------

### Create a Definitions object with assets, schedules, sensors, jobs, resources, and asset checks

Source: https://dagster.io/docs/api/dagster/definitions

Constructs a Definitions instance that bundles assets, schedules, sensors, jobs, resources, and asset checks for Dagster tools to load. Resources are bound to assets automatically; assets with pre-bound resources override the dictionary.

```python
Definitions(
    assets=[asset_one, asset_two],
    schedules=[a_schedule],
    sensors=[a_sensor],
    jobs=[a_job],
    resources={
        "a_resource": some_resource,
    },
    asset_checks=[asset_one_check_one]
)
```

--------------------------------

### Definitions

Source: https://dagster.io/docs/api/dagster/definitions

A set of definitions explicitly available and loadable by Dagster tools. It is used to group assets, schedules, sensors, jobs, resources, and other definitions for loading by Dagster tools.

```APIDOC
## Definitions

### Description
A set of definitions explicitly available and loadable by Dagster tools. It is used to group assets, schedules, sensors, jobs, resources, and other definitions for loading by Dagster tools.

### Parameters
- **assets** (Optional[Iterable[Union[AssetsDefinition, SourceAsset, CacheableAssetsDefinition]]]) - Optional - A list of assets. Assets can be created by annotating a function with `@asset` or `@observable_source_asset`. Or they can by directly instantiating `AssetsDefinition`, `SourceAsset`, or `CacheableAssetsDefinition`.
- **asset_checks** (Optional[Iterable[AssetChecksDefinition]]) - Optional - A list of asset checks.
- **schedules** (Optional[Iterable[Union[ScheduleDefinition, UnresolvedPartitionedAssetScheduleDefinition]]]) - Optional - List of schedules.
- **sensors** (Optional[Iterable[SensorDefinition]]) - Optional - List of sensors, typically created with `@sensor`.
- **jobs** (Optional[Iterable[Union[JobDefinition, UnresolvedAssetJobDefinition]]]) - Optional - List of jobs. Typically created with `define_asset_job` or with `@job` for jobs defined in terms of ops directly. Jobs created with `@job` must already have resources bound at job creation time. They do not respect the resources argument here.
- **resources** (Optional[Mapping[str, Any]]) - Optional - Dictionary of resources to bind to assets. The resources dictionary takes raw Python objects, not just instances of `ResourceDefinition`. If that raw object inherits from `IOManager`, it gets coerced to an `IOManagerDefinition`. Any other object is coerced to a `ResourceDefinition`. These resources will be automatically bound to any assets passed to this Definitions instance using `with_resources`. Assets passed to Definitions with resources already bound using `with_resources` will override this dictionary.
- **executor** (Optional[Union[ExecutorDefinition, Executor]]) - Optional - Default executor for jobs. Individual jobs can override this and define their own executors by setting the executor on `@job` or `define_asset_job` explicitly. This executor will also be used for materializing assets directly outside of the context of jobs. If an `Executor` is passed, it is coerced into an `ExecutorDefinition`.
- **loggers** (Optional[Mapping[str, LoggerDefinition]]) - Optional - Default loggers for jobs. Individual jobs can define their own loggers by setting them explictly.
- **metadata** (Optional[MetadataMapping]) - Optional - Arbitrary metadata for the Definitions. Not displayed in the UI but accessible on the Definitions instance at runtime.
- **component_tree** (Optional[ComponentTree]) - Optional - Information about the Components that were used to construct part of this Definitions object.

### Example
```python
Definitions(
    assets=[asset_one, asset_two],
    schedules=[a_schedule],
    sensors=[a_sensor],
    jobs=[a_job],
    resources={
        "a_resource": some_resource,
    },
    asset_checks=[asset_one_check_one]
)
```
```

--------------------------------

### Create schedule from partitioned job with build_schedule_from_partitioned_job

Source: https://dagster.io/docs/api/dagster/schedules-sensors

Creates a schedule from a job targeting time-window or statically partitioned assets. The schedule fires at the cadence of the time partitioning. Includes examples for asset jobs and non-asset jobs.

```python
######################################
# Job that targets partitioned assets
######################################

from dagster import (
    DailyPartitionsDefinition,
    asset,
    build_schedule_from_partitioned_job,
    define_asset_job,
    Definitions,
)

@asset(partitions_def=DailyPartitionsDefinition(start_date="2020-01-01"))
def asset1():
    ...

asset1_job = define_asset_job("asset1_job", selection=[asset1])

# The created schedule will fire daily
asset1_job_schedule = build_schedule_from_partitioned_job(asset1_job)

Definitions(assets=[asset1], schedules=[asset1_job_schedule])

################
# Non-asset job
################

from dagster import DailyPartitionsDefinition, build_schedule_from_partitioned_job, jog


@job(partitions_def=DailyPartitionsDefinition(start_date="2020-01-01"))
def do_stuff_partitioned():
    ...

# The created schedule will fire daily
do_stuff_partitioned_schedule = build_schedule_from_partitioned_job(
    do_stuff_partitioned,
)

Definitions(schedules=[do_stuff_partitioned_schedule])
```

--------------------------------

### Asset sensor triggering a job on asset materialization

Source: https://dagster.io/docs/guides/automate/asset-sensors

Defines two assets and a job, then uses the @dg.asset_sensor decorator to trigger the job when the daily_sales_data asset is materialized. The example shows assets in the same code location but the pattern applies across code locations.

```python
import dagster as dg


@dg.asset
def daily_sales_data(context: dg.AssetExecutionContext):
    context.log.info("Asset to watch")


@dg.asset
def weekly_report(context: dg.AssetExecutionContext):
    context.log.info("Asset to trigger")


# Job that materializes the `weekly_report` asset
my_job = dg.define_asset_job("my_job", [weekly_report])


# Trigger `my_job` when the `daily_sales_data` asset is materialized
@dg.asset_sensor(asset_key=dg.AssetKey("daily_sales_data"), job=my_job)
def daily_sales_data_sensor():
    return dg.RunRequest()
```
