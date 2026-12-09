"""Day 01 Starter: Declarative Dataclass Config Registry."""

from dataclasses import dataclass
from typing import List, Optional

import yaml

VALID_STREAM_SOURCES = {"kafka", "bronze"}
VALID_TIERS = {"tier1", "tier2", "tier3"}


@dataclass
class TableConfig:
    name: str
    source_database: str
    source_schema: str
    topic_prefix: str
    primary_key: List[str]
    stream_source: str = "kafka"
    tier: str = "tier2"
    enabled: bool = True
    partition_column: Optional[str] = None

    def __post_init__(self) -> None:
        # TODO: Validate primary_key (non-empty), stream_source, and tier.
        # Raise ValueError with a descriptive message on invalid input.
        if not self.primary_key:
            raise ValueError(f"Table '{self.name}' must have a primary_key.")

        self.stream_source = self.stream_source.lower()
        if self.stream_source not in VALID_STREAM_SOURCES:
            raise ValueError(f"Table '{self.name}' must have a valid stream_source.")

        self.tier = self.tier.lower()
        if self.tier not in VALID_TIERS:
            raise ValueError(f"Table '{self.name}' must have a valid tier.")

    @property
    def kafka_topic(self) -> str:
        # TODO: Return "{topic_prefix}.{source_database}.{source_schema}.{name}"
        return f"{self.topic_prefix}.{self.source_database}.{self.source_schema}.{self.name}"

    @property
    def bronze_path(self) -> str:
        # TODO: Return "s3a://bronze/{db}/{schema}/{name}" in lowercase
        return f"s3a://bronze/{self.source_database.lower()}/{self.source_schema.lower()}/{self.name.lower()}"

    @property
    def silver_path(self) -> str:
        # TODO: Return "s3a://silver/{db}/{schema}/{name}" in lowercase
        return f"s3a://silver/{self.source_database.lower()}/{self.source_schema.lower()}/{self.name.lower()}"


def load_table_registry(
    yaml_content: str,
    tier_filter: Optional[List[str]] = None,
) -> List[TableConfig]:
    """Parse YAML pipeline config into validated, enabled TableConfig instances."""
    # TODO:
    # 1. Parse yaml_content using yaml.safe_load
    # 2. Read defaults (topic_prefix) and tables list
    # 3. Filter out tables where enabled is False
    # 4. Construct TableConfig for each enabled table
    # 5. If tier_filter is provided, filter case-insensitively by tier
    raw = yaml.safe_load(yaml_content) or {}
    default_topic_prefix = raw.get("topic_prefix", "")
    tables = raw.get("tables", [])
    # config = [TableConfig(**table, topic_prefix=default_topic_prefix) for table in tables]
    configs: List[TableConfig] = []
    for table in tables:
        if not table.get("enabled", True):
            continue
        cfg = TableConfig(
            name=table["name"],
            source_database=table["source_database"],
            source_schema=table["source_schema"],
            topic_prefix=table.get("topic_prefix", default_topic_prefix),
            primary_key=table["primary_key"],
            stream_source=table.get("stream_source", "kafka"),
            tier=table.get("tier", "tier2"),
            enabled=table.get("enabled", True),
            partition_column=table.get("partition_column"),
        )
        configs.append(cfg)

    if tier_filter is not None:
        allowed_tiers = {t.lower() for t in tier_filter}
        configs = [cfg for cfg in configs if cfg.tier in allowed_tiers]

    return configs
