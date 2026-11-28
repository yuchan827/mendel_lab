
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import random

font_path = "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"
fm.fontManager.addfont(font_path)

font_name = fm.FontProperties(fname=font_path).get_name()
plt.rcParams["font.family"] = font_name
plt.rcParams["axes.unicode_minus"] = False


def make_gamete(genotype):
    allele = random.choice(genotype)
    return allele


def make_offspring(parent1, parent2):
    allele1 = make_gamete(parent1)
    allele2 = make_gamete(parent2)

    offspring = allele1 + allele2

    if offspring == "aA":
        offspring = "Aa"

    return offspring


while True:

    print("==============================")
    print("         MENDEL LAB")
    print("==============================")

    print("멘델의 유전법칙 시뮬레이터")

    print("1. 유전 실험 시작")
    print("2. 프로그램 소개")
    print("3. 프로그램 종료")

    choice = input("메뉴를 선택하세요: ")

    if choice == "1":
        print("유전 실험을 시작합니다.")

        parent1 = input("첫 번째 부모의 유전자형을 입력하세요: ")

        while parent1 not in ["AA", "Aa", "aa"]:
            print("잘못된 유전자형입니다.")
            parent1 = input("첫 번째 부모의 유전자형을 다시 입력하세요: ")

        parent2 = input("두 번째 부모의 유전자형을 입력하세요: ")

        while parent2 not in ["AA", "Aa", "aa"]:
            print("잘못된 유전자형입니다.")
            parent2 = input("두 번째 부모의 유전자형을 다시 입력하세요: ")

        print("첫 번째 부모:", parent1)
        print("두 번째 부모:", parent2)

        theoretical_AA = 0
        theoretical_Aa = 0
        theoretical_aa = 0

        for allele1 in parent1:
            for allele2 in parent2:
                offspring = allele1 + allele2

                if offspring == "aA":
                    offspring = "Aa"

                if offspring == "AA":
                    theoretical_AA += 1
                elif offspring == "Aa":
                    theoretical_Aa += 1
                else:
                    theoretical_aa += 1

        total_cases = len(parent1) * len(parent2)

        theoretical_AA = theoretical_AA / total_cases * 100
        theoretical_Aa = theoretical_Aa / total_cases * 100
        theoretical_aa = theoretical_aa / total_cases * 100

        while True:
            try:
                offspring_num = int(input("생성할 자손 수를 선택하세요 (10, 100, 1000): "))

                if offspring_num in [10, 100, 1000]:
                    break
                else:
                    print("10, 100, 1000 중에서 선택하세요.")

            except ValueError:
                print("숫자를 입력하세요.")

        offspring_list = []

        for i in range(offspring_num):
            offspring = make_offspring(parent1, parent2)
            offspring_list.append(offspring)

        count_AA = offspring_list.count("AA")
        count_Aa = offspring_list.count("Aa")
        count_aa = offspring_list.count("aa")

        ratio_AA = count_AA / len(offspring_list) * 100
        ratio_Aa = count_Aa / len(offspring_list) * 100
        ratio_aa = count_aa / len(offspring_list) * 100

        dominant_count = 0
        recessive_count = 0

        for genotype in offspring_list:
            if genotype == "AA" or genotype == "Aa":
                dominant_count += 1
            else:
                recessive_count += 1

        dominant_ratio = dominant_count / len(offspring_list) * 100
        recessive_ratio = recessive_count / len(offspring_list) * 100

        diff_AA = abs(ratio_AA - theoretical_AA)
        diff_Aa = abs(ratio_Aa - theoretical_Aa)
        diff_aa = abs(ratio_aa - theoretical_aa)

        labels = ["AA", "Aa", "aa"]
        actual = [ratio_AA, ratio_Aa, ratio_aa]
        theoretical = [theoretical_AA, theoretical_Aa, theoretical_aa]

        x = range(len(labels))
        width = 0.35

        plt.bar(x, actual, width, label="실제 비율")
        plt.bar([i + width for i in x], theoretical, width, label="이론적 비율")
        plt.xlabel("유전자형")
        plt.ylabel("비율 (%)")
        plt.title("MENDEL LAB - 유전 시뮬레이션 결과")
        plt.xticks([i + width / 2 for i in x], labels)
        plt.legend()
        plt.savefig("genetic_results.png")
        plt.close()

        print("그래프가 genetic_results.png 파일로 저장되었습니다.")

        print("===== 시뮬레이션 결과 =====")
        print("전체 자손 수:", len(offspring_list))

        print("[유전자형 비율]")
        print(f"AA: {count_AA}개 ({ratio_AA:.1f}%)")
        print(f"Aa: {count_Aa}개 ({ratio_Aa:.1f}%)")
        print(f"aa: {count_aa}개 ({ratio_aa:.1f}%)")

        print("[이론적 유전자형 비율]")
        print(f"AA: {theoretical_AA:.1f}%")
        print(f"Aa: {theoretical_Aa:.1f}%")
        print(f"aa: {theoretical_aa:.1f}%")

        print("[이론적 비율과 실제 비율의 차이]")
        print(f"AA 차이: {diff_AA:.1f}%p")
        print(f"Aa 차이: {diff_Aa:.1f}%p")
        print(f"aa 차이: {diff_aa:.1f}%p")

        print("[표현형 비율]")
        print(f"우성 표현형: {dominant_count}명 ({dominant_ratio:.1f}%)")
        print(f"열성 표현형: {recessive_count}명 ({recessive_ratio:.1f}%)")

        max_diff = max(diff_AA, diff_Aa, diff_aa)

        print("===== 결과 분석 =====")

        if max_diff < 2:
            print("실제 비율과 이론적 비율이 매우 유사합니다.")
        elif max_diff < 5:
            print("실제 비율과 이론적 비율에 약간의 차이가 있습니다.")
        else:
            print("실제 비율과 이론적 비율에 비교적 큰 차이가 있습니다.")

        print("이 차이는 무작위 유전자 전달 과정에서 발생할 수 있습니다.")

    elif choice == "2":
        print("===== 프로그램 소개 =====")
        print("MENDEL LAB은 멘델의 유전법칙을 바탕으로")
        print("부모의 유전자형에 따른 자손의 유전자형과")
        print("표현형 비율을 무작위 시뮬레이션하는 프로그램입니다.")
        print("A는 우성 대립유전자, a는 열성 대립유전자입니다.")

    elif choice == "3":
        print("프로그램을 종료합니다.")
        break

    else:
        print("잘못된 입력입니다.")
