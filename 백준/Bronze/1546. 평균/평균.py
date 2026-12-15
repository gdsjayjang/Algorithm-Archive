N = int(input())
score = list(map(int, input().split()))
max_score = max(score)

new_score = [score[idx]/max_score for idx in range(len(score))]
mean_score = (sum(new_score)/len(new_score))*100
print(mean_score)
