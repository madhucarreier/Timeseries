import pandas as pd
import numpy as np
class Univariate():
    
   
    def Descriptive(self, dataset):
        quan = []
        qual = []
        for columnName in dataset.columns:
            if dataset[columnName].dtype == 'O':
                qual.append(columnName)
            else:
                quan.append(columnName)
        return quan, qual
        
    def segreQuanQual(self, dataset):
        # Separates numeric (quantitative) columns and text (qualitative) columns
        quantative = []                                              # list for numeric columns
        qualtative = []                                              # list for text columns
        for i in dataset.columns:                                    # go through every column
            if pd.api.types.is_numeric_dtype(dataset[i]):            # numeric column?
                quantative.append(i)                                 # add to numeric list
            else:
                qualtative.append(i)                                 # otherwise add to text list
        print("The Quantitative Data:", quantative)                  # show numeric columns
        print("The Qualtitative Data", qualtative)                   # show text columns
        return quantative, qualtative                                # return both lists

    def descriptive_Analysis(self, dataset, quantative):
        # Builds one table with count, mean, median, mode, quartiles, IQR and outlier limits for each numeric column
        des_data = pd.DataFrame(index=["Null_count", "NonNull_count", "Total_Count", "Mean", "Median", "Mode", "Std", "Min",
                                       "Q1:25%", "Q2:50%", "Q3:75%", "Q4:100%", "IQR", "1.5Rule", "Lesser", "Greater"],
                                columns=quantative, dtype=float)     # empty table: rows = statistics, columns = features
        for i in quantative:                                         # for each numeric column
            desc = dataset[i].describe()                             # pandas summary (count, mean, std, min, quartiles, max)
            des_data.loc["Null_count", i] = dataset[i].isnull().sum()    # how many missing values
            des_data.loc["NonNull_count", i] = dataset[i].count()        # how many non-missing values
            des_data.loc["Total_Count", i] = len(dataset[i])             # total rows
            des_data.loc["Mean", i] = dataset[i].mean()                  # average
            des_data.loc["Median", i] = dataset[i].median()              # middle value
            des_data.loc["Mode", i] = dataset[i].mode()[0]               # most frequent value
            des_data.loc["Std", i] = desc["std"]                         # standard deviation (spread)
            des_data.loc["Min", i] = desc["min"]                         # minimum
            des_data.loc["Q1:25%", i] = desc["25%"]                      # 25th percentile
            des_data.loc["Q2:50%", i] = desc["50%"]                      # 50th percentile (= median)
            des_data.loc["Q3:75%", i] = desc["75%"]                      # 75th percentile
            des_data.loc["Q4:100%", i] = desc["max"]                     # maximum
            des_data.loc["IQR", i] = des_data.loc["Q3:75%", i] - des_data.loc["Q1:25%", i]   # inter-quartile range
            des_data.loc["1.5Rule", i] = 1.5 * des_data.loc["IQR", i]                        # 1.5 x IQR
            des_data.loc["Lesser", i] = des_data.loc["Q1:25%", i] - des_data.loc["1.5Rule", i]   # lower outlier limit
            des_data.loc["Greater", i] = des_data.loc["Q3:75%", i] + des_data.loc["1.5Rule", i]  # upper outlier limit
        return des_data    

    def freqTable(colunName,dataset):
        freqTable=pd.DataFrame(columns=["Unique_Values","Frequency","Relative Frequency","Cusum"])
        freqTable["Unique_Values"]=dataset[columnName].value_counts().index
        freqTable["Frequency"]=dataset[columnName].value_counts().values
        freqTable["Relative Frequency"]=(freqTable["Frequency"]/103)
        freqTable["Cusum"]=freqTable["Relative Frequency"].cumsum()
        return freqTable

    def NewUnivariate(dataset,quan):
        descriptive = pd.DataFrame(
            index=[
                "Mean", "Median", "Mode", "Q1:25%", "Q2:50%", "Q3:75%", "99%", "Q4:100%",
                "IQR", "1.5rule", "Lesser", "Greater", "min", "max"
            ],
            columns=quan
        )
        for columnName in quan:
            descriptive.loc["Mean", columnName] = dataset[columnName].mean()
            descriptive.loc["Median", columnName] = dataset[columnName].median()
            descriptive.loc["Mode", columnName] = dataset[columnName].mode()[0]
            descriptive.loc["Q1:25%", columnName] = dataset.describe().loc["25%", columnName]
            descriptive.loc["Q2:50%", columnName] = dataset.describe().loc["50%", columnName]
            descriptive.loc["Q3:75%", columnName] = dataset.describe().loc["75%", columnName]
            descriptive.loc["99%", columnName] = np.percentile(dataset[columnName].dropna(), 99)
            descriptive.loc["Q4:100%", columnName] = dataset.describe().loc["max", columnName]
            descriptive.loc["IQR", columnName] = descriptive.loc["Q3:75%", columnName] - descriptive.loc["Q1:25%", columnName]
            descriptive.loc["1.5rule", columnName] = 1.5 * descriptive.loc["IQR", columnName]
            descriptive.loc["Lesser", columnName] = descriptive.loc["Q1:25%", columnName] - descriptive.loc["1.5rule", columnName]
            descriptive.loc["Greater", columnName] = descriptive.loc["Q3:75%", columnName] + descriptive.loc["1.5rule", columnName]
            descriptive.loc["min", columnName] = dataset.describe().loc["min", columnName]
            descriptive.loc["max", columnName] = dataset.describe().loc["max", columnName]
        return descriptive
        def NewUnivariate(dataset,quan):
            descriptive=pd.DataFrame(index=["Mean","Median","Mode","Q1:25%","Q2:50%",
                                       "Q3:75%","99%","Q4:100%","IQR","1.5rule","Lesser","Greater","min","max"],columns=quan)
            for columnName in quan:
                descriptive[columnName]["Mean"]=dataset[columnName].mean()
                descriptive[columnName]["Median"]=dataset[columnName].median()
                descriptive[columnName]["Mode"]=dataset[columnName].mode()[0]
                descriptive[columnName]["Q1:25%"]=dataset.describe()[columnName]["25%"]
                descriptive[columnName]["Q2:50%"]=dataset.describe()[columnName]["50%"]
                descriptive[columnName]["Q3:75%"]=dataset.describe()[columnName]["75%"]
                descriptive[columnName]["99%"]=np.percentile(dataset[columnName],99)
                descriptive[columnName]["Q4:100%"]=dataset.describe()[columnName]["max"]
                descriptive[columnName]["IQR"]=descriptive[columnName]["Q3:75%"]-descriptive[columnName]["Q1:25%"]
                descriptive[columnName]["1.5rule"]=1.5*descriptive[columnName]["IQR"]
                descriptive[columnName]["Lesser"]=descriptive[columnName]["Q1:25%"]-descriptive[columnName]["1.5rule"]
                descriptive[columnName]["Greater"]=descriptive[columnName]["Q3:75%"]+descriptive[columnName]["1.5rule"]
                descriptive[columnName]["min"]=dataset[columnName].min()
                descriptive[columnName]["max"]=dataset[columnName].max()
                
                
        return descriptive

    def NewfreqTable(columnName, dataset):
        df_freq = pd.DataFrame()
        counts = dataset[columnName].value_counts()
        df_freq["Unique_values"] = dataset[columnName].value_counts().index
        df_freq["Frequency"] = dataset[columnName].value_counts().values
        df_freq["Relative_frequency"] = df_freq["Frequency"] / df_freq["Frequency"].sum()
        df_freq["Cumsum"] = df_freq["Relative_frequency"].cumsum()
        return df_freq

    def quanQual(dataset):
      quan = []
      qual = []
      for columnName in dataset.columns:
        if dataset[columnName].dtype == 'O':  # Object (string/categorical)
          qual.append(columnName)
        else:  # Numeric (int/float)
          quan.append(columnName)
      return quan, qual
        
    def freqTable(colunName,dataset):
        
            freqTable=pd.DataFrame(columns=["Unique_Values","Frequency","Relative Frequency","Cusum"])
            freqTable["Unique_Values"]=dataset[columnName].value_counts().index
            freqTable["Frequency"]=dataset[columnName].value_counts().values
            freqTable["Relative Frequency"]=(freqTable["Frequency"]/103)
            freqTable["Cusum"]=freqTable["Relative Frequency"].cumsum()
            return freqTable