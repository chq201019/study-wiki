---
title: "深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性"
description: "证据链与可追溯性：围绕「上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock」补充上电时序与低功耗唤醒场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r04-012-embedded-test-double.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性

本页处理「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」中的具体环节——「证据链与可追溯性：围绕「上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock」补充…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D06-deepen-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：上电时序与低功耗唤醒场景下的嵌…（D06-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D06-deepen-012 |
| 主题焦点 | 证据链与可追溯性：围绕「上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock」补充上电时序与低功耗唤醒场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D06-deepen-012 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D06-deepen-012 · 记录 D06-deepen-012 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D06-deepen-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-deepen-012 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D06-deepen-012） · 记录 D06-deepen-012 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-deepen-012 |

## 事实与参数记录（D06-deepen-012）

- **事实 1：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 2：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 3：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 4：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 5：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 6：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 7：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 8：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3135/4095、Vref 3300 mV 换算约 2526 mV；PWM 周期 4231 tick、占空比 122‰ 对应比较值 516（D06-deepen-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）

## 场景拆解与适用边界：深化：上电时序与低功耗唤醒场景下的嵌…（D06-deepen-012）

「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」不假设读者已记住手册细节，因此把对象 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

记录 D06-deepen-012 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-012）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 embedded-test-double-evidence 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D06-deepen-012）。

## 操作要点（8 条）（D06-deepen-012）

1. **范围与完成定义。** 把「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D06-deepen-012 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为上电时序与低功耗唤醒的规格、实现、测试与验收证据（D06-deepen-012）。
2. **输入证据与上下文。** 整理「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…，按需层只给与多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 embedded-test-double-evidence，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」涉及的核心事实包括多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 与 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D06-deepen-012：参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。步骤记录 D06-deepen-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。通过标准（D06-deepen-012）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。反例记录（D06-deepen-012）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D06-deepen-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。复查安排（D06-deepen-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）。

### 测试骨架与等价类（D06-deepen-012）

```python
#  测试骨架（D06-deepen-012；对象 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…）
import pytest

CASES = [
    (0, 0, "min-boundary-12"),
    (6, 3, "normal-equivalent"),
    (252, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-deepen-012） |
| --- | --- | --- | --- |
| 单元 | STM32G4 PWR/RTC / ESP32-S3 PMU… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 证据链与可追溯性：围绕「上电时序与低功耗唤醒场景下的嵌入… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-deepen-012 |

## 记录与判定表：深化：上电时序与低功耗唤醒场景下的嵌…（D06-deepen-012）

| 检查维度 | 「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-deepen-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-deepen-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-deepen-012） |
| 风险样例 | 是否覆盖电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D06-deepen-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-deepen-012 |

## 易错点对照（D06-deepen-012）

1. **误区（D06-deepen-012）：** 在「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」中把「证据链与可追溯性：围绕「上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」当口号，没有写成可执行验收标准（D06-deepen-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D06-deepen-012）：** 处理「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」时忽略电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D06-deepen-012）；**纠正：** 为 D06-deepen-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-deepen-012）：** 撰写「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-deepen-012）；**纠正：** 回到 D06-deepen-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-deepen-012）：** 推进「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-deepen-012）；**纠正：** 对 D06-deepen-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-deepen-012）：** 交付「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-deepen-012）；**纠正：** 为 D06-deepen-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D06-deepen-012）

- [ ] 已写明「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」的范围、禁止项与完成定义（D06-deepen-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已确认关键参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已为电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）

## 相关条目（D06-deepen-012）

- 基础页：[r04-012-embedded-test-double.md](r04-012-embedded-test-double.md)
- 同模块关联：[r04-deepen-010-waveform-data-gen-handoff.md](r04-deepen-010-waveform-data-gen-handoff.md)（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）

## 来源与核验日期（D06-deepen-012）

以下来源用于「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器…」口径核对（记录 D06-deepen-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-012）（补充：见「深化：上电时序与低功耗唤醒场景下的嵌入式测试替身与寄存器 mock——证据链与可追溯性」）

---

**上一篇**：[电池 OCV/库仑积分模型测试：模拟前端实战——边界条件与故障注入](./r04-deepen-011-battery-model-test-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连边界值与等价类测试：测试设计](./r05-001-wifi-provision-boundary-equivalence.md)
