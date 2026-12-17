---
title: "云端模型选型与合规：R03 总线场景实战"
description: "按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r03", "本地与云端模型选型", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 云端模型选型与合规：R03 总线场景实战

把「云端模型选型与合规：R03 总线场景实战」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D11-new-010）。

## 本页事实速查（D11-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D11-new-010 |
| 主题焦点 | 按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）给出步骤、模板、反例与验收证据 · 记录 D11-new-010 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录 D11-new-010 · 记录 D11-new-010 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D11-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-new-010 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D11-new-010） · 记录 D11-new-010 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-new-010 |

## 场景拆解与适用边界（D11-new-010）

在标识 cloud-select 的 R03 记录中，我们围绕「云端模型选型与合规：R03 总线场景实战」给出一条可复跑路径：先固定 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 的版本，再把 按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列（STM32G4… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 cloud-select 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列（STM32G4… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档 核对并标注验证方式（记录 D11-new-010）。

对 cloud-select 的后续维护：关注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本更新与条款变化，定期检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D11-new-010）。

## 关键要点与操作口径（D11-new-010）

1. **目标与边界。** 围绕「云端模型选型与合规：R03 总线场景实战」，本页把「按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D11-new-010），不顺手改写无关模块。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，先对照 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 确认前提，再决定采用哪条命令、模板或规格（记录 D11-new-010）。 在 D11-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D11-new-010）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节/访问记录，以及 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D11-new-010）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列…」直接相关的片段。 在 D11-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D11-new-010）。
3. **事实与参数。** 参数侧先记录 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…；涉及寄存器或配置字段时按 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D11-new-010）。 涉及 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 的运行环境与版本前提（ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D11-new-010）。 围绕 D11-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-new-010）。
4. **执行与步骤。** 落地「云端模型选型与合规：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D11-new-010）。 对于 D11-new-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D11-new-010）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D11-new-010）。 本页记录 D11-new-010 要求把「云端模型选型与合规：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D11-new-010）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D11-new-010）。 本页记录 D11-new-010 要求把「云端模型选型与合规：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「云端模型选型与合规：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D11-new-010）。 在 D11-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D11-new-010）。
8. **复盘与迁移。** 复盘「按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN 验收过滤器与接收队列…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 是否退化，再决定是否迁移并更新来源日期（记录 D11-new-010）。 围绕 D11-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-new-010）。

## 模型容量测算与基准脚本（D11-new-010）

```bash
# R03 模型选型核验（记录 D11-new-010）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-new-010）
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-new-010） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-new-010 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-new-010 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 检查维度对照表（D11-new-010）

| 检查维度 | 「云端模型选型与合规：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-new-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-new-010） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D11-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-new-010 |

## 反模式与修正（D11-new-010）

1. **误区（D11-new-010）：** 在「云端模型选型与合规：R03 总线场景实战」中把「按上下文、价格、数据条款、区域与 SLA 选择云端模型；围绕 CAN…」当成口号，没有写成可执行验收标准（D11-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D11-new-010）：** 处理「云端模型选型与合规：R03 总线场景实战」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D11-new-010）；**纠正：** 为 D11-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-new-010）：** 撰写「云端模型选型与合规：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D11-new-010）；**纠正：** 回到 D11-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D11-new-010）：** 推进「云端模型选型与合规：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-new-010）；**纠正：** 对 D11-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-new-010）：** 交付「云端模型选型与合规：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-new-010）；**纠正：** 为 D11-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D11-new-010）

- [ ] 已写明「云端模型选型与合规：R03 总线场景实战」的范围、禁止项与完成定义（D11-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D11-new-010）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D11-new-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-new-010）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D11-new-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-new-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-new-010）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D11-new-010）

## 相关页面与深化（D11-new-010）

- 同模块关联：[r03-005-vllm.md](r03-005-vllm.md)（记录 D11-new-010）
- 跨模块阅读 D14：[r03-001-fake-api.md](../d14-hallucination-verification/r03-001-fake-api.md)（记录 D11-new-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D11-new-010）

## 来源核验（D11-new-010）

以下来源用于「云端模型选型与合规：R03 总线场景实战」口径核对（记录 D11-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-010）
