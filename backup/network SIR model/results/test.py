import pandas as pd
import numpy as np
from scipy.integrate import odeint

#----------初期のλ_0のデータ取得
file_path_la = '/home/karita/shibata_karita/2025/SIR model/lambda_0/19851001_19860630_monthly_sample(4)initial_lambda_0.csv' 
results = pd.read_csv(file_path_la, index_col=0)  # 最初の列をインデックスに設定

# 結果を表示
print(results)