def qc_decision(df):
    try:
        snr = float(df[df["Metric"] == "SNR"]["Value"].values[0])

        if snr > 10:
            return "PASS"
        else:
            return "FAIL"
    except:
        return "UNKNOWN"