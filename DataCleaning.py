import pandas as pd
import numpy as np

#create a full features matrix
X_full=[]
for i in range(20):
    year=2000+i
    filename=str(year)+"_combine.csv"
    X_full.append(pd.read_csv(filename))

#2000-2015

y_wr=[]
y_rb=[]

#remove all undrafted players from features
for i in range(16):
    year=2000+i
    filename_wr=str(year)+"_wrstats.csv"
    wr_stats=pd.read_csv(filename_wr)
    wr=wr_stats["Yds▼"]
    wr_names=wr_stats["Player"]
    filename_rb=str(year)+"_rushingstats.csv"
    rb_stats=pd.read_csv(filename_rb)
    rb=rb_stats["Yds"]
    rb_names=rb_stats["Player"]
    X_full_i=X_full[i]
    drafted=X_full_i["Drafted (tm/rnd/yr)"]

    rows_undrafted=[]
    for j in range(X_full[i].shape[0]):
        if not isinstance(drafted[j],str):
            rows_undrafted.append(j)
    X_add=X_full[i].drop(rows_undrafted,axis=0)
    rows_remove_wr=[]
    rows_remove_rb=[]
    position=X_add["Pos"].values
    playername=X_add["Player"].values
    drafted=X_add["Drafted (tm/rnd/yr)"].values
    X_add=np.array(X_add,dtype=str)
    for j in range(X_add.shape[0]):
        check=0
        if not position[j]=="RB" and not position[j]=="WR":
            rows_remove_wr.append(j)
            rows_remove_rb.append(j)
        elif position[j]=="WR":
            rows_remove_rb.append(j)
            counterslash=0
            index1=0
            counter=0
            while counterslash<2:
                if drafted[j][index1]=="/":
                    counterslash+=1
                index1+=1
                
            index1+=1
            index2=index1
            while counter==0:
                if drafted[j][index2]=="p":
                    counter=1
                else:
                    index2+=1
                
            index2=index2-3
            draftposition=drafted[j][index1:index2]
            X_add[j,12]=draftposition
            for counter in range(len(wr_names)):
                if wr_names[counter]==playername[j]:
                    y_wr.append(wr[counter])
                    check=1
                    break
            if check==0:
                y_wr.append("nan")
            
        else:
            rows_remove_wr.append(j)
            counterslash=0
            index1=0
            counter=0
            while counterslash<2:
                if drafted[j][index1]=="/":
                    counterslash+=1
                index1+=1
            index1+=1
            index2=index1
            while counter==0:
                if drafted[j][index2]=="p":
                    counter=1
                else:
                    index2+=1
            index2=index2-3
            draftposition=drafted[j][index1:index2]
            X_add[j,12]=draftposition
            for counter in range(len(rb_names)):
                if rb_names[counter]==playername[j]:
                    y_rb.append(rb[counter])
                    check=1
                    break
            if check==0:
                y_rb.append("nan")
    #remove columns you dont need ADD CODE
    columns_remove=[1,3,13]
    X_add=pd.DataFrame(X_add)
    X_add=X_add.drop(columns_remove,axis=1)
    X_add_wr=X_add.drop(rows_remove_wr,axis=0)
    X_add_rb=X_add.drop(index=rows_remove_rb,axis=0)

    if i==0:
        X_wr=X_add_wr
        X_rb=X_add_rb
    else:
        X_wr=np.concatenate((X_wr,X_add_wr),axis=0)
        X_rb=np.concatenate((X_rb,X_add_rb),axis=0)

X_wr=np.array(X_wr,dtype=str)
X_rb=np.array(X_rb,dtype=str)
np.savetxt('X_wr_train.csv', X_wr,fmt="%s", delimiter=",")
np.savetxt('X_rb_train.csv', X_rb,fmt="%s", delimiter=",")

y_wr=np.array(y_wr,dtype=str)
y_rb=np.array(y_rb,dtype=str)
np.savetxt('y_wr_train.csv', y_wr,fmt="%s", delimiter=",")
np.savetxt('y_rb_train.csv', y_rb,fmt="%s", delimiter=",")

