---
title: "深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d11", "round/r03", "本地与云端模型选型", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d11-model-selection/r03-006-sizing.md"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Ollama 文档 · https://docs.ollama.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "vLLM 文档 · https://docs.vllm.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁

把「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。 本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D11-deepen-006）。

## 本页锚点与事实参数（D11-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D11-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D11-deepen-006 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D11-deepen-006 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D11-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D11-deepen-006 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D11-deepen-006） · 记录 D11-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D11-deepen-006…；核验日期：2026-12-16 · 记录 D11-deepen-006 |

## 场景拆解与适用边界（D11-deepen-006）

sizing-checklist 页面（D11-deepen-006）回答的核心问题是：如何把「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收）、准备 ESP-IDF ESP32-S3 UART 文档 章节、记录命令与 diff，以及把 检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据、对比维度… 纳入清单。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D11-deepen-006）。对 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 而言，特别要检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D11-deepen-006）。

对 sizing-checklist 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档 的版本更新与条款变化，定期检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D11-deepen-006）。

## 核心要点（D11-deepen-006）

1. **目标与边界。** 「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」的目标不是堆叠术语，而是把「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），所有结论都要落到 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D11-deepen-006）。 本页记录 D11-deepen-006 要求把「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 UART 文档 的版本/章节/访问记录，以及 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D11-deepen-006）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」的每次判断都能回溯到原始证据。 对于 D11-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D11-deepen-006）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D11-deepen-006）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D11-deepen-006。 对于 D11-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D11-deepen-006）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART DMA 与环形缓冲接收 的规格、任务拆解、实现与验收证据（D11-deepen-006）」的原始目标重新拆分。 对于 D11-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D11-deepen-006）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D11-deepen-006）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D11-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-deepen-006）。
6. **风险与反例。** 风险侧重点检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D11-deepen-006）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据…」补一条回归用例。 对于 D11-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D11-deepen-006）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-006）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 在 D11-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D11-deepen-006）。 跨工具或跨版本迁移前，把「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03 总线场景实战」补充失败证据…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 围绕 D11-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D11-deepen-006）。

## 模型容量测算与基准脚本（D11-deepen-006）

```bash
# R03 模型选型核验（记录 D11-deepen-006）
# 1) 查看本机资源与已安装模型
nproc; free -h; nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv 2>/dev/null || true
ollama list 2>/dev/null || true
# 2) 固定任务集与上下文长度，记录 TTFT、tokens/s、峰值内存
idf.py set-target esp32s3 && idf.py build
# 3) 预算口径：评审工时、回归测试时间与代理上下文 token 预算（D11-deepen-006）
```

| 选型维度 | 本地/云端核对项 | 估算口径 | 证据（D11-deepen-006） |
| --- | --- | --- | --- |
| 内存/显存 | 权重 + KV cache + 运行时开销 | 参数量×量化位宽/8 + cache | 记录 D11-deepen-006 |
| 延迟 | TTFT 与 tokens/s | 固定 10 个任务重复 3 次 | 均值/最大值 |
| 成本 | GPU 小时或每百万 token | 按任务总输入输出折算 | 记录 D11-deepen-006 |
| 降级 | 云端失败切本地或小模型 | 阈值与回退顺序 | 演练记录 |

## 对照表与判定矩阵（D11-deepen-006）

| 检查维度 | 「深化：CPU/GPU/内存容量估算：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D11-deepen-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D11-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D11-deepen-006） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D11-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D11-deepen-006 |

## 常见误区与纠正（D11-deepen-006）

1. **误区（D11-deepen-006）：** 在「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单…」中把「检查清单与验收门禁：围绕「CPU/GPU/内存容量估算：R03…」当成口号，没有写成可执行验收标准（D11-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D11-deepen-006）：** 处理「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单…」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D11-deepen-006）；**纠正：** 为 D11-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D11-deepen-006）：** 撰写「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D11-deepen-006）；**纠正：** 回到 D11-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D11-deepen-006）：** 推进「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单…」时放任范围扩张、密钥进入上下文或无关文件被改写（D11-deepen-006）；**纠正：** 对 D11-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D11-deepen-006）：** 交付「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D11-deepen-006）；**纠正：** 为 D11-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D11-deepen-006）

- [ ] 已写明「深化：CPU/GPU/内存容量估算：R03 总线场景实战——检查清单与验收门禁」的范围、禁止项与完成定义（D11-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D11-deepen-006）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D11-deepen-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D11-deepen-006）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D11-deepen-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D11-deepen-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D11-deepen-006）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D11-deepen-006）

## 延伸阅读（D11-deepen-006）

- R03 基础页：[r03-006-sizing.md](r03-006-sizing.md)
- 同模块关联：[r03-deepen-007-latency-cost-cost.md](r03-deepen-007-latency-cost-cost.md)（记录 D11-deepen-006）
- 跨模块阅读 D14：[r03-001-fake-api.md](../d14-hallucination-verification/r03-001-fake-api.md)（记录 D11-deepen-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D11-deepen-006）

## 资料来源与核验（D11-deepen-006）

以下来源用于「深化：CPU/GPU/内存容量估算：R03…」口径核对（记录 D11-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
- Ollama 文档：[https://docs.ollama.com/](https://docs.ollama.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
- vLLM 文档：[https://docs.vllm.ai/](https://docs.vllm.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D11-deepen-006）
