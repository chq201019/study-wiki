---
title: "模拟前端项目评测可复现与结果归档指南"
description: "固定环境、命令、随机种子与结果哈希；结合运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "analog-frontend"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 模拟前端项目评测可复现与结果归档指南

面对「模拟前端项目评测可复现与结果归档指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「固定环境、命令、随机种子与结果哈希；结合运放/电桥模拟前端（STM32G4 OPAMP+ADC /…」展开。本页记录 D19-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…」，核验日期 2026-12-16。

## 工程锚点表：模拟前端项目评测可复现与结果归档指南（D19-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC（运放/电桥模拟前端） · 记录 D19-new-010 |
| 主题焦点 | 固定环境、命令、随机种子与结果哈希；结合运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D19-new-010 |
| 关键参数/锚点 | 电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益 100×，共模落在 ADC 输入范围，采样率 1…；记录 D19-new-010 · 记录 D19-new-010 |
| 寄存器/事实/环境 | STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节 · 记录 D19-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-010 |
| 验收指标 | 零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数；证据可追溯到需求编号与官方手册章节（D19-new-010） · 记录 D19-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册 ADC 章节；核验日期 2026-12-16（D19-new-010）；核验日期：2026-12-16 · 记录 D19-new-010 |

## 核验事实列表（D19-new-010）

- **事实 1：** RC 抗混叠截止频率可按采样率/10 取 100 Hz（采样 1 kSPS 场景）（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 2：** 两点标定用零点与满量程原始码计算增益与偏置，避免把未校准值当测量值（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 3：** 差分输入需保证共模电平在运放与 ADC 允许范围内，否则输出饱和（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 4：** 源阻抗与 ADC 采样保持时间匹配，必要时加缓冲运放降低驱动阻抗（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 6：** STM32G4 内置 OPAMP 可通过 OPAMP_CSR 配置同相/反相/跟随/ PGA 模式并连接内部 ADC 通道（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 7：** STM32G4 ADC 参考电压与 VDDA 共节点时，测量精度受 VDDA 噪声与漂移影响（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 8：** ESP32-S3 ADC oneshot 文档提供衰减档位与校准，适合电桥放大后的单端信号采样（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 195/4095、Vref 3300 mV 换算约 157 mV；PWM 周期 1195 tick、占空比 295‰ 对应比较值 353（D19-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）

## 场景拆解与适用边界：模拟前端项目评测可复现与结果归档指南（D19-new-010）

「模拟前端项目评测可复现与结果归档指南」面向需要交付结果的读者：读完应能说清对象 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…、关键参数电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 与如何证明结果正确。

本页 repro-archive 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及固定环境、命令、随机种子与结果哈希；结合运放/电桥模拟前端（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D19-new-010）。

场景补充（repro-archive）：对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D19-new-010） 记录（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）。

## 交付要点（8 条）（D19-new-010）

1. **范围与完成定义。** 处理「模拟前端项目评测可复现与结果归档指南」时先把完成定义落成可执行条件：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；改动范围限定在运放/电桥模拟前端的规格、实现、测试与验收证据（D19-new-010），不顺手重构无关模块。记录 D19-new-010 的对象为 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040…，范围为运放/电桥模拟前端的规格、实现、测试与验收证据（D19-new-010）。
2. **输入证据与上下文。** 整理「模拟前端项目评测可复现与结果归档指南」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP…，按需层只给与电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 repro-archive，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；寄存器/配置项按 STM32G4 OPAMP_CSR 与 ADC 通道配置、内部 PGA 增益；外部仪表放大器增益电阻与基准；手册依据：STM32G4 RM0440 OPAMP… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「模拟前端项目评测可复现与结果归档指南」）。核验口径 D19-new-010：参数电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…；电桥激励 3.3 V 或 5 V，增益…；手册依据 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「模拟前端项目评测可复现与结果归档指南」）。步骤记录 D19-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「模拟前端项目评测可复现与结果归档指南」的通过标准不是“能跑”，而是零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D19-new-010）：零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（运放/电桥模拟前端）（补充：见「模拟前端项目评测可复现与结果归档指南」）。
6. **失败模式与纠偏。** 最常见失误是把输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化当成小问题跳过，结果在 STM32G4 OPAMP+ADC / ESP32-S3 ADC / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「模拟前端项目评测可复现与结果归档指南」）。反例记录（D19-new-010）：输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「模拟前端项目评测可复现与结果归档指南」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D19-new-010） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「模拟前端项目评测可复现与结果归档指南」）。边界记录（D19-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）。复查安排（D19-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 OPAMP/ADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；RP2040 数据手册…（补充：见「模拟前端项目评测可复现与结果归档指南」）。

### 评测样例与评分表（D19-new-010）

```yaml
#  评测任务样例（D19-new-010）
eval_id: 
task: "固定环境、命令、随机种子与结果哈希；结合 运放/电桥模拟前端（STM32G4 OPAMP+ADC / ESP32-S3…"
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
    - "输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-010） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-010 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-010 |

## 风险矩阵：模拟前端项目评测可复现与结果归档指南（D19-new-010）

| 检查维度 | 「模拟前端项目评测可复现与结果归档指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-010） |
| 风险样例 | 是否覆盖输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化 | 反例、日志或测试用例 | 记录 D19-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-010 |

## 易错点对照（D19-new-010）

1. **误区（D19-new-010）：** 在「模拟前端项目评测可复现与结果归档指南」中把「固定环境、命令、随机种子与结果哈希；结合运放/电桥模拟前端（STM32G4…」当口号，没有写成可执行验收标准（D19-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过零点/满量程两点标定、增益与偏置误差、共模变化与电源抑制，保存未校准原始值与标定系数…，留档输出与未覆盖边界。
2. **误区（D19-new-010）：** 处理「模拟前端项目评测可复现与结果归档指南」时忽略输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化的触发条件，只按顺利路径测试（D19-new-010）；**纠正：** 为 D19-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-010）：** 撰写「模拟前端项目评测可复现与结果归档指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-010）；**纠正：** 回到 D19-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-010）：** 推进「模拟前端项目评测可复现与结果归档指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-010）；**纠正：** 对 D19-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-010）：** 交付「模拟前端项目评测可复现与结果归档指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-010）；**纠正：** 为 D19-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D19-new-010）

- [ ] 已写明「模拟前端项目评测可复现与结果归档指南」的范围、禁止项与完成定义（D19-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已确认关键参数电桥/分流器差分输入 VINP/VINN/VOUT、基准与屏蔽地、RC 抗混叠网络…… 与 STM32G4 OPAMP+ADC / ESP32-S3… 实际版本一致（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已为输入超出共模范围、源阻抗过高、地环路与屏蔽不当、标定系数未持久化准备失败注入或反例检查（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）

## 参考与互链（D19-new-010）

- 配套深化页：[r04-deepen-010-repro-archive-handoff.md](r04-deepen-010-repro-archive-handoff.md)
- 同模块关联：[r04-008-judge-bias.md](r04-008-judge-bias.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「模拟前端项目评测可复现与结果归档指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「模拟前端项目评测可复现与结果归档指南」）

## 来源与核验日期（D19-new-010）

以下来源用于「模拟前端项目评测可复现与结果归档指南」口径核对（记录 D19-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-010）（补充：见「模拟前端项目评测可复现与结果归档指南」）

---

**上一篇**：[专题：成本调整后评测（电池充电）](./r04-009-cost-in-eval.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件驱动领域评测任务：上电时序实战](./r04-011-firmware-domain-eval.md)
