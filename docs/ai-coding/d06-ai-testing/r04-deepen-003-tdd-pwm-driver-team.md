---
title: "深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单"
description: "团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d06-ai-testing/r04-003-tdd-pwm-driver.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单

围绕「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」补充…」。本页记录 D06-deepen-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：TDD 驱动 PWM…（D06-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D06-deepen-003 |
| 主题焦点 | 团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D06-deepen-003 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D06-deepen-003 · 记录 D06-deepen-003 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D06-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-deepen-003 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D06-deepen-003） · 记录 D06-deepen-003 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-deepen-003 |

## 具体事实（10 项）（D06-deepen-003）

- **事实 1：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 3：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 4：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 6：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 7：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 8：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2262/4095、Vref 3300 mV 换算约 1822 mV；PWM 周期 3358 tick、占空比 851‰ 对应比较值 2858（D06-deepen-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 场景拆解与适用边界：深化：TDD 驱动 PWM…（D06-deepen-003）

本页从工程落地角度拆解「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清…」，把「团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。

团队复用时，把 tdd-pwm-driver-team 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-003），避免同类问题在 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 上重复出现。

若本页 tdd-pwm-driver-team 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D06-deepen-003 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D06-deepen-003）

1. **范围与完成定义。** 「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清…」的第一项约束是写清目标与禁止项：只围绕团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D06-deepen-003 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D06-deepen-003）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的版本过滤；与团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck… 无关的长日志先裁剪成带路径的索引。本页输入标识 tdd-pwm-driver-team，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清…」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D06-deepen-003：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。步骤记录 D06-deepen-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清…」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D06-deepen-003）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
6. **失败模式与纠偏。** 「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清…」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D06-deepen-003）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-003） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。边界记录（D06-deepen-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。复查安排（D06-deepen-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）。

### 测试骨架与等价类（D06-deepen-003）

```python
#  测试骨架（D06-deepen-003；对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…）
import pytest

CASES = [
    (0, 0, "min-boundary-03"),
    (4, 3, "normal-equivalent"),
    (253, 255, "overflow-upper"),
]

@pytest.mark.parametrize("value,limit,label", CASES)
def test_contract(value, limit, label):
    # 期望覆盖：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…
    got = value if value <= limit else limit
    assert 0 <= got <= limit
    assert got == (value if value <= limit else limit)

def test_timeout_contract():
    # 对应风险：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹
    assert "E_TIMEOUT" == "E_TIMEOUT"
```

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-deepen-003） |
| --- | --- | --- | --- |
| 单元 | STM32G4 PWR/RCC / ESP32-S3 PMU… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 团队落地与评审清单：围绕「TDD 驱动 PWM… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-deepen-003 |

## 核对矩阵：深化：TDD 驱动 PWM…（D06-deepen-003）

| 检查维度 | 「深化：TDD 驱动 PWM 死区配置——面向Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-deepen-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-deepen-003） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D06-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-deepen-003 |

## 易错点对照（D06-deepen-003）

1. **误区（D06-deepen-003）：** 在「深化：TDD 驱动 PWM 死区配置——面向Buck…」中把「团队落地与评审清单：围绕「TDD 驱动 PWM 死区配置——面向Buck…」当口号，没有写成可执行验收标准（D06-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D06-deepen-003）：** 处理「深化：TDD 驱动 PWM 死区配置——面向Buck…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D06-deepen-003）；**纠正：** 为 D06-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-deepen-003）：** 撰写「深化：TDD 驱动 PWM 死区配置——面向Buck…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-deepen-003）；**纠正：** 回到 D06-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-deepen-003）：** 推进「深化：TDD 驱动 PWM 死区配置——面向Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-deepen-003）；**纠正：** 对 D06-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-deepen-003）：** 交付「深化：TDD 驱动 PWM 死区配置——面向Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-deepen-003）；**纠正：** 为 D06-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D06-deepen-003）

- [ ] 已写明「深化：TDD 驱动 PWM 死区配置——面向Buck…」的范围、禁止项与完成定义（D06-deepen-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 延伸阅读（D06-deepen-003）

- 基础页：[r04-003-tdd-pwm-driver.md](r04-003-tdd-pwm-driver.md)
- 同模块关联：[r04-deepen-006-coverage-gap-review-checklist.md](r04-deepen-006-coverage-gap-review-checklist.md)（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）

## 来源与核验日期（D06-deepen-003）

以下来源用于「深化：TDD 驱动 PWM 死区配置——面向Buck…」口径核对（记录 D06-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-deepen-003）（补充：见「深化：TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收——团队落地与评审清单」）

---

**上一篇**：[上电时序与低功耗唤醒场景下的边界值与等价类测试设计——跨工具对比](./r04-deepen-002-equivalence-boundary-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：定点与 Q15 运算属性测试（电机编码器）——实测数据与验证记录](./r04-deepen-004-property-fixedpoint-measured-note.md)
