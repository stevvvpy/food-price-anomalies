import numpy as np

def CountXIPA(dataframe, Quartile, gamma=0.4, jumlah_tahun=3):
    '''
    Calculate the Quarterly Inflation Price Anomaly (QIPA) or Annual Inflation Price Anomaly (AIPA) indicator.

    Parameter:
    dataframe: pandas Dataframe dengan kolom Komoditas, Bulan, Tahun, dan CQGR (jika Quarterly) atau CAGR (jika tidak)
    Quarterly: True jika ingin QIPA, False jika ingin AIPA
    gamma: bobot, default 0.4
    jumlah_tahun: jumlah tahun terakhir yang dipakai, default 3

    Returns:
    df dengan kolom QIPA atau AIPA (float).
    '''
    df = dataframe.copy()
    if Quartile:
        periode = 'QIPA'
        CXGR = 'CQGR'
    else:
        periode = 'AIPA'
        CXGR = 'CAGR'
    df[periode] = np.nan

    # Filter yang komoditas sama
    for komoditas in df['Komoditas'].unique():
        df_filtered = df[df['Komoditas'] == komoditas]

        # Y = jumlah tahun pengamatan, y = urutan tahun (1..Y)
        tahun_urut = sorted(df_filtered['Tahun'].unique())[-jumlah_tahun:]  # Ambil jumlah_tahun terakhir
        Y = len(tahun_urut)
        y_index = {tahun: i + 1 for i, tahun in enumerate(tahun_urut)}

        # Filter yang bulan sama, lintas tahun
        for bulan in df_filtered['Bulan'].unique():
            df_bulan = df_filtered[(df_filtered['Bulan'] == bulan)
                                   & df_filtered['Tahun'].isin(tahun_urut)
                                   & df_filtered[CXGR].notna()]
            if df_bulan.empty:
                continue

            # w_y = (1 - gamma)^(Y - y)
            weight = df_bulan['Tahun'].map(lambda t: (1 - gamma) ** (Y - y_index[t])).values
            cxgr = df_bulan[CXGR].values

            # W_CXGR_t = sum(w_y * CXGR_yt) / sum(w_y)
            w_mean = np.sum(weight * cxgr) / np.sum(weight)

            # W_SCXGR_t = sqrt(sum(w_y * (CXGR_yt - W_CXGR_t)^2) / sum(w_y))
            w_std = np.sqrt(np.sum(weight * (cxgr - w_mean) ** 2) / np.sum(weight))

            for index, row in df_bulan.iterrows():
                # Std 0 (data cuma 1 tahun / semua sama) -> anomali tidak terdefinisi
                if w_std == 0:
                    xipa = np.nan
                else:
                    xipa = (row[CXGR] - w_mean) / w_std
                    xipa = np.round(xipa, 4)  # Membulatkan ke 4 desimal

                # Masukkan ke dataframe
                df.loc[index, periode] = xipa

    return df