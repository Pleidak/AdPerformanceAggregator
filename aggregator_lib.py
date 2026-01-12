# aggregator_lib.py
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, getcontext
from typing import Dict, Optional, Tuple

# increase decimal precision moderately for accumulation safety
getcontext().prec = 12

@dataclass
class CampaignStats:
    impressions: int = 0
    clicks: int = 0
    spend: Decimal = Decimal('0.0')
    conversions: int = 0

    def update(self, impressions: int, clicks: int, spend: Decimal, conversions: int) -> None:
        self.impressions += impressions
        self.clicks += clicks
        self.spend += spend
        self.conversions += conversions

    def ctr(self) -> Optional[Decimal]:
        if self.impressions == 0:
            return None
        # Return Decimal for consistent formatting later
        return Decimal(self.clicks) / Decimal(self.impressions)

    def cpa(self) -> Optional[Decimal]:
        if self.conversions == 0:
            return None
        return self.spend / Decimal(self.conversions)

def parse_int(value: str, default: int = 0) -> int:
    try:
        return int(value)
    except Exception:
        return default

def parse_decimal(value: str, default: Decimal = Decimal('0.0')) -> Decimal:
    try:
        # strip commas
        v = value.strip().replace(',', '')
        return Decimal(v)
    except (InvalidOperation, AttributeError):
        return default

def aggregate_from_csv_rows(rows) -> Dict[str, CampaignStats]:
    """
    rows: an iterable of lists/tuples representing csv rows:
      [campaign_id, date, impressions, clicks, spend, conversions]
    Returns dict campaign_id -> CampaignStats
    """
    agg: Dict[str, CampaignStats] = {}
    for row in rows:
        if not row or len(row) < 6:
            # skip malformed rows
            continue
        campaign_id = row[0].strip()
        if campaign_id == '' or campaign_id.lower() == 'campaign_id':
            # skip header or empty id
            continue
        impressions = parse_int(row[2], 0)
        clicks = parse_int(row[3], 0)
        spend = parse_decimal(row[4], Decimal('0.0'))
        conversions = parse_int(row[5], 0)
        if campaign_id not in agg:
            agg[campaign_id] = CampaignStats()
        agg[campaign_id].update(impressions, clicks, spend, conversions)
    return agg

def compute_metrics(agg: Dict[str, CampaignStats]):
    """
    Returns a list of tuples:
    (campaign_id, impressions, clicks, spend (Decimal), conversions, ctr (Decimal|None), cpa (Decimal|None))
    """
    out = []
    for cid, stats in agg.items():
        out.append((
            cid,
            stats.impressions,
            stats.clicks,
            stats.spend,
            stats.conversions,
            stats.ctr(),
            stats.cpa()
        ))
    return out
