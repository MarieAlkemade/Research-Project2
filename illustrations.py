import matplotlib.pyplot as plt
from pathlib import Path
import math

bfuniform = [None]*10
rluniform = [None]*10
bfcluster = [None]*10
rlcluster = [None]*10
bfcircle = [None]*10
rlcircle = [None]*10
bfidentical = [None]*10
rlidentical = [None]*10
bftwoidentical = [None]*10
rltwoidentical = [None]*10
bfvertical = [None]*10
rlvertical = [None]*10

y_results = [200, 400, 600, 800, 1000, 1200, 1400, 1600, 1800, 2000]
for file in Path("./Final Experiments2").iterdir():
        alg, sampleType, sampleSize = file.name.split("-")
        sampleSize = int(sampleSize[:-4]) #removing the .txt-ending and converting to int
        with file.open("r", encoding="utf-8") as f:
             avg = float(f.readline())
        f.close()
        idx = int((sampleSize/200) -1)
        match sampleType:
                case "uniformSample": 
                    if alg[0]=="B":
                         bfuniform[idx] = avg
                    else: rluniform[idx] = avg
                case "clusterSample":
                    if alg[0]=="B":
                            bfcluster[idx] = avg
                    else: rlcluster[idx] = avg
                case "circleSample":
                    if alg[0]=="B":
                            bfcircle[idx] = avg
                    else: rlcircle[idx] = avg
                case "identicalPointsSample":
                    if alg[0]=="B":
                            bfidentical[idx] = avg
                    else: rlidentical[idx] = avg
                case "uniformSampleTwoIdenticalPoints":
                    if alg[0]=="B":
                            bftwoidentical[idx] = avg
                    else: rltwoidentical[idx] = avg
                case "verticalLinesSample":
                    if alg[0]=="B":
                            bfvertical[idx] = avg
                    else: rlvertical[idx] = avg

for file in Path("./Experiment samples").iterdir():
        name = file.name
        sampleType, sampleSize, number = name.split("-")
        sampleSize = int(sampleSize)
        number = int(number[:-4])
        if sampleSize == 200 and number == 0:
            with file.open("r", encoding="utf-8") as f:
                content0 = f.readline()
                content0 = content0[:-2]
                content0 = content0[2:]
                content0 = content0.split("), (")
                content = [point.split(", ") for point in content0]

                match sampleType:
                    case "circleSample":
                        xcircle = [float(point[0]) for point in content]
                        ycircle = [float(point[1]) for point in content]
                    case "clusterSample":
                        xcluster = [float(point[0]) for point in content]
                        ycluster = [float(point[1]) for point in content]
                    case "identicalPointsSample":
                        xidentical = [float(point[0]) for point in content]
                        yidentical = [float(point[1]) for point in content]
                    case "uniformSample":
                        xuniform = [float(point[0]) for point in content]
                        yuniform = [float(point[1]) for point in content]
                    case "uniformSampleTwoIdenticalPoints":
                        xtwoidentical = [float(point[0]) for point in content]
                        ytwoidentical = [float(point[1]) for point in content]
                    case "verticalLinesSample":
                        xvertical = [float(point[0]) for point in content]
                        yvertical = [float(point[1]) for point in content]
            f.close()
        if name == "verticalLinesSample-1800-2.txt" or name == "verticalLinesSample-1800-3.txt" or name == "circleSample-1800-0.txt" or name == "circleSample-1800-3.txt":
            with file.open("r", encoding="utf-8") as f:
                content0 = f.readline()
                content0 = content0[:-2]
                content0 = content0[2:]
                content0 = content0.split("), (")
                content = [point.split(", ") for point in content0]
                match sampleType:
                    case "circleSample":
                        if number == 0:
                            xcircle0 = [float(point[0]) for point in content]
                            ycircle0 = [float(point[1]) for point in content]
                        else:
                            xcircle3 = [float(point[0]) for point in content]
                            ycircle3 = [float(point[1]) for point in content]
                    case "verticalLinesSample":
                        if number == 2:
                            xvertical2 = [float(point[0]) for point in content]
                            yvertical2 = [float(point[1]) for point in content]
                        else:
                            xvertical3 = [float(point[0]) for point in content]
                            yvertical3 = [float(point[1]) for point in content]
            f.close()


"""#Plot 1
plt.figure()
plt.plot(y_results, bfuniform, label = "uniform sample")
plt.plot(y_results, bfcluster, label = "cluster sample")
plt.plot(y_results, bfcircle, label = "circle sample")
plt.plot(y_results, bfidentical, label = "identical points sample")
plt.plot(y_results, bftwoidentical, label = "two identical points sample")
plt.plot(y_results, bfvertical, label = "vertical lines sample")

plt.legend()
plt.savefig("BruteforcePlotDividedWithSquaredSamplesize.png")
plt.show()

#Plot 2
plt.figure()
plt.plot(y_results, rluniform, label = "uniform sample")
plt.plot(y_results, rlcluster, label = "cluster sample")
plt.plot(y_results, rlcircle, label = "circle sample")
plt.plot(y_results, rlidentical, label = "identical points sample")
plt.plot(y_results, rltwoidentical, label = "two identical points sample")
plt.plot(y_results, rlvertical, label = "vertical lines sample")

plt.legend()
plt.savefig("RabinLiptonPlotDividedWithSamplesize.png")
plt.show()"""

