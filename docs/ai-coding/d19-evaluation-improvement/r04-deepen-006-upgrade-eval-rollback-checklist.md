---
title: "深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "深化", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d19-evaluation-improvement/r04-006-upgrade-eval-rollback.md"
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁

用「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。 本页记录 D19-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：升级后再评测与回滚：电量计均衡…（D19-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D19-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-006 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D19-deepen-006 · 记录 D19-deepen-006 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D19-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-006 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D19-deepen-006） · 记录 D19-deepen-006 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-006 |

## 具体事实（10 项）（D19-deepen-006）

- **事实 1：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 2：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 3：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 4：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 5：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 6：** 多串电芯电压范围示例 2.0–4.5 V，超出范围应报错而不是静默截断（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 7：** 文档核验日期 2026-12-16，适用 nRF52840 PS、STM32G4 RM0440、ESP-IDF v5.x 与 Linux 6.x hwmon 文档（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 8：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1601/4095、Vref 3300 mV 换算约 1290 mV；PWM 周期 2793 tick、占空比 281‰ 对应比较值 785（D19-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）

## 场景拆解与适用边界：深化：升级后再评测与回滚：电量计均衡…（D19-deepen-006）

面对「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充…」展开。

记录 D19-deepen-006 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-006）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

若本页 upgrade-eval-rollback-checklist 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 nRF52840 产品规格书 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D19-deepen-006 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D19-deepen-006）

1. **范围与完成定义。** 「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」的第一项约束是写清目标与禁止项：只围绕 检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D19-deepen-006 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D19-deepen-006）。
2. **输入证据与上下文。** 整理「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节…，按需层只给与 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 upgrade-eval-rollback-checklist，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 核对复位值与写后读回（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。 核验口径 D19-deepen-006：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D19-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 nRF52840 SAADC / STM32G4…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。 通过标准（D19-deepen-006）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 nRF52840 产品规格书 核对版本（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。 反例记录（D19-deepen-006）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。 边界记录（D19-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。 复查安排（D19-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）。

### 评测样例与评分表（D19-deepen-006）

```yaml
# R04 评测任务样例（D19-deepen-006）
eval_id: R04-D19-006
task: "检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充 电量计与电池均衡 场景的失败证据、对比维度…"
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
    - "检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-006） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-006 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-006 |

## 核对矩阵：深化：升级后再评测与回滚：电量计均衡…（D19-deepen-006）

| 检查维度 | 「深化：升级后再评测与回滚：电量计均衡 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-006） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-006） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D19-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-006 |

## 失败样例（D19-deepen-006）

1. **误区（D19-deepen-006）：** 在「深化：升级后再评测与回滚：电量计均衡 R04…」中把「检查清单与验收门禁：围绕「升级后再评测与回滚：电量计均衡 R04 实战」补充…」当口号，没有写成可执行验收标准（D19-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D19-deepen-006）：** 处理「深化：升级后再评测与回滚：电量计均衡 R04…」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D19-deepen-006）；**纠正：** 为 D19-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-006）：** 撰写「深化：升级后再评测与回滚：电量计均衡 R04…」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D19-deepen-006）；**纠正：** 回到 D19-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-006）：** 推进「深化：升级后再评测与回滚：电量计均衡 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-006）；**纠正：** 对 D19-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-006）：** 交付「深化：升级后再评测与回滚：电量计均衡 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-006）；**纠正：** 为 D19-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D19-deepen-006）

- [ ] 已写明「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」的范围、禁止项与完成定义（D19-deepen-006）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）

## 延伸阅读（D19-deepen-006）

- R04 基础页：[r04-006-upgrade-eval-rollback.md](r04-006-upgrade-eval-rollback.md)
- 同模块关联：[r04-deepen-002-auto-human-score-cross-tool.md](r04-deepen-002-auto-human-score-cross-tool.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）

## 来源与核验日期（D19-deepen-006）

以下来源用于「深化：升级后再评测与回滚：电量计均衡 R04…」口径核对（记录 D19-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-006）（补充：见「深化：升级后再评测与回滚：电量计均衡 R04 实战——检查清单与验收门禁」）
