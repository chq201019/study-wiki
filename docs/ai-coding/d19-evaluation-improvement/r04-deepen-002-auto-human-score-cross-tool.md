---
title: "深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比"
description: "跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "buck-power"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r04-002-auto-human-score.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel Regulator 子系统文档 · https://docs.kernel.org/power/regulator/overview.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比

这是一页可以照着执行的「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。本页记录 D19-deepen-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序…」，核验日期 2026-12-16。

## 事实速查表：深化：Buck/LDO 电源树与纹波…（D19-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040 PLL+稳压（Buck/LDO 电源树与纹波） · 记录 D19-deepen-002 |
| 主题焦点 | 跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck/LDO 电源树与纹波场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-002 |
| 关键参数/锚点 | VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz、软启动 5 ms、负载瞬态恢复 <200 µs、输出纹波目标…；记录 D19-deepen-002 · 记录 D19-deepen-002 |
| 寄存器/事实/环境 | STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH 与 VREG 配置；手册依据：STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040… · 记录 D19-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-002 |
| 验收指标 | 空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路；证据可追溯到需求编号与官方手册章节（D19-deepen-002） · 记录 D19-deepen-002 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040 数据手册电源章节；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-002 |

## 本页事实清单（D19-deepen-002）

- **事实 1：** Buck 占空比近似 D=Vout/(Vin×η)，500 kHz 开关频率对应周期 2 µs（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 2：** 软启动目标 5 ms，可限制输入浪涌电流与输出过冲（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 3：** 输出纹波目标 <50 mVpp，需用短地弹簧与 20 MHz 带宽限制测量并记录条件（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 4：** 反馈分压电阻选 1% 精度并核算静态功耗，前馈电容按环路稳定性验证（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x、RP2040 数据手册与 Linux 6.x 文档（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 6：** STM32G4 PWR_CR1 控制调压器输出档位与低功耗模式，PWR_SCR 提供状态标志（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 7：** STM32G4 RCC_CR/PLLCFGR 配置 HSE/HSI、PLL 倍频与系统时钟源（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出 Active/Modem-sleep/Light-sleep/Deep-sleep 模式与唤醒源（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1213/4095、Vref 3300 mV 换算约 977 mV；PWM 周期 2405 tick、占空比 694‰ 对应比较值 1669（D19-deepen-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）

## 场景拆解与适用边界：深化：Buck/LDO 电源树与纹波…（D19-deepen-002）

本页从工程落地角度拆解「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」，把「跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck…。若出现反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹，停止叠加补丁，回到最小复现并对照官方来源修正（auto-human-score-cross-tool）。

若本页 auto-human-score-cross-tool 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D19-deepen-002 中写明旧结论、新结论与复查日期。

## 实践要点速览（D19-deepen-002）

1. **范围与完成定义。** 「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的第一项约束是写清目标与禁止项：只围绕跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D19-deepen-002 的对象为 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040…，范围为 Buck/LDO 电源树与纹波的规格、实现、测试与验收证据（D19-deepen-002）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RCC / ESP32-S3 PMU / RP2040… 的版本过滤；与跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck… 无关的长日志先裁剪成带路径的索引。本页输入标识 auto-human-score-cross-tool，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 PWR_CR1/PWR_SCR 与 RCC_CR/PLLCFGR；ESP-IDF 电源管理配置；RP2040 PLL_SYS/PLL_PERIPH… 核对复位值与写后读回（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）。核验口径 D19-deepen-002：参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻、续流或同步…；开关频率约 500 kHz…；手册依据 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…。
4. **执行步骤与复现。** 落地「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D19-deepen-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的通过标准不是“能跑”，而是空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D19-deepen-002）：空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET 时序，注入输入跌落与输出短路…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（Buck/LDO…（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）。
6. **失败模式与纠偏。** 「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的风险清单至少包含反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D19-deepen-002）：反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高、上电浪涌与地弹；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D19-deepen-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）。
8. **归档复查与迁移。** 交付后写清「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的适用边界、跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D19-deepen-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RCC 章节；ESP-IDF ESP32-S3 电源与 Sleep Modes 文档；RP2040…（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）。

### 评测样例与评分表（D19-deepen-002）

```yaml
#  评测任务样例（D19-deepen-002）
eval_id: 
task: "跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」补充 Buck/LDO 电源树与纹波…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-002） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-002 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-002 |

## 证据与判定表：深化：Buck/LDO 电源树与纹波…（D19-deepen-002）

| 检查维度 | 「深化：Buck/LDO 电源树与纹波场景下的自动评分与人…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-002） |
| 风险样例 | 是否覆盖反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… | 反例、日志或测试用例 | 记录 D19-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-002 |

## 反模式提醒（D19-deepen-002）

1. **误区（D19-deepen-002）：** 在「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分—…」中把「跨工具对比：围绕「Buck/LDO 电源树与纹波场景下的自动评分与人工评分」…」当口号，没有写成可执行验收标准（D19-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过空载/半载/满载测效率与输出纹波，逻辑分析仪抓 VIN→3V3→1V2→RESET…，留档输出与未覆盖边界。
2. **误区（D19-deepen-002）：** 处理「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分—…」时忽略反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 的触发条件，只按顺利路径测试（D19-deepen-002）；**纠正：** 为 D19-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-002）：** 撰写「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分—…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-002）；**纠正：** 回到 D19-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-002）：** 推进「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分—…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-002）；**纠正：** 对 D19-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-002）：** 交付「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分—…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-002）；**纠正：** 为 D19-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D19-deepen-002）

- [ ] 已写明「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」的范围、禁止项与完成定义（D19-deepen-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已确认关键参数 VIN/EN/FB/SW 节点、电感与输入输出电容、误差 1% 反馈分压电阻… 与 STM32G4 PWR/RCC / ESP32-S3 PMU… 实际版本一致（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已为反馈电阻或前馈电容选错、电感饱和、输入电容 ESR 过高… 准备失败注入或反例检查（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）

## 相关页面（D19-deepen-002）

- 基础页：[r04-002-auto-human-score.md](r04-002-auto-human-score.md)
- 同模块关联：[r04-deepen-001-benchmark-taskset-failure.md](r04-deepen-001-benchmark-taskset-failure.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）

## 来源与核验日期（D19-deepen-002）

以下来源用于「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评…」口径核对（记录 D19-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- Linux Kernel Regulator 子系统文档：[https://docs.kernel.org/power/regulator/overview.html](https://docs.kernel.org/power/regulator/overview.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-002）（补充：见「深化：Buck/LDO 电源树与纹波场景下的自动评分与人工评分——跨工具对比」）

---

**上一篇**：[任务集与基准设计：上电时序实战——失败案例与反例复盘](./r04-deepen-001-benchmark-taskset-failure.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[回归测试与门禁——面向电机编码器的操作与验收——团队落地与评审清单](./r04-deepen-003-regression-gate-team.md)
