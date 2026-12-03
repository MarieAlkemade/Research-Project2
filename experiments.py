import math
import random
import numpy as np
from itertools import chain
from time import perf_counter
from pathlib import Path

class Experiment:
    def __init__(self):
        for i in range(6):
            if i != 2: continue
            sampleSize = 0
            for _ in range(10):
                sampleSize += 200
                if sampleSize < 2000: continue
                for count in range(5):
                    match i:
                        case 0: 
                            sampleType = "uniformSample"
                            sample = self.computeUniformSample(sampleSize)
                        case 1:
                            sampleType = "clusterSample"
                            sample = self.computeClusterSample(sampleSize)
                        case 2:
                            sampleType = "circleSample"
                            sample = self.computeCircleSample(sampleSize)
                        case 3:
                            sampleType = "identicalPointsSample"
                            sample = self.computeIdenticalPoints(sampleSize)
                        case 4:
                            sampleType = "uniformSampleTwoIdenticalPoints"
                            sample = self.computeUniformSampleWhereFirstTwoPointsAreIdentical(sampleSize)
                        case 5:
                            sampleType = "verticalLinesSample"
                            sample = self.computeVerticalLinesSample(sampleSize)

                    print(f"Testing {sampleType} #{count} on samplesize {sampleSize}. Writing sample to file...")
                    with open(f"{sampleType}-{sampleSize}-{count}.txt", "w", encoding="utf-8") as f:
                        f.write(f"{sample}")

                    print(f"Evaluating bruteforce #{count} on {sampleType} with samplesize {sampleSize}")
                    bf_timer1 = perf_counter()
                    cpp1, minDist1 = self.bruteforce(sample, sampleSize)
                    bf_timer2 = perf_counter()

                    print(f"Solved bruteforce in {bf_timer2-bf_timer1} time. Now: Evaluating Rabin-Lipton #{count} on {sampleType} with samplesize {sampleSize}")
                    rl_timer1 = perf_counter()
                    cpp2, minDist2 = self.rabinLipton(sample, sampleSize)
                    rl_timer2 = perf_counter()
                    print(f"Solved Rabin-Lipton in {rl_timer2-rl_timer1} time.")

                    match count:
                        case 0:
                            bftime0 = bf_timer2-bf_timer1
                            rltime0 = rl_timer2-rl_timer1
                            bfcpp0 = cpp1
                            bfmindist0 = minDist1
                            rlcpp0 = cpp2
                            rlmindist0 = minDist2
                        case 1:
                            bftime1 = bf_timer2-bf_timer1
                            rltime1 = rl_timer2-rl_timer1
                            bfcpp1 = cpp1
                            bfmindist1 = minDist1
                            rlcpp1 = cpp2
                            rlmindist1 = minDist2
                        case 2:
                            bftime2 = bf_timer2-bf_timer1
                            rltime2 = rl_timer2-rl_timer1
                            bfcpp2 = cpp1
                            bfmindist2 = minDist1
                            rlcpp2 = cpp2
                            rlmindist2 = minDist2
                        case 3:
                            bftime3 = bf_timer2-bf_timer1
                            rltime3 = rl_timer2-rl_timer1
                            bfcpp3 = cpp1
                            bfmindist3 = minDist1
                            rlcpp3 = cpp2
                            rlmindist3 = minDist2
                        case 4:
                            bftime4 = bf_timer2-bf_timer1
                            rltime4 = rl_timer2-rl_timer1
                            bfaverage = (bftime0+bftime1+bftime2+bftime3+bftime4)/5
                            rlaverage = (rltime0+rltime1+rltime2+rltime3+rltime4)/5
                            bfcpp4 = cpp1
                            bfmindist4 = minDist1
                            rlcpp4 = cpp2
                            rlmindist4 = minDist2

                print(f"Succesfully completed experiments for samplesize {sampleSize}. Now writing result files...")
                with open(f"Bruteforce-{sampleType}-{sampleSize}.txt", "w", encoding="utf-8") as f:
                    f.write(f"{bfaverage}\n")
                    f.write(f"{bftime0}\n")
                    f.write(f"{bftime1}\n")
                    f.write(f"{bftime2}\n")
                    f.write(f"{bftime3}\n")
                    f.write(f"{bftime4}\n")
                    f.write(f"{bfcpp0}\n")
                    f.write(f"{bfcpp1}\n")
                    f.write(f"{bfcpp2}\n")
                    f.write(f"{bfcpp3}\n")
                    f.write(f"{bfcpp4}\n")
                    f.write(f"{bfmindist0}\n")
                    f.write(f"{bfmindist1}\n")
                    f.write(f"{bfmindist2}\n")
                    f.write(f"{bfmindist3}\n")
                    f.write(f"{bfmindist4}\n")

                with open(f"RabinLipton-{sampleType}-{sampleSize}.txt", "w", encoding="utf-8") as f:
                    f.write(f"{rlaverage}\n")
                    f.write(f"{rltime0}\n")
                    f.write(f"{rltime1}\n")
                    f.write(f"{rltime2}\n")
                    f.write(f"{rltime3}\n")
                    f.write(f"{rltime4}\n")
                    f.write(f"{rlcpp0}\n")
                    f.write(f"{rlcpp1}\n")
                    f.write(f"{rlcpp2}\n")
                    f.write(f"{rlcpp3}\n")
                    f.write(f"{rlcpp4}\n")
                    f.write(f"{rlmindist0}\n")
                    f.write(f"{rlmindist1}\n")
                    f.write(f"{rlmindist2}\n")
                    f.write(f"{rlmindist3}\n")
                    f.write(f"{rlmindist4}\n")
        print(f"Experiments completed. Last samplesize was {sampleSize}.")

    def computeUniformSample(self, sampleSize: int) -> list[tuple[float, float]]:
        sample = [(np.random.random(), np.random.random()) for _ in range(sampleSize)]
        return sample

    def computeClusterSample(self, sampleSize: int) -> list[tuple[float, float]]:
        sample1 = [(random.uniform(0,1/5), random.uniform(0,1/5)) for _ in range(sampleSize//5)]
        sample2 = [(random.uniform(4/5,1), random.uniform(0,1/5)) for _ in range(sampleSize//5)]
        sample3 = [(random.uniform(2/5,3/5), random.uniform(2/5,3/5)) for _ in range(sampleSize//5)]
        sample4 = [(random.uniform(0,1/5), random.uniform(4/5,1)) for _ in range(sampleSize//5)]
        sample5 = [(random.uniform(4/5,1), random.uniform(4/5,1)) for _ in range(sampleSize//5)]
        return list(chain(sample1, sample2, sample3, sample4, sample5))

    def computeCircleSample(self, sampleSize: int) -> list[tuple[float, float]]:
        sample = []
        prefix = [1, -1]
        for _ in range(sampleSize):
            x = np.random.random()
            a = random.choice(prefix)
            sample.append((x,0.5 + a*math.sqrt(0.25-math.pow(x-0.5,2))))
        return sample

    def computeIdenticalPoints(self, samplesize: int) -> list[tuple[float, float]]:
        sample = [(np.random.random(), np.random.random())]*samplesize
        return sample

    def computeUniformSampleWhereFirstTwoPointsAreIdentical(self, sampleSize: int) -> list[tuple[float, float]]:
        sample = [(np.random.random(), np.random.random())]*2
        sample.extend([(np.random.random(), np.random.random()) for _ in range(sampleSize-2)])
        return sample

    def computeVerticalLinesSample(self, sampleSize: int) -> list[tuple[float, float]]:
        sample1 = [(np.random.random(), 0) for _ in range(sampleSize//4)]
        sample2 = [(np.random.random(), 1/3) for _ in range(sampleSize//4)]
        sample3 = [(np.random.random(), 2/3) for _ in range(sampleSize//4)]
        sample4 = [(np.random.random(), 1) for _ in range(sampleSize//4)]
        return list(chain(sample1, sample2, sample3, sample4))

    def computeDist(self, point1: tuple[float, float], point2: tuple[float, float]) -> float:
        x1, y1 = point1
        x2, y2 = point2
        return math.sqrt(math.pow(x1-x2, 2) + math.pow(y1-y2, 2))

    def minDistOfrandomSample(self, inputSample: list[tuple[float, float]], inputSampleSize: int, numberOfPairs: int):
        minDist = float('inf')
        cpp = None
        for _ in range(numberOfPairs):
            index1 = random.randint(0,inputSampleSize-1)
            index2 = random.randint(0,inputSampleSize-1)
            while index2 == index1:
                index2 = random.randint(0,inputSampleSize-1)
            point1 = inputSample[index1]
            point2 = inputSample[index2]
            newDist = self.computeDist(point1, point2)
            if newDist < minDist:
                minDist = newDist
                cpp = (point1, point2)
        return cpp, minDist

    def bruteforce(self, inputSample: list[tuple[float, float]], n: int):
        if n <2:
            raise BaseException("Input sample is too small: Input sample must contain at least 2 points")
        minDist = float('inf')
        cpp = None
        for i in range(n-1):
            point1 = inputSample[i]
            for j in range(i+1, n):
                point2 = inputSample[j]
                newDist = self.computeDist(point1, point2)
                if newDist < minDist:
                    minDist = newDist
                    cpp = (point1, point2)
        return cpp, minDist

    def rabinLipton(self, inputSample: list[tuple[float, float]], n: int):
        cpp, d = self.minDistOfrandomSample(inputSample, n, n)
        if d == 0:
            return cpp, d
        g = math.ceil(1/d)
        grid = [[] for i in range(g+2)]
        for i in range(g+2):
            grid[i] = [[] for j in range(g+2)]
        visited = [[None]*(g+2) for i in range(g+2)]
        for point in inputSample:
            i = int(point[0]//d + 1)
            j = int(point[1]//d + 1)
            grid[i][j].append(point)
            visited[i][j] = False
        minDist = d
        for point in inputSample:
            i = int(point[0]//d + 1)
            j = int(point[1]//d + 1)
            if visited[i][j] == False:
                visited[i][j] = True
                gridSquares = list(chain(grid[i][j], grid[i][j+1], grid[i+1][j-1], grid[i+1][j], grid[i+1][j+1]))
                for p1 in grid[i][j]:
                    gridSquares.remove(p1)
                    for p2 in gridSquares:
                        newDist = self.computeDist(p1,p2)
                        if newDist < minDist:
                            minDist = newDist
                            cpp = (p1, p2)
                    gridSquares.append(p1)
        return cpp, minDist

if __name__ == "__main__":
    Experiment()