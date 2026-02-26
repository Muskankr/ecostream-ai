def detect_anomaly(data):
    return data.select(
        data.time,
        data.temperature,
        data.humidity,
        data.air_quality,
        temp_alert=data.temperature > 45,
        pollution_alert=data.air_quality < 60
    )