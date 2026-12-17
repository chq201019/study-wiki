---
title: "深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「AGENTS.md 与项目规则：模拟前端 R04 实战」补充 运放/电桥模拟前端 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r04", "团队流程与治理", "深化", "analog-frontend"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d16-team-governance/r04-001-agents-md-rules.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘

把「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D16-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 本页信息卡：深化：AGENTS.md 与项目规则…（D16-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D16-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「AGENTS.md 与项目规则：模拟前端 R04 实战」补充 运放/电桥模拟前端 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-001 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D16-deepen-001 · 记录 D16-deepen-001 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D16-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-deepen-001 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D16-deepen-001） · 记录 D16-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D16-deepen-001）；核验日期：2026-12-16 · 记录 D16-deepen-001 |

## 可核验事实清单（10 项）（D16-deepen-001）

- **事实 1：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 2：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 3：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 4：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 5：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 6：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 7：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 8：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2185/4095、Vref 3300 mV 换算约 1760 mV；PWM 周期 3281 tick、占空比 774‰ 对应比较值 2539（D16-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：AGENTS.md 与项目规则…（D16-deepen-001）

面对「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「失败案例与反例复盘：围绕「AGENTS.md 与项目规则：模拟前端 R04 实战」补充 运放…」展开。

若要把本页 agents-md-rules-failure 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（D16-deepen-001）。

记录 D16-deepen-001 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 失败案例与反例复盘：围绕「AGENTS.md 与项目规则：模拟前端 R04 实战」补充 运放… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 agents-md-rules-failure。

## 关键结论与口径（D16-deepen-001）

1. **范围与完成定义。** 处理「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」时先把完成定义落成可执行条件：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；改动范围限定在 运放/电桥模拟前端 的规格、实现、测试与验收证据（D16-deepen-001），不顺手重构无关模块。 记录 D16-deepen-001 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D16-deepen-001）。
2. **输入证据与上下文。** 整理「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP…，按需层只给与 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 agents-md-rules-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…），再引用 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 与 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。 核验口径 D16-deepen-001：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。 步骤记录 D16-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」的通过标准不是“能跑”，而是 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D16-deepen-001）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。 反例记录（D16-deepen-001）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-001） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。 边界记录（D16-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。 复查安排（D16-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。

### 团队规则、所有权与门禁（D16-deepen-001）

```yaml
# R04 团队规则示例（D16-deepen-001）
project_rules:
  agents_md:
    - "先读规格与官方来源，再改代码；一次只改一个目标"
    - "禁止提交密钥、生成二进制与越界重构"
  ownership:
    hardware_drivers: ["@firmware-owner", "@reviewer-2"]
    ci_config: ["@infra-owner"]
  gates:
    - name: build_and_test
      command: "idf.py set-target esp32s3 && idf.py build"
      on_failure: block_merge
    - name: secret_scan
      fail_on_findings: true
    - name: evidence_check
      require: [command_output, diff_summary, risk_review]
  review_sla_hours: 25
```

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-deepen-001） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-deepen-001 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-deepen-001 |

## 检查维度对照：深化：AGENTS.md 与项目规则…（D16-deepen-001）

| 检查维度 | 「深化：AGENTS.md 与项目规则：模拟前端 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-deepen-001） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D16-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-deepen-001 |

## 易错点对照（D16-deepen-001）

1. **误区（D16-deepen-001）：** 在「深化：AGENTS.md 与项目规则：模拟前端 R04…」中把「失败案例与反例复盘：围绕「AGENTS.md 与项目规则：模拟前端 R04…」当口号，没有写成可执行验收标准（D16-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D16-deepen-001）：** 处理「深化：AGENTS.md 与项目规则：模拟前端 R04…」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D16-deepen-001）；**纠正：** 为 D16-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-deepen-001）：** 撰写「深化：AGENTS.md 与项目规则：模拟前端 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-deepen-001）；**纠正：** 回到 D16-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-deepen-001）：** 推进「深化：AGENTS.md 与项目规则：模拟前端 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-deepen-001）；**纠正：** 对 D16-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-deepen-001）：** 交付「深化：AGENTS.md 与项目规则：模拟前端 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-deepen-001）；**纠正：** 为 D16-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D16-deepen-001）

- [ ] 已写明「深化：AGENTS.md 与项目规则：模拟前端 R04…」的范围、禁止项与完成定义（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）

## 深化与延伸（D16-deepen-001）

- R04 基础页：[r04-001-agents-md-rules.md](r04-001-agents-md-rules.md)（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- 同模块关联：[r04-deepen-012-knowledge-retro-evidence.md](r04-deepen-012-knowledge-retro-evidence.md)（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D16-deepen-001）

以下来源用于「深化：AGENTS.md 与项目规则：模拟前端 R04…」口径核对（记录 D16-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）（补充：见「深化：AGENTS.md 与项目规则：模拟前端 R04 实战——失败案例与反例复盘」）
