"""OCI 额度/账单只读接入骨架。复用 ~/.oci/config 低权 profile。"""
def quota_summary(profile="DEFAULT"):
    """返回 A1/E2/启动盘/本月费用。未装 oci SDK 或未配置时返回占位结构。"""
    try:
        import oci  # noqa
    except ImportError:
        return {"profile":profile,"status":"oci_sdk_missing","a1_cores":None,"e2_count":None,"boot_gb":None,"month_cost":None}
    return {"profile":profile,"status":"not_configured","a1_cores":None,"e2_count":None,"boot_gb":None,"month_cost":None}
