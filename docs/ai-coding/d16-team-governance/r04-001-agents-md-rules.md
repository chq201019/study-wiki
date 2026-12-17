---
title: "AGENTS.md 与项目规则：模拟前端 R04 实战"
description: "写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r04", "团队流程与治理", "新写", "analog-frontend"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SLSA 供应链框架 · https://slsa.dev/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AGENTS.md 与项目规则：模拟前端 R04 实战

围绕「AGENTS.md 与项目规则：模拟前端 R04 实战」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4…」。 本页记录 D16-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 输入与约束锚点：AGENTS.md 与项目规则…（D16-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D16-new-001 |
| 主题焦点 | 写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D16-new-001 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D16-new-001 · 记录 D16-new-001 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D16-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D16-new-001 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D16-new-001） · 记录 D16-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D16-new-001）；核验日期：2026-12-16 · 记录 D16-new-001 |

## 事实与参数记录（D16-new-001）

- **事实 1：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 3：** STM32G4 内置 OPAMP 可通过 OPAMP_CSR 配置同相/反相/跟随/ PGA 模式并连接内部 ADC 通道（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 4：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 5：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 6：** RP2040 ADC 输入范围 0–3.3 V 左右，超范围需外部衰减或限幅保护（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 7：** 电桥激励 3.3 V、增益 100× 时满量程差分输入约 33 mV（按 3.3 V 输出摆幅计算）（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 8：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2172/4095、Vref 3300 mV 换算约 1750 mV；PWM 周期 3268 tick、占空比 761‰ 对应比较值 2487（D16-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）

## 场景拆解与适用边界：AGENTS.md 与项目规则…（D16-new-001）

本页从工程落地角度拆解「AGENTS.md 与项目规则：模拟前端 R04 实战」，把「写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…。

本页 agents-md-rules 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D16-new-001）。

对 agents-md-rules 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D16-new-001）。

## 操作要点（8 条）（D16-new-001）

1. **范围与完成定义。** 处理「AGENTS.md 与项目规则：模拟前端 R04 实战」时先把完成定义落成可执行条件：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；改动范围限定在 运放/电桥模拟前端 的规格、实现、测试与验收证据（D16-new-001），不顺手重构无关模块。 记录 D16-new-001 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为 运放/电桥模拟前端 的规格、实现、测试与验收证据（D16-new-001）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040… 的版本过滤；与 写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4… 无关的长日志先裁剪成带路径的索引。 本页输入标识 agents-md-rules，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「AGENTS.md 与项目规则：模拟前端 R04 实战」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D16-new-001：参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端（STM32G4… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D16-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「AGENTS.md 与项目规则：模拟前端 R04 实战」的验收把 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）。 通过标准（D16-new-001）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。
6. **失败模式与纠偏。** 最常见失误是把 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 当成小问题跳过，结果在 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。 反例记录（D16-new-001）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。 边界记录（D16-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 OPAMP+ADC / ESP32-S3 ADC… 未退化后再切换并保留回滚路径（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。 复查安排（D16-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）。

### 团队规则、所有权与门禁（D16-new-001）

```yaml
# R04 团队规则示例（D16-new-001）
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

| 治理对象 | 负责人角色 | 门禁/检查 | 证据（D16-new-001） |
| --- | --- | --- | --- |
| 提示/规则文件 | @team-lead | 变更评审+版本号 | 记录 D16-new-001 |
| 硬件驱动 | @firmware-owner | 实测+上板证据 | 评审记录 |
| CI 门禁 | @infra-owner | 构建/测试/密钥扫描 | 流水线日志 |
| 成本与配额 | @budget-owner | 月度对账 | 记录 D16-new-001 |

## 记录与判定表：AGENTS.md 与项目规则…（D16-new-001）

| 检查维度 | 「AGENTS.md 与项目规则：模拟前端 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D16-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D16-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D16-new-001） |
| 风险样例 | 是否覆盖 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D16-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D16-new-001 |

## 反模式提醒（D16-new-001）

1. **误区（D16-new-001）：** 在「AGENTS.md 与项目规则：模拟前端 R04 实战」中把「写清结构、构建、测试、边界与禁止项并被工具读取；结合 运放/电桥模拟前端…」当口号，没有写成可执行验收标准（D16-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D16-new-001）：** 处理「AGENTS.md 与项目规则：模拟前端 R04 实战」时忽略 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 的触发条件，只按顺利路径测试（D16-new-001）；**纠正：** 为 D16-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D16-new-001）：** 撰写「AGENTS.md 与项目规则：模拟前端 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D16-new-001）；**纠正：** 回到 D16-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D16-new-001）：** 推进「AGENTS.md 与项目规则：模拟前端 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D16-new-001）；**纠正：** 对 D16-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D16-new-001）：** 交付「AGENTS.md 与项目规则：模拟前端 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D16-new-001）；**纠正：** 为 D16-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D16-new-001）

- [ ] 已写明「AGENTS.md 与项目规则：模拟前端 R04 实战」的范围、禁止项与完成定义（D16-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已确认关键参数 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已为 输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 准备失败注入或反例检查（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）

## 相关条目（D16-new-001）

- R04 配套深化页：[r04-deepen-001-agents-md-rules-failure.md](r04-deepen-001-agents-md-rules-failure.md)
- R04 配套深化页：[r04-deepen-013-agents-md-rules-workflow.md](r04-deepen-013-agents-md-rules-workflow.md)
- 同模块关联：[r04-008-dod.md](r04-008-dod.md)
- 跨模块阅读 D19：[r04-001-benchmark-taskset.md](../d19-evaluation-improvement/r04-001-benchmark-taskset.md)（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）

## 来源与核验日期（D16-new-001）

以下来源用于「AGENTS.md 与项目规则：模拟前端 R04 实战」口径核对（记录 D16-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）
- SLSA 供应链框架：[https://slsa.dev/](https://slsa.dev/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-001）（补充：见「AGENTS.md 与项目规则：模拟前端 R04 实战」）
