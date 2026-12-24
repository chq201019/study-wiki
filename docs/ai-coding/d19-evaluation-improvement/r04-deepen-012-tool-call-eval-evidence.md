---
title: "深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性"
description: "证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r04-012-tool-call-eval.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性

面对「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充 Buck…」展开。本页记录 D19-deepen-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 事实速查表：深化：Buck/LDO 电源树与纹波…（D19-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D19-deepen-012 |
| 主题焦点 | 证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-012 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D19-deepen-012 · 记录 D19-deepen-012 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D19-deepen-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-012 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D19-deepen-012） · 记录 D19-deepen-012 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-012 |

## 本页事实清单（D19-deepen-012）

- **事实 1：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 2：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 3：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 4：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 5：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 6：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 7：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 402/4095、Vref 3300 mV 换算约 323 mV；PWM 周期 1402 tick、占空比 502‰ 对应比较值 704（D19-deepen-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与纹波…（D19-deepen-012）

本页从工程落地角度拆解「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」，把「证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。

记录 D19-deepen-012 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-012）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

页面 D19-deepen-012 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 402/4095、Vref 3300 mV → 323 mV；周期 1402 tick、占空比 502‰ → 比较值 704；602 mA 经 12 mΩ 检流 → 72 mV；输入 1302 token、输出 602 token 按 0.30/1.20 美元每百万 token 估算 \$0.001113。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。

## 实践要点速览（D19-deepen-012）

1. **范围与完成定义。** 处理「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」时先把完成定义落成可执行条件：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；改动范围限定在 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D19-deepen-012），不顺手重构无关模块。记录 D19-deepen-012 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D19-deepen-012）。
2. **输入证据与上下文。** 整理「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…，按需层只给与 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 tool-call-eval-evidence，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 核对复位值与写后读回（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。核验口径 D19-deepen-012：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 执行「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」时先把证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D19-deepen-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D19-deepen-012）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。反例记录（D19-deepen-012）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-012） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。边界记录（D19-deepen-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。复查安排（D19-deepen-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）。

### 评测样例与评分表（D19-deepen-012）

```yaml
#  评测任务样例（D19-deepen-012）
eval_id: 
task: "证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测」补充 Buck/LDO 电源树与纹波…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-012） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-012 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-012 |

## 证据与判定表：深化：Buck/LDO 电源树与纹波…（D19-deepen-012）

| 检查维度 | 「深化：Buck/LDO 电源树与纹波场景下的工具调用与…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-012） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D19-deepen-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-012 |

## 易错点对照（D19-deepen-012）

1. **误区（D19-deepen-012）：** 在「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」中把「证据链与可追溯性：围绕「Buck/LDO 电源树与纹波场景下的工具调用与…」当口号，没有写成可执行验收标准（D19-deepen-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D19-deepen-012）：** 处理「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D19-deepen-012）；**纠正：** 为 D19-deepen-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-012）：** 撰写「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-012）；**纠正：** 回到 D19-deepen-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-012）：** 推进「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-012）；**纠正：** 对 D19-deepen-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-012）：** 交付「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-012）；**纠正：** 为 D19-deepen-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D19-deepen-012）

- [ ] 已写明「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP…」的范围、禁止项与完成定义（D19-deepen-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）

## 相关页面（D19-deepen-012）

- 基础页：[r04-012-tool-call-eval.md](r04-012-tool-call-eval.md)
- 同模块关联：[r04-deepen-009-cost-in-eval-version.md](r04-deepen-009-cost-in-eval-version.md)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）

## 来源与核验日期（D19-deepen-012）

以下来源用于「深化：Buck/LDO 电源树与纹波场景下的工具调用与…」口径核对（记录 D19-deepen-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）（补充：见「深化：Buck/LDO 电源树与纹波场景下的工具调用与 MCP 评测——证据链与可追溯性」）

---

**上一篇**：[固件驱动领域评测任务：上电时序实战——边界条件与故障注入](./r04-deepen-011-firmware-domain-eval-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测集设计：以太网 PHY 实战](./r05-001-eval-set-design.md)