# Comparison plots
"""plt.figure()
plt.plot(y_results, bfuniform, label = "Bruteforce")
plt.plot(y_results, rluniform, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on uniformSample.png")
plt.show()

plt.figure()
plt.plot(y_results, bfcluster, label = "Bruteforce")
plt.plot(y_results, rlcluster, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on clusterSample.png")
plt.show()

plt.figure()
plt.plot(y_results, bfcircle, label = "Bruteforce")
plt.plot(y_results, rlcircle, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on circleSample.png")
plt.show()

plt.figure()
plt.plot(y_results, bfidentical, label = "Bruteforce")
plt.plot(y_results, rlidentical, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on identicalPointsSample.png")
plt.show()

plt.figure()
plt.plot(y_results, bftwoidentical, label = "Bruteforce")
plt.plot(y_results, rltwoidentical, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on uniformSampleTwoIdenticalPoints.png")
plt.show()

plt.figure()
plt.plot(y_results, bfvertical, label = "Bruteforce")
plt.plot(y_results, rlvertical, label = "Rabin-Lipton")
plt.legend()
plt.savefig("Comparison on verticalLinesSample.png")
plt.show()"""

# Scatter plots
"""plt.figure()
plt.plot(ycircle, xcircle, marker ='o', linestyle='')
plt.title('Circle sample #1 for samplesize=200')
plt.legend()
plt.savefig("circleSamplePlot.png")
plt.show()

plt.figure()
plt.plot(ycluster, xcluster, marker ='o', linestyle='')
plt.title('Cluster sample #1 for samplesize=200')
plt.legend()
plt.savefig("clusterSamplePlot.png")
plt.show()

plt.figure()
plt.plot(yidentical, xidentical, marker ='o', linestyle='')
plt.title('Identical points sample #1 for samplesize=200')
plt.legend()
plt.savefig("identicalSamplePlot.png")
plt.show()

plt.figure()
plt.plot(yuniform, xuniform, marker ='o', linestyle='')
plt.title('Uniform sample #1 for samplesize=200')
plt.legend()
plt.savefig("uniformSamplePlot.png")
plt.show()

plt.figure()
plt.plot(ytwoidentical, xtwoidentical, marker ='o', linestyle='')
plt.title('Uniform sample with two identical points #1 for samplesize=200')
plt.legend()
plt.savefig("twoIdenticalSamplePlot.png")
plt.show()

plt.figure()
plt.plot(yvertical, xvertical, marker ='o', linestyle='')
plt.title('Vertical sample #1 for samplesize=200')
plt.legend()
plt.savefig("verticalSamplePlot.png")
plt.show()

plt.figure()
plt.plot(ycircle0, xcircle0, marker ='o', linestyle='')
plt.title('Circle sample #1 for samplesize=1800 (fastest Rabin-Lipton)')
plt.legend()
plt.savefig("fastestcircleSamplePlot1800.png")
plt.show()

plt.figure()
plt.plot(ycircle3, xcircle3, marker ='o', linestyle='')
plt.title('Circle sample #4 for samplesize=1800 (slowest Rabin-Lipton)')
plt.legend()
plt.savefig("slowestcircleSamplePlot1800.png")
plt.show()

plt.figure()
plt.plot(yvertical2, xvertical2, marker ='o', linestyle='')
plt.title('Vertical sample #3 for samplesize=1800 (slowest Rabin-Lipton)')
plt.legend()
plt.savefig("slowestVerticalSamplePlot1800.png")
plt.show()

plt.figure()
plt.plot(yvertical3, xvertical3, marker ='o', linestyle='')
plt.title('Vertcal sample #4 for samplesize=1800 (fastest Rabin-Lipton)')
plt.legend()
plt.savefig("fastestVerticalSamplePlot1800.png")
plt.show()"""

#Bruteforce plots, selection
"""plt.figure()
plt.plot(y_results, bfuniform, label = "uniform sample")
plt.plot(y_results, bfidentical, label = "identical points sample")
plt.plot(y_results, bftwoidentical, label = "two identical points sample")

plt.legend()
plt.savefig("BruteforcePlotsSelection.png")
plt.show()"""

#Rabin-Lipton plots, selection
plt.figure()
plt.plot(y_results, bfuniform, label = "uniform sample")
plt.plot(y_results, bfcluster, label = "cluster sample")
plt.plot(y_results, bfidentical, label = "identical points sample")
plt.plot(y_results, bftwoidentical, label = "two identical points sample")


plt.legend()
plt.savefig("RabinLiptonPlotsSelection2.png")
plt.show()