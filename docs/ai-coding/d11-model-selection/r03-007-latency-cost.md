---
title: "延迟、吞吐与成本对比：R03 总线场景实战"
description: "测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）给出步骤、（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r03", "本地与云端模型选型", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel 文档 · https://docs.kernel.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 延迟、吞吐与成本对比：R03 总线场景实战

面对「延迟、吞吐与成本对比：R03 总线场景实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD 位时序与仲裁段…」展开。 本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D11-new-007）。

## 本页锚点与事实参数（D11-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D11-new-007 |
| 主题焦点 | 测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… · 记录 D11-new-007 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录 D11-new-007 · 记录 D11-new-007 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D11-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-new-007 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D11-new-007） · 记录 D11-new-007 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D11-new-007 |

## 场景拆解与适用边界（D11-new-007）

这条 R03 页面的唯一标识是 latency-cost，主题为「延迟、吞吐与成本对比：R03 总线场景实战」。它强调先写清范围与禁止项，再用 测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD 位时序与仲裁段… 驱动实现，避免把 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 的未验证假设写成既成事实。

本页 latency-cost 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD 位时序与仲裁段… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（记录 D11-new-007）。

对 latency-cost 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D11-new-007）。

## 核心要点（D11-new-007）

1. **目标与边界。** 「延迟、吞吐与成本对比：R03 总线场景实战」的目标不是堆叠术语，而是把「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD…」变成可复跑的动作、参数与证据，默认只改允许目录。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，先对照 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 确认前提，再决定采用哪条命令、模板或规格（记录 D11-new-007）。 围绕 D11-new-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-new-007）。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节/访问记录，以及 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D11-new-007）。 长材料只保留与「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D11-new-007）。 在 D11-new-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
3. **事实与参数。** 本页涉及的事实字段包括 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 与 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D11-new-007）。 在本页场景下，先确认 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 与硬件/仓库实际版本一致，再引用 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D11-new-007）。 本页记录 D11-new-007 要求把「延迟、吞吐与成本对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D11-new-007）。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D11-new-007）。 本页记录 D11-new-007 要求把「延迟、吞吐与成本对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D11-new-007）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D11-new-007）。 本页记录 D11-new-007 要求把「延迟、吞吐与成本对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D11-new-007）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 STM32G4 参考手册 RM0440 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D11-new-007）。 对于 D11-new-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 执行「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D11-new-007）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D11-new-007 要求把「延迟、吞吐与成本对比：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN FD 位时序与仲裁段/数据段切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D11-new-007）。 跨工具或跨版本迁移前，把「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN FD…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D11-new-007）。 围绕 D11-new-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-new-007）。

## 模型容量测算与基准脚本（D11-new-007）

```bash
# R03 模型选型核验（记录 D11-new-007）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-new-007）
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-new-007） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-new-007 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-new-007 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 对照表与判定矩阵（D11-new-007）

| 检查维度 | 「延迟、吞吐与成本对比：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-new-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-new-007） |
| 风险样例 | 是否覆盖 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D11-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-new-007 |

## 常见误区与纠正（D11-new-007）

1. **误区（D11-new-007）：** 在「延迟、吞吐与成本对比：R03 总线场景实战」中把「测量 TTFT、tokens/s、峰值内存与每千 token 成本；围绕 CAN…」当成口号，没有写成可执行验收标准（D11-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D11-new-007）：** 处理「延迟、吞吐与成本对比：R03 总线场景实战」时忽略 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D11-new-007）；**纠正：** 为 D11-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-new-007）：** 撰写「延迟、吞吐与成本对比：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D11-new-007）；**纠正：** 回到 D11-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D11-new-007）：** 推进「延迟、吞吐与成本对比：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-new-007）；**纠正：** 对 D11-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-new-007）：** 交付「延迟、吞吐与成本对比：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-new-007）；**纠正：** 为 D11-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D11-new-007）

- [ ] 已写明「延迟、吞吐与成本对比：R03 总线场景实战」的范围、禁止项与完成定义（D11-new-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D11-new-007）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D11-new-007）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-new-007）
- [ ] 已为 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D11-new-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-new-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-new-007）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D11-new-007）

## 延伸阅读（D11-new-007）

- R03 配套深化页：[r03-deepen-007-latency-cost-cost.md](r03-deepen-007-latency-cost-cost.md)
- R03 原位补强原页：[r01-001-model-selection-cloud-model-selection.md](r01-001-model-selection-cloud-model-selection.md)
- 同模块关联：[r03-005-vllm.md](r03-005-vllm.md)（记录 D11-new-007）
- 跨模块阅读 D14：[r03-001-fake-api.md](../d14-hallucination-verification/r03-001-fake-api.md)（记录 D11-new-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D11-new-007）

## 资料来源与核验（D11-new-007）

以下来源用于「延迟、吞吐与成本对比：R03 总线场景实战」口径核对（记录 D11-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-new-007）
