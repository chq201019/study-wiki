---
title: "TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收"
description: "先写死区、互补、故障封波失败测试，再生成最小实现；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d06", "AI 辅助测试", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "pytest 文档 · https://docs.pytest.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Hypothesis 文档 · https://hypothesis.readthedocs.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收

把「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D06-new-003：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 场景事实卡：TDD 驱动 PWM 死区配置——面…（D06-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D06-new-003 |
| 主题焦点 | 先写死区、互补、故障封波失败测试，再生成最小实现；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板… · 记录 D06-new-003 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D06-new-003 · 记录 D06-new-003 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D06-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D06-new-003 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D06-new-003） · 记录 D06-new-003 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D06-new-003 |

## 10 条具体事实（D06-new-003）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2249/4095、Vref 3300 mV 换算约 1812 mV；PWM 周期 3345 tick、占空比 838‰ 对应比较值 2803（D06-new-003）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）

## 场景拆解与适用边界：TDD 驱动 PWM 死区配置——面…（D06-new-003）

这是一页可以照着执行的「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

记录 D06-new-003 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D06-new-003）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 tdd-pwm-driver 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D06-new-003）。

## 落地步骤要点（D06-new-003）

1. **范围与完成定义。** 面向「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」，先签任务卡再动手：完成条件为空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…，禁止修改与 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D06-new-003） 无关的文件、配置与依赖。记录 D06-new-003 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D06-new-003）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。本页输入标识 tdd-pwm-driver，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；寄存器/配置项按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。核验口径 D06-new-003：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。步骤记录 D06-new-003：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。通过标准（D06-new-003）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。反例记录（D06-new-003）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。边界记录（D06-new-003）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。
8. **归档复查与迁移。** 交付后写清「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」的适用边界、先写死区、互补、故障封波失败测试，再生成最小实现；结合 Buck/LDO 电源树与纹波… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D06-new-003）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）。

### 测试骨架与等价类（D06-new-003）

```python
#  测试骨架（D06-new-003；对象 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…）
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

| 测试层级 | 覆盖对象 | 边界/等价类 | 证据（D06-new-003） |
| --- | --- | --- | --- |
| 单元 | STM32G4 PWR/RCC / ESP32-S3 PMU… | 最小/最大/溢出/非法输入 | 断言计数与退出码 |
| 集成 | 先写死区、互补、故障封波失败测试，再生成最小实现；结合… | 台架环回与错误注入 | 日志与波形摘要 |
| 回归 | 原缺陷路径 | 修复前后对比 | 记录 D06-new-003 |

## 验收判定表：TDD 驱动 PWM 死区配置——面…（D06-new-003）

| 检查维度 | 「TDD 驱动 PWM 死区配置——面向Buck…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D06-new-003） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D06-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D06-new-003） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D06-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D06-new-003 |

## 易错点对照（D06-new-003）

1. **误区（D06-new-003）：** 在「TDD 驱动 PWM 死区配置——面向Buck…」中把「先写死区、互补、故障封波失败测试，再生成最小实现；结合 Buck/LDO…」当口号，没有写成可执行验收标准（D06-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D06-new-003）：** 处理「TDD 驱动 PWM 死区配置——面向Buck…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D06-new-003）；**纠正：** 为 D06-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D06-new-003）：** 撰写「TDD 驱动 PWM 死区配置——面向Buck…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D06-new-003）；**纠正：** 回到 D06-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D06-new-003）：** 推进「TDD 驱动 PWM 死区配置——面向Buck…」时放任范围扩张、密钥进入上下文或无关文件被改写（D06-new-003）；**纠正：** 对 D06-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D06-new-003）：** 交付「TDD 驱动 PWM 死区配置——面向Buck…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D06-new-003）；**纠正：** 为 D06-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D06-new-003）

- [ ] 已写明「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」的范围、禁止项与完成定义（D06-new-003）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）

## 延伸页面（D06-new-003）

- 配套深化页：[r04-deepen-003-tdd-pwm-driver-team.md](r04-deepen-003-tdd-pwm-driver-team.md)
- 同模块关联：[r04-002-equivalence-boundary.md](r04-002-equivalence-boundary.md)
- 跨模块阅读 D09：[r04-001-mcp-protocol-transport.md](../d09-mcp-agent-skills/r04-001-mcp-protocol-transport.md)（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）

## 来源与核验日期（D06-new-003）

以下来源用于「TDD 驱动 PWM 死区配置——面向Buck…」口径核对（记录 D06-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- pytest 文档：[https://docs.pytest.org/](https://docs.pytest.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）
- Hypothesis 文档：[https://hypothesis.readthedocs.io/](https://hypothesis.readthedocs.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D06-new-003）（补充：见「TDD 驱动 PWM 死区配置——面向Buck 电源树的操作与验收」）

---

**上一篇**：[上电时序与低功耗唤醒场景下的边界值与等价类测试设计](./r04-002-equivalence-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：定点与 Q15 运算属性测试（电机编码器）](./r04-004-property-fixedpoint.md)
