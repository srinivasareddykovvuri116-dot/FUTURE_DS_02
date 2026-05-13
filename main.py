import pandas as pd
import matplotlib.pyplot as pl
import seaborn as sb

df = pd.read_csv("data\WA_Fn-UseC_-Telco-Customer-Churn.csv")

print(df.head())

print("\nDataset Information:\n")
print(df.info())

print("\nMissing Values:\n")
print(df.isnull().sum())

print("\nChurn Count:\n")
print(df["Churn"].value_counts())



#convert total charges to numeric
df["TotalCharges"]=pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print(df.dtypes)

#check missing values again
print(df.isnull().sum())


#remove missing values
df.dropna(inplace=True)

#check missing values again
print(df.isnull().sum())

#churn count visualization (graph)
sb.countplot(x="Churn",data=df)

pl.title("Customer Chrun COunt")
pl.xlabel("Churn")
pl.ylabel("Customer Count")
pl.tight_layout()
pl.savefig("images/churn_count.png")
pl.show()

#churn percentage
churn_percentage = ( df["Churn"] .value_counts(normalize=True) * 100 )
print("\nChurn percentage:\n")
print(churn_percentage)

#contact wise churn analysis
contract_churn = pd.crosstab(df["Contract"],df["Churn"])

print("\nContract Wise Churn:\n")
print(contract_churn)

#contract churn graph
contract_churn.plot( kind="bar", figsize=(10,6) )

pl.title("Contract-wise Churn Analysis")
pl.xlabel("Contract Type")
pl.ylabel("Customer Count")
pl.tight_layout()
pl.savefig("images/contract_churn.png")
pl.show()


#payment method churn analysis
payment_churn = pd.crosstab( df["PaymentMethod"], df["Churn"] )

print("\nPayment Method Churn:\n") 
print(payment_churn)

#payent method churn graph
payment_churn.plot(kind="bar",figsize=(12,6))

pl.title("Payment Method Churn Analysis")
pl.xlabel("Payment Method")
pl.ylabel("Customer Count")
pl.tight_layout()
pl.savefig("images/payment_method_churn.png")
pl.show()

#tenure vs churn analysis

pl.figure(figsize=(10,6))
sb.histplot( data=df, x="tenure", hue="Churn", multiple="stack", bins=30 )

pl.title("Tenure vs churn")
pl.xlabel("Tenure (Months)")
pl.ylabel("Customer Count")
pl.tight_layout()
pl.savefig("images/tenure_vs_churn.png")
pl.show()

#monthly charges vs churn
pl.figure(figsize=(10,6))

sb.boxplot( x="Churn", y="MonthlyCharges", data=df )

pl.title("Monthly Charges vs Churn")
pl.xlabel("Churn") 
pl.ylabel("Monthly Charges") 
pl.tight_layout() 
pl.savefig("images/monthly_charges_vs_churn.png") 
pl.show()

#senior citizen churn analysis

senior_churn = pd.crosstab( df["SeniorCitizen"], df["Churn"] )
print("\nSenior Citizen Churn:\n") 
print(senior_churn)

#senior churn graph
senior_churn.plot( kind="bar", figsize=(8,5) )
pl.title("Senior Citizen Churn Analysis") 
pl.xlabel("Senior Citizen") 
pl.ylabel("Customer Count") 
pl.tight_layout() 
pl.savefig("images/senior_citizen_churn.png") 
pl.show()

#internet service vs churn 
internet_churn = pd.crosstab(df["InternetService"],df["Churn"])

print("\nInternet Service Churn:\n")
print(internet_churn)

#internet service churn graph
internet_churn.plot( kind="bar", figsize=(10,6) )

pl.title("Internet Service vs Churn") 
pl.xlabel("Internet Service") 
pl.ylabel("Customer Count") 
pl.tight_layout() 
pl.savefig("images/internet_service_churn.png") 
pl.show()

#corelation heatmap
pl.figure(figsize=(10,6)) 
sb.heatmap( df.select_dtypes(include='number').corr(), annot=True, cmap="coolwarm" )

pl.title("Correlation Heatmap") 
pl.tight_layout() 
pl.savefig("images/correlation_heatmap.png") 
pl.show()


































