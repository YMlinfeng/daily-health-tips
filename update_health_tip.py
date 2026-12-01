#!/usr/bin/env python3
"""Create and commit one curated health tip; no network data or paid API is used."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import subprocess

REPO = Path(__file__).resolve().parent
SOURCES = {
    "sleep": ("CDC：健康睡眠", "https://www.cdc.gov/sleep/about/index.html"),
    "activity": ("WHO：身体活动", "https://www.who.int/news-room/fact-sheets/detail/physical-activity"),
    "diet": ("WHO：健康饮食", "https://www.who.int/news-room/fact-sheets/detail/healthy-diet"),
    "salt": ("WHO：减盐", "https://www.who.int/news-room/fact-sheets/detail/salt-reduction"),
    "hands": ("CDC：洗手", "https://www.cdc.gov/clean-hands/about/index.html"),
    "food": ("CDC：食品安全", "https://www.cdc.gov/food-safety/prevention/index.html"),
}
FIELDS = ("title", "slug", "core", "detail", "terms", "action", "source")
DATA = """
固定起床时间，让睡眠节律更稳定|consistent-wake-time|每天尽量在相近时间睡觉和起床。|睡眠不仅要看时长，也要看连续性和规律性。固定作息有助于形成稳定节律；长期失眠或睡够后仍明显困倦，应咨询专业医务人员。|睡眠节律=身体调节清醒与困倦的周期性过程;睡眠质量=睡眠是否连续、醒后是否恢复精力|选定一个明天能做到的起床时间，并设好睡前提醒。|sleep
下午晚些时候，给咖啡因做一次减法|late-caffeine|如果晚上难以入睡，可减少下午或傍晚的咖啡因摄入。|咖啡、浓茶、能量饮料和部分可乐都可能含咖啡因。CDC 将避免下午或晚上摄入咖啡因列为改善睡眠的习惯之一。|咖啡因=一种能暂时提高警觉性的天然兴奋剂;入睡潜伏期=准备睡觉到真正入睡的时间|把下午晚些时候的一杯含咖啡因饮品换成无咖啡因饮品。|sleep
睡前半小时，让电子屏幕先休息|screen-free-before-bed|睡前留出一段不看电子设备的过渡时间。|CDC 建议睡前至少 30 分钟关闭电子设备。稳定的睡前程序有助于从工作或娱乐状态切换到休息状态。|睡前程序=每天睡前按相近顺序进行的放松活动;刺激控制=减少床与清醒活动之间的关联|设置睡前 30 分钟提醒，之后把手机放到不易拿到的位置。|sleep
运动不必一次完成，少量活动也有价值|every-move-counts|分段走路、骑车或做家务同样算身体活动。|WHO 指出，任何身体活动都比完全不动好，活动也包括交通出行、工作和家务中的身体活动。|身体活动=由骨骼肌产生并消耗能量的身体移动;中等强度=呼吸和心率加快但通常仍能说话|安排一段 10 分钟快走，时间零碎就拆成两段。|activity
用短暂活动打断连续静坐|break-up-sitting|工作学习时，也应有意识地减少长时间连续坐着不动。|WHO 建议各年龄段限制久坐时间。短暂起身不是完整运动的替代品，但能帮助减少连续静坐。|久坐行为=清醒时坐、斜倚或躺着的低能量消耗行为;活动不足=没有达到推荐活动水平|设置一个起身提醒，到时倒水、走动或舒展几分钟。|activity
每周运动量，拆到日常更容易完成|weekly-activity-target|成年人可参考每周至少 150 分钟中等强度活动，并分配到多天。|快走、骑车和适合的娱乐活动都可计入。有慢性疾病、运动限制或特殊生理状态的人，应按专业建议调整。|每周活动量=一周各类身体活动的累计总量;运动强度=活动对身体产生的负荷程度|在日历上约好本周三次 20 分钟活动，逐步靠近目标。|activity
给今天的餐盘加一种蔬菜或水果|add-fruit-vegetable|先增加蔬果多样性，不必追求复杂食谱。|WHO 建议 10 岁以上人群每天摄入至少 400 克水果和蔬菜，并强调饮食多样化。|饮食多样化=在不同食物类别及其内部选择多种食物;添加糖=加工或烹调时额外加入的糖|检查今天的餐盘，补上一种平时不常吃的蔬菜或水果。|diet
主食里留一个位置给全谷物或豆类|whole-grains-pulses|用一部分全谷物、杂豆替代过度精制的主食。|WHO 建议碳水化合物优先来自全谷物、蔬菜、水果和豆类。改变可以逐步进行，不必一次替换全部主食。|全谷物=保留谷物天然主要组成部分的谷物或制品;豆类=包括扁豆、鹰嘴豆、芸豆和干豌豆等|下一餐把一部分白米或白面换成燕麦、糙米、小米或杂豆。|diet
游离糖不只看白砂糖，饮料也要算|free-sugars|控制游离糖时，要留意饮料、蜂蜜、糖浆和果汁。|WHO 建议游离糖低于每日总能量的 10%。果汁即使不额外加糖，也通常含有需要限制的游离糖。|游离糖=添加糖加上蜂蜜、糖浆和果汁等中的糖;总能量占比=某营养素能量占全天总能量的比例|查看一杯常喝饮品的配料表和营养成分表。|diet
完整水果通常比果汁更值得优先选择|whole-fruit-first|想吃水果时，优先选择完整水果。|完整水果保留更完整的食物结构。果汁并非绝对禁止，但不应忽略其中的糖和实际饮用量。|完整水果=未榨汁、保留原有食物结构的水果;果汁游离糖=水果榨汁后计入游离糖范围的糖|今天如果想喝果汁，改吃一份完整水果并喝水。|diet
选择脂肪时，也要看脂肪的种类|fat-quality|优先用不饱和脂肪替代饱和脂肪和反式脂肪。|鱼类、牛油果、坚果以及多种植物油含不饱和脂肪。工业生产的反式脂肪应尽量避免，蒸煮可替代一部分油炸。|不饱和脂肪=常见于鱼类、坚果和多种植物油的一类脂肪;反式脂肪=部分加工食品中存在、工业来源应避免|下一餐把一种油炸食品换成蒸、煮或少油烹调的食物。|diet
减盐的第一步，是找到隐藏的钠|hidden-sodium|加工食品和调味品里的钠也要留意。|加工肉类、零食、即食食品以及酱油、鱼露等都可能贡献较多钠。阅读营养成分表比只凭味道判断更可靠。|钠=食盐中的重要组成成分，也与血压调节相关;加工食品=经过工业加工、可能额外添加盐的食品|挑一件包装食品，查看钠含量并与同类产品比较。|salt
成人每天盐不超过 5 克，是参考上限|salt-under-five-grams|WHO 建议成年人每天盐低于 5 克，约相当于钠低于 2000 毫克。|总量包括烹调用盐、调味品和加工食品中的盐。需要特殊饮食的人，应遵循医生或营养专业人员的建议。|5 克盐=约对应 2000 毫克钠;个体化建议=结合疾病、用药和身体情况制定|做菜时少放一次盐或高钠调味品，用醋或香辛料补味。|salt
减盐不等于饭菜只能寡淡|flavor-with-less-salt|香草、香辛料和其他低钠调味方式可以帮助减盐。|WHO 建议用香草和香辛料增味，并减少商业酱汁、调味料和即食产品带来的钠。减盐可以循序渐进。|低钠调味=不大量增加钠而提升风味;渐进减盐=逐步减少用盐量|选一道常做的菜，用胡椒、醋、柠檬或香辛料替代一部分盐。|salt
洗手要洗够步骤，也要洗够时间|handwashing-twenty-seconds|使用肥皂和流动水洗手，揉搓至少 20 秒。|CDC 的洗手步骤包括湿手、涂肥皂、揉搓、冲洗和干燥。手背、指缝和指甲下方都需要清洁。|流动水=持续流动的清洁用水;揉搓 20 秒=CDC 对普通洗手揉搓时间的建议|下一次洗手时计时 20 秒，检查手背、指缝和指甲下方。|hands
免洗洗手液要看酒精含量|hand-sanitizer-alcohol|无法使用肥皂和水时，可选酒精含量至少 60% 的产品。|CDC 指出，多数情况下肥皂和流水仍是首选；条件不具备时，可使用酒精含量至少 60% 的免洗洗手液。|免洗洗手液=不需流水冲洗的手部清洁产品;酒精含量=判断产品是否符合使用建议的重要标签信息|检查随身免洗洗手液的标签，确认酒精含量。|hands
处理生肉时，避免交叉污染|avoid-cross-contamination|生肉、禽肉、海鲜和蛋应与即食食品分开。|CDC 将清洁、分开、煮熟和冷藏列为食品安全四个主要步骤。生的动物性食物可能把微生物带到砧板、台面和其他食物上。|交叉污染=微生物从一种食物或表面转移到另一种食物;即食食品=无需再加热即可食用的食品|检查冰箱和厨房，把生肉与即食食品分开。|food
生鸡肉不要在水龙头下直接冲洗|do-not-wash-raw-chicken|冲洗生鸡肉可能把微生物溅到周围表面。|CDC 提醒，生鸡肉烹调前不需要清洗；更可靠的做法是避免交叉污染、清洁接触表面并充分加热。|飞溅污染=水滴把微生物带到周围表面;充分加热=让食物中心达到安全温度|处理生鸡肉时省略冲洗，处理后清洁双手、台面和用具。|food
易腐食物别在室温下放太久|refrigerate-promptly|易腐食物应及时冷藏，一般不要在室温下超过 2 小时。|CDC 建议易腐食物在 2 小时内冷藏；环境温度超过约 32°C 时缩短为 1 小时。热食可分装到浅容器帮助冷却。|易腐食物=室温下容易滋生微生物或变质的食物;及时冷藏=在安全时间范围内放入冰箱|今天吃完饭后及时给剩菜分装并冷藏。|food
判断是否熟透，温度计比颜色更可靠|food-thermometer|肉类是否达到安全中心温度，不能只凭颜色判断。|CDC 指出，除海鲜外，不能仅靠颜色和质地判断食物是否安全煮熟；使用食物温度计测量中心温度更可靠。|中心温度=食物最厚部位中心达到的温度;冷热不均=同一食物不同区域温度差异较大|检查家里的食物温度计是否可用，没有就加入用品清单。|food
健康饮食看长期组合，不靠单一神奇食物|overall-diet-pattern|充足、均衡、适度和多样化比追逐超级食物更重要。|WHO 将充足、均衡、适度和多样化列为核心原则。整体应以多样的少加工或未加工食物为基础。|均衡=能量及主要营养素保持合理关系;适度=限制可能对健康不利的成分或食物|回顾今天的三餐，选一个最容易改善的地方明天先改。|diet
优质睡眠不只是睡够小时数|sleep-quality|夜间是否连续、醒后是否恢复精力同样重要。|CDC 将优质睡眠描述为不被打断且能恢复精力的睡眠。持续入睡困难、频繁夜醒或白天嗜睡，应考虑专业评估。|睡眠连续性=夜间睡眠不被频繁中断的程度;睡眠障碍=持续影响睡眠或清醒状态的健康问题|明早记录入睡、夜醒和起床情况，连续记录几天。|sleep
把身体活动融入通勤和家务|active-daily-routines|走路、骑车和家务也能增加活动量。|WHO 的身体活动定义涵盖休闲、交通、工作和家务。把活动嵌入已有日程，更容易坚持。|日常活动=通勤、家务和工作中自然发生的活动;活动积累=把一天中的多段活动累计起来|选择一段可步行的短途路程，或完成一项需要走动的家务。|activity
餐桌上的盐罐也可以成为减盐突破口|remove-salt-shaker|减少就餐时额外加盐，是控制总钠摄入的具体步骤。|WHO 建议不要把盐瓶或高钠酱料一直摆在餐桌上，以减少无意识追加的盐，同时逐步适应较淡口味。|额外加盐=烹调完成后就餐时再次加入盐;高钠酱料=单位用量能提供较多钠的调味品|吃饭时先把盐瓶和高钠酱料移出伸手可及的位置。|salt
""".strip()
TIPS = [dict(zip(FIELDS, line.split("|"))) for line in DATA.splitlines()]


def git(*args):
    subprocess.run(["git", *args], cwd=REPO, check=True)


def build(day):
    tip = TIPS[day.toordinal() % len(TIPS)]
    source_name, source_url = SOURCES[tip["source"]]
    relative = Path("favorites") / day.strftime("%Y-%m") / f"{day}-{tip['slug']}.md"
    terms = [item.split("=", 1) for item in tip["terms"].split(";")]
    lines = [
        f"# {tip['title']}", "", f"> 每日健康贴士 · {day}", "",
        "## 核心结论", "", tip["core"], "",
        "## 原理与细节", "", tip["detail"], "",
        "## 名词解释", "", "| 术语 | 通俗解释 |", "| --- | --- |",
    ]
    lines += [f"| {term} | {meaning} |" for term, meaning in terms]
    lines += [
        "", "## 今日行动", "", tip["action"], "",
        "## 来源", "", f"- [{source_name}]({source_url})", "",
        "---", "", "*本贴士用于一般健康教育，不替代医生的诊断、治疗或个体化建议。*", "",
    ]
    return relative, "\n".join(lines), tip


def main():
    day = datetime.now(timezone(timedelta(hours=8))).date()
    relative, content, tip = build(day)
    target = REPO / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    git("add", relative.as_posix())
    if not subprocess.run(["git", "status", "--porcelain"], cwd=REPO, capture_output=True, text=True, check=True).stdout.strip():
        print(f"no changes for {day}, skip commit")
        return
    git("commit", "-m", f"每日健康贴士 {day} · {tip['title']}")
    git("push", "origin", "HEAD")
    print(f"committed and pushed {relative.as_posix()}")


if __name__ == "__main__":
    main()