#2016-2019

y_wr=[]
y_rb=[]
#remove all undrafted players from features
for i in range(16,20):
    year=2000+i
    filename_wr=str(year)+"_wrstats.csv"
    wr_stats=pd.read_csv(filename_wr)
    wr=wr_stats["Yds▼"]
    wr_names=wr_stats["Player"]
    filename_rb=str(year)+"_rushingstats.csv"
    rb_stats=pd.read_csv(filename_rb)
    rb=rb_stats["Yds"]
    rb_names=rb_stats["Player"]
    X_full_i=X_full[i]
    drafted=X_full_i["Drafted (tm/rnd/yr)"]

    rows_undrafted=[]
    for j in range(X_full[i].shape[0]):
        if not isinstance(drafted[j],str):
            rows_undrafted.append(j)
    X_add=X_full[i].drop(rows_undrafted,axis=0)
    rows_remove_wr=[]
    rows_remove_rb=[]
    position=X_add["Pos"].values
    playername=X_add["Player"].values
    drafted=X_add["Drafted (tm/rnd/yr)"].values
    X_add=np.array(X_add,dtype=str)
    for j in range(X_add.shape[0]):
        check=0
        if not position[j]=="RB" and not position[j]=="WR":
            rows_remove_wr.append(j)
            rows_remove_rb.append(j)
        elif position[j]=="WR":
            rows_remove_rb.append(j)
            counterslash=0
            index1=0
            counter=0
            while counterslash<2:
                if drafted[j][index1]=="/":
                    counterslash+=1
                index1+=1
            index1+=1
            index2=index1
            while counter==0:
                if drafted[j][index2]=="p":
                    counter=1
                else:
                    index2+=1
            index2=index2-3
            draftposition=drafted[j][index1:index2]
            X_add[j,12]=draftposition
            for counter in range(len(wr_names)):
                if wr_names[counter]==playername[j]:
                    y_wr.append(wr[counter])
                    check=1
                    break
            if check==0:
                y_wr.append("nan")
            
        else:
            rows_remove_wr.append(j)
            counterslash=0
            index1=0
            counter=0
            while counterslash<2:
                if drafted[j][index1]=="/":
                    counterslash+=1
                index1+=1
            index1+=1
            index2=index1
            while counter==0:
                if drafted[j][index2]=="p":
                    counter=1
                else:
                    index2+=1
            index2=index2-3
            draftposition=drafted[j][index1:index2]
            X_add[j,12]=draftposition
            for counter in range(len(rb_names)):
                if rb_names[counter]==playername[j]:
                    y_rb.append(rb[counter])
                    check=1
                    break
            if check==0:
                y_rb.append("nan")
    #remove columns you dont need ADD CODE
    columns_remove=[1,3,13]
    X_add=pd.DataFrame(X_add)
    X_add=X_add.drop(columns_remove,axis=1)
    X_add_wr=X_add.drop(rows_remove_wr,axis=0)
    X_add_rb=X_add.drop(index=rows_remove_rb,axis=0)

    if i==16:
        X_wr=X_add_wr
        X_rb=X_add_rb
    else:
        X_wr=np.concatenate((X_wr,X_add_wr),axis=0)
        X_rb=np.concatenate((X_rb,X_add_rb),axis=0)

X_wr=np.array(X_wr,dtype=str)
X_rb=np.array(X_rb,dtype=str)
np.savetxt('X_wr_test.csv', X_wr,fmt="%s", delimiter=",")
np.savetxt('X_rb_test.csv', X_rb,fmt="%s", delimiter=",")

y_wr=np.array(y_wr,dtype=str)
y_rb=np.array(y_rb,dtype=str)
np.savetxt('y_wr_test.csv', y_wr,fmt="%s", delimiter=",")
np.savetxt('y_rb_test.csv', y_rb,fmt="%s", delimiter=",")