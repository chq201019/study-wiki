---
title: "DAC 波形与滤波输出场景下的离线索引与增量更新"
description: "离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "dac-waveform"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# DAC 波形与滤波输出场景下的离线索引与增量更新

本页从工程落地角度拆解「DAC 波形与滤波输出场景下的离线索引与增量更新」，把「离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA /…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…。本页记录 D10-new-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：DAC 波形与滤波输出场景下的离线索…（D10-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D10-new-007 |
| 主题焦点 | 离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据 · 记录 D10-new-007 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D10-new-007 · 记录 D10-new-007 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D10-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-007 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D10-new-007） · 记录 D10-new-007 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D10-new-007）；核验日期：2026-12-16 · 记录 D10-new-007 |

## 数据与来源事实（D10-new-007）

- **事实 1：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 2：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 3：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 5：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 6：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 7：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 8：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 796/4095、Vref 3300 mV 换算约 641 mV；PWM 周期 1796 tick、占空比 896‰ 对应比较值 1609（D10-new-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）

## 场景拆解与适用边界：DAC 波形与滤波输出场景下的离线索…（D10-new-007）

「DAC 波形与滤波输出场景下的离线索引与增量更新」面向需要交付结果的读者：读完应能说清对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…、关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与如何证明结果正确。

若要把本页 offline-incremental 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D10-new-007）。

页面 D10-new-007 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 796/4095、Vref 3300 mV → 641 mV；周期 1796 tick、占空比 896‰ → 比较值 1609；996 mA 经 56 mΩ 检流 → 557 mV；输入 1696 token、输出 996 token 按 0.30/1.20 美元每百万 token 估算 \$0.001704。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。

## 方法要点（8 条）（D10-new-007）

1. **范围与完成定义。** 把「DAC 波形与滤波输出场景下的离线索引与增量更新」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D10-new-007 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出的规格、实现、测试与验收证据（D10-new-007）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。本页输入标识 offline-incremental，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；寄存器/配置项按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。核验口径 D10-new-007：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 执行「DAC 波形与滤波输出场景下的离线索引与增量更新」时先把离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出（STM32G4… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D10-new-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。通过标准（D10-new-007）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。
6. **失败模式与纠偏。** 重点检查查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。反例记录（D10-new-007）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。边界记录（D10-new-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。
8. **归档复查与迁移。** 交付后写清「DAC 波形与滤波输出场景下的离线索引与增量更新」的适用边界、离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出（STM32G4… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D10-new-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）。

### RAG 索引与引用策略（D10-new-007）

```yaml
#  RAG 配置（D10-new-007）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'dac-waveform' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-007） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-007） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 风险与证据矩阵：DAC 波形与滤波输出场景下的离线索…（D10-new-007）

| 检查维度 | 「DAC 波形与滤波输出场景下的离线索引与增量更新」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-007） |
| 风险样例 | 是否覆盖查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D10-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-007 |

## 易错点对照（D10-new-007）

1. **误区（D10-new-007）：** 在「DAC 波形与滤波输出场景下的离线索引与增量更新」中把「离线构建与增量更新索引并记录文档哈希；结合 DAC 波形与滤波输出…」当口号，没有写成可执行验收标准（D10-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D10-new-007）：** 处理「DAC 波形与滤波输出场景下的离线索引与增量更新」时忽略查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D10-new-007）；**纠正：** 为 D10-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-007）：** 撰写「DAC 波形与滤波输出场景下的离线索引与增量更新」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-new-007）；**纠正：** 回到 D10-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-007）：** 推进「DAC 波形与滤波输出场景下的离线索引与增量更新」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-007）；**纠正：** 对 D10-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-007）：** 交付「DAC 波形与滤波输出场景下的离线索引与增量更新」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-007）；**纠正：** 为 D10-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D10-new-007）

- [ ] 已写明「DAC 波形与滤波输出场景下的离线索引与增量更新」的范围、禁止项与完成定义（D10-new-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已为查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）

## 关联阅读（D10-new-007）

- 配套深化页：[r04-deepen-007-offline-incremental-cost.md](r04-deepen-007-offline-incremental-cost.md)
- 同模块关联：[r04-005-citation-page.md](r04-005-citation-page.md)（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）

## 来源与核验日期（D10-new-007）

以下来源用于「DAC 波形与滤波输出场景下的离线索引与增量更新」口径核对（记录 D10-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）（补充：见「DAC 波形与滤波输出场景下的离线索引与增量更新」）

---

**上一篇**：[数据手册表格 RAG 与寄存器解析：电机编码器实战](./r04-006-datasheet-table-rag.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RAG 防幻觉与拒答——面向PWM 死区的操作与验收](./r04-008-abstain-no-evidence.md)
