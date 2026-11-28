from flask import Flask, render_template, request
import random
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import os

app = Flask(__name__)

# 한글 폰트 설정
font_path = "/usr/share/fonts/truetype/nanum/NanumGothic.ttf"

font_prop = fm.FontProperties(fname=font_path)
plt.rcParams["font.family"] = font_prop.get_name()
plt.rcParams["axes.unicode_minus"] = False


# 부모의 유전자형에서 생식세포 생성
def make_gamete(genotype):
    return random.choice(genotype)


# 두 생식세포가 결합하여 자손의 유전자형 생성
def make_offspring(parent1, parent2):
    allele1 = make_gamete(parent1)
    allele2 = make_gamete(parent2)

    offspring = allele1 + allele2

    if offspring == "aA":
        offspring = "Aa"

    return offspring


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":

        parent1 = request.form["parent1"]
        parent2 = request.form["parent2"]
        offspring_num = int(request.form["offspring_num"])

        # 자손 유전자형 시뮬레이션
        offspring_list = []

        for i in range(offspring_num):
            offspring = make_offspring(parent1, parent2)
            offspring_list.append(offspring)

        # 실제 유전자형별 개수
        count_AA = offspring_list.count("AA")
        count_Aa = offspring_list.count("Aa")
        count_aa = offspring_list.count("aa")

        # 실제 유전자형별 비율
        ratio_AA = count_AA / offspring_num * 100
        ratio_Aa = count_Aa / offspring_num * 100
        ratio_aa = count_aa / offspring_num * 100

        # 이론적 유전자형 비율 계산
        theoretical_AA = 0
        theoretical_Aa = 0
        theoretical_aa = 0

        for allele1 in parent1:
            for allele2 in parent2:

                genotype = allele1 + allele2

                if genotype == "aA":
                    genotype = "Aa"

                if genotype == "AA":
                    theoretical_AA += 1
                elif genotype == "Aa":
                    theoretical_Aa += 1
                elif genotype == "aa":
                    theoretical_aa += 1

        total = len(parent1) * len(parent2)

        theoretical_AA = theoretical_AA / total * 100
        theoretical_Aa = theoretical_Aa / total * 100
        theoretical_aa = theoretical_aa / total * 100

        # 그래프 데이터
        labels = ["AA", "Aa", "aa"]

        actual = [
            ratio_AA,
            ratio_Aa,
            ratio_aa
        ]

        theoretical = [
            theoretical_AA,
            theoretical_Aa,
            theoretical_aa
        ]

        x = range(len(labels))
        width = 0.35

        # 그래프 생성
        plt.figure(figsize=(8, 5))

        plt.bar(
            x,
            actual,
            width,
            label="실제 비율"
        )

        plt.bar(
            [i + width for i in x],
            theoretical,
            width,
            label="이론적 비율"
        )

        plt.xlabel("유전자형")
        plt.ylabel("비율 (%)")
        plt.title("MENDEL LAB - 유전 시뮬레이션 결과")

        plt.xticks(
            [i + width / 2 for i in x],
            labels
        )

        plt.legend()
        plt.tight_layout()

        # 그래프 저장
        graph_path = os.path.join(
            app.static_folder,
            "genetic_results.png"
        )

        plt.savefig(graph_path)
        plt.close()

        # 표현형 비율 계산
        dominant_count = count_AA + count_Aa
        recessive_count = count_aa

        dominant_ratio = dominant_count / offspring_num * 100
        recessive_ratio = recessive_count / offspring_num * 100

        # 실제 비율과 이론적 비율의 차이 계산
        max_diff = max(
            abs(ratio_AA - theoretical_AA),
            abs(ratio_Aa - theoretical_Aa),
            abs(ratio_aa - theoretical_aa)
        )

        # 시뮬레이션 결과 분석
        if max_diff < 2:
            analysis = "실제 비율과 이론적 비율이 매우 유사합니다."

        elif max_diff < 5:
            analysis = "실제 비율과 이론적 비율에 약간의 차이가 있습니다."

        else:
            analysis = "실제 비율과 이론적 비율에 비교적 큰 차이가 있습니다."

        # HTML에 전달할 결과
        result = {
            "parent1": parent1,
            "parent2": parent2,
            "offspring_num": offspring_num,

            "AA": round(ratio_AA, 2),
            "Aa": round(ratio_Aa, 2),
            "aa": round(ratio_aa, 2),

            "theoretical_AA": round(theoretical_AA, 2),
            "theoretical_Aa": round(theoretical_Aa, 2),
            "theoretical_aa": round(theoretical_aa, 2),

            "diff_AA": round(abs(ratio_AA - theoretical_AA), 2),
            "diff_Aa": round(abs(ratio_Aa - theoretical_Aa), 2),
            "diff_aa": round(abs(ratio_aa - theoretical_aa), 2),

            "dominant_ratio": round(dominant_ratio, 2),
            "recessive_ratio": round(recessive_ratio, 2),

            "analysis": analysis
        }

    return render_template(
        "index.html",
        result=result
    )


if __name__ == "__main__":
    app.run(debug=True)