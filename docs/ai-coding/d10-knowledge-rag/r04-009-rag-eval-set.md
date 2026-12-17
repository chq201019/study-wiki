---
title: "R04 专题：RAG 评测集与指标（电量计均衡）"
description: "用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d10", "round/r04", "知识库与 RAG", "新写", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：RAG 评测集与指标（电量计均衡）

本页处理「R04 专题：RAG 评测集与指标（电量计均衡）」中的具体环节——「用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840 SAADC /…」，所有建议都落到命令、表格、代码块或检查项上。 本页记录 D10-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 场景锚点与输入事实：R04 专题：RAG 评测集与指标…（D10-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D10-new-009 |
| 主题焦点 | 用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据 · 记录 D10-new-009 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D10-new-009 · 记录 D10-new-009 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D10-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-009 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D10-new-009） · 记录 D10-new-009 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D10-new-009 |

## 具体事实（10 项）（D10-new-009）

- **事实 1：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 2：** STM32G4 OPAMP 可组成差分/跟随放大，ADC 负责采集检流与电芯分压（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 3：** ESP32-S3 ADC1 可周期采样电芯分压与 NTC 电压，需注意输入衰减与校准（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 4：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 5：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 6：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 7：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 8：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 990/4095、Vref 3300 mV 换算约 797 mV；PWM 周期 1990 tick、占空比 289‰ 对应比较值 575（D10-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）

## 场景拆解与适用边界：R04 专题：RAG 评测集与指标…（D10-new-009）

面对「R04 专题：RAG 评测集与指标（电量计均衡）」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840…」展开。

本页 rag-eval-set 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840… 的寄存器、时序或电气参数必须回到 nRF52840 产品规格书 核对并标注验证方式（D10-new-009）。

若本页 rag-eval-set 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 nRF52840 产品规格书 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D10-new-009 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D10-new-009）

1. **范围与完成定义。** 处理「R04 专题：RAG 评测集与指标（电量计均衡）」时先把完成定义落成可执行条件：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；改动范围限定在 电量计与电池均衡 的规格、实现、测试与验收证据（D10-new-009），不顺手重构无关模块。 记录 D10-new-009 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D10-new-009）。
2. **输入证据与上下文。** 把 nRF52840 产品规格书 的官方章节与本地命令输出放在同一证据目录，按 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 的版本过滤；与 用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840… 无关的长日志先裁剪成带路径的索引。 本页输入标识 rag-eval-set，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 核对复位值与写后读回（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。 核验口径 D10-new-009：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「R04 专题：RAG 评测集与指标（电量计均衡）」时先把 用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡（nRF52840… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D10-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。 通过标准（D10-new-009）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 nRF52840 产品规格书 核对版本（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。 反例记录（D10-new-009）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「R04 专题：RAG 评测集与指标（电量计均衡）」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D10-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。 复查安排（D10-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）。

### RAG 索引与引用策略（D10-new-009）

```yaml
# R04 RAG 配置（D10-new-009）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'bms-gauge' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-009） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-009） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 核对矩阵：R04 专题：RAG 评测集与指标…（D10-new-009）

| 检查维度 | 「R04 专题：RAG 评测集与指标（电量计均衡）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-009） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-009） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D10-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-009 |

## 常见误区（D10-new-009）

1. **误区（D10-new-009）：** 在「R04 专题：RAG 评测集与指标（电量计均衡）」中把「用黄金问答集评估召回率、引用正确率与拒答率；结合 电量计与电池均衡…」当口号，没有写成可执行验收标准（D10-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D10-new-009）：** 处理「R04 专题：RAG 评测集与指标（电量计均衡）」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D10-new-009）；**纠正：** 为 D10-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-009）：** 撰写「R04 专题：RAG 评测集与指标（电量计均衡）」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D10-new-009）；**纠正：** 回到 D10-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-009）：** 推进「R04 专题：RAG 评测集与指标（电量计均衡）」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-009）；**纠正：** 对 D10-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-009）：** 交付「R04 专题：RAG 评测集与指标（电量计均衡）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-009）；**纠正：** 为 D10-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D10-new-009）

- [ ] 已写明「R04 专题：RAG 评测集与指标（电量计均衡）」的范围、禁止项与完成定义（D10-new-009）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）

## 延伸阅读（D10-new-009）

- R04 配套深化页：[r04-deepen-009-rag-eval-set-version.md](r04-deepen-009-rag-eval-set-version.md)
- 同模块关联：[r04-012-schematic-net-rag.md](r04-012-schematic-net-rag.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）

## 来源与核验日期（D10-new-009）

以下来源用于「R04 专题：RAG 评测集与指标（电量计均衡）」口径核对（记录 D10-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-009）（补充：见「R04 专题：RAG 评测集与指标（电量计均衡）」）
