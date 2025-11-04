from fpgrowth_py import fpgrowth
import pandas as pd
import os
from mlxtend.frequent_patterns import fpgrowth, association_rules
from mlxtend.preprocessing import TransactionEncoder
import pickle
from pathlib import Path
import argparse

# --- CLI arguments ---
parser = argparse.ArgumentParser(description="Run FP-Growth with configurable thresholds.")
parser.add_argument("--min_support", type=float, default=0.1, help="Minimum support threshold (default: 0.1).")
parser.add_argument("--min_confidence", type=float, default=0.1, help="Minimum confidence threshold (default: 0.1).")
args = parser.parse_args()


dataPath = os.getenv("DATASET_PATH")
modelPath = os.getenv("MODEL_PATH")

print("Loading dataset from:", dataPath)
df = pd.read_csv(dataPath)
df = df[['pid', 'track_name']]

df_tracksByPlaylist = df.groupby('pid')['track_name'].agg(set).reset_index()
tracksByPlaylist = df_tracksByPlaylist['track_name'].to_list()

# freqItemSet, rules = fpgrowth(tracksByPlaylist[:50], minSupRatio=0.1, minConf=0.5)

te = TransactionEncoder()
te_ary = te.fit(tracksByPlaylist).transform(tracksByPlaylist)
df = pd.DataFrame(te_ary, columns=te.columns_)

freqItemSet = fpgrowth(df, min_support=args.min_support, use_colnames=True)
rules = association_rules(freqItemSet, metric="confidence", min_threshold=args.min_confidence)

folderPath = os.path.dirname(modelPath)
Path(folderPath).mkdir(parents=True, exist_ok=True)
pickle.dump(rules, open(modelPath, 'wb'))