---
title: "Buck/LDO 电源树与纹波场景下的自动评分与人工评分"
description: "结合可执行断言与人工量表评分并记录分歧；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波场景下的自动评分与人工评分

用「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D19-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 事实速查表：Buck/LDO 电源树与纹波场景下…（D19-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D19-new-002 |
| 主题焦点 | 结合可执行断言与人工量表评分并记录分歧；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压）给出可执行步骤、模板、反例与验收证据 · 记录 D19-new-002 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D19-new-002 · 记录 D19-new-002 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D19-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-002 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D19-new-002） · 记录 D19-new-002 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-new-002 |

## 本页事实清单（D19-new-002）

- **事实 1：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 2：** RP2040 数据手册电源章节描述片上 1.1 V 稳压器、PLL_SYS 与 PLL_PERIPH 配置（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 3：** Linux Regulator 子系统文档说明 regulator 设备的电压/电流约束与 consumer 接口（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 4：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 5：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 6：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 7：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 8：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1200/4095、Vref 3300 mV 换算约 967 mV；PWM 周期 2392 tick、占空比 681‰ 对应比较值 1629（D19-new-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）

## 场景拆解与适用边界：Buck/LDO 电源树与纹波场景下…（D19-new-002）

本页从工程落地角度拆解「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」，把「结合可执行断言与人工量表评分并记录分歧；结合 Buck/LDO 电源树与纹波（STM32G4…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。

记录 D19-new-002 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D19-new-002）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（auto-human-score）：对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，当前核验版本与日期是 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D19-new-002） 记录（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。

## 实践要点速览（D19-new-002）

1. **范围与完成定义。** 把「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D19-new-002 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D19-new-002）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。本页输入标识 auto-human-score，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」涉及的核心事实包括 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 与 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D19-new-002：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。步骤记录 D19-new-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」的验收把空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…。通过标准（D19-new-002）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。反例记录（D19-new-002）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。边界记录（D19-new-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。复查安排（D19-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）。

### 评测样例与评分表（D19-new-002）

```yaml
#  评测任务样例（D19-new-002）
eval_id: 
task: "结合可执行断言与人工量表评分并记录分歧；结合 Buck/LDO 电源树与纹波（STM32G4 PWR/RCC /…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-002） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-002 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-002 |

## 证据与判定表：Buck/LDO 电源树与纹波场景下…（D19-new-002）

| 检查维度 | 「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-002） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D19-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-002 |

## 误区与纠正（D19-new-002）

1. **误区（D19-new-002）：** 在「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」中把「结合可执行断言与人工量表评分并记录分歧；结合 Buck/LDO 电源树与纹波…」当口号，没有写成可执行验收标准（D19-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D19-new-002）：** 处理「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D19-new-002）；**纠正：** 为 D19-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-002）：** 撰写「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-002）；**纠正：** 回到 D19-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-002）：** 推进「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-002）；**纠正：** 对 D19-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-002）：** 交付「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-002）；**纠正：** 为 D19-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D19-new-002）

- [ ] 已写明「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」的范围、禁止项与完成定义（D19-new-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）

## 相关页面（D19-new-002）

- 配套深化页：[r04-deepen-002-auto-human-score-cross-tool.md](r04-deepen-002-auto-human-score-cross-tool.md)
- 同模块关联：[r04-009-cost-in-eval.md](r04-009-cost-in-eval.md)（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）

## 来源与核验日期（D19-new-002）

以下来源用于「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」口径核对（记录 D19-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-002）（补充：见「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」）

---

**上一篇**：[任务集与基准设计：上电时序实战](./r04-001-benchmark-taskset.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[回归测试与门禁——面向电机编码器的操作与验收](./r04-003-regression-gate.md)
