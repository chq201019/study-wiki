---
title: "任务书五件套：UART 串口协议 R03 实战"
description: "把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA 与环形缓冲接收），给出任务书五件套、模板、反例与验收口径（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "新写", "UART 串口协议"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书五件套：UART 串口协议 R03 实战

「任务书五件套：UART 串口协议 R03 实战」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收…、关键参数与如何证明结果正确。 本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D02-new-003）。

## 输入与约束锚点（D02-new-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D02-new-003 |
| 主题焦点 | 把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA 与环形缓冲接收），给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-003 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D02-new-003 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D02-new-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-003 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D02-new-003） · 记录 D02-new-003 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D02-new-003）；核验日期：2026-12-16 · 记录 D02-new-003 |

## 场景拆解与适用边界（D02-new-003）

这条 R03 页面的唯一标识是 task-brief-five-uart，主题为「任务书五件套：UART 串口协议 R03 实战」。它强调先写清范围与禁止项，再用 把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 的未验证假设写成既成事实。

本页 task-brief-five-uart 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 UART 文档 核对并标注验证方式（记录 D02-new-003）。

记录 D02-new-003 的复核提示：把 ESP-IDF ESP32-S3 UART 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 task-brief-five-uart。

## 核心结论（D02-new-003）

1. **目标与边界。** 围绕「任务书五件套：UART 串口协议 R03 实战」，本页把「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART DMA 与环形缓冲接收 的规格、任务拆解、实现与验收证据（D02-new-003），不顺手改写无关模块。 对象是 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），所有结论都要落到 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-new-003）。 在 D02-new-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-003）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 UART 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D02-new-003）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA…」直接相关的片段。 本页记录 D02-new-003 要求把「任务书五件套：UART 串口协议 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测…；涉及寄存器或配置字段时按 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-new-003）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-new-003。 本页记录 D02-new-003 要求把「任务书五件套：UART 串口协议 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART DMA 与环形缓冲接收 的规格、任务拆解、实现与验收证据（D02-new-003）」的原始目标重新拆分。 对于 D02-new-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-003）。
5. **验证与证据。** 对「任务书五件套：UART 串口协议 R03 实战」的验收要把 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-new-003）。 对于 D02-new-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-003）。
6. **风险与反例。** 风险侧重点检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-new-003）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 UART 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D02-new-003）。 围绕 D02-new-003 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D02-new-003）。 对于 D02-new-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-003）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-new-003）。 跨工具或跨版本迁移前，把「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 在 D02-new-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-003）。

## 任务书五件套模板（D02-new-003）

```markdown
# R03 任务书模板：任务书五件套：UART 串口协议 R03 实战（记录 D02-new-003）
## 1. 目标（唯一可验收目标）
- 焦点：把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议（UART DMA 与环形缓冲接收），给出任务书五件套、模板…
- 对象：ESP32-S3 / STM32G4 / RP2040 / UART DMA 与环形缓冲接收；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS/CTS
- 寄存器/外设：ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA…
- 官方来源：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART…（2026-12-16 核对）
## 3. 约束与边界
- 时序：115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量 ≥2×最大帧
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-new-003）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 任务书五件套：UART 串口协议 R03 实战 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-new-003 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 UART0 控制器（基址… | D02-new-003 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-new-003 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 384 token |
| 任务书 | 五件套 + 验收命令 | 344 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1172 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 688 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 记录与判定表（D02-new-003）

| 检查维度 | 「任务书五件套：UART 串口协议 R03 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-003） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D02-new-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-003 |

## 误区对照（D02-new-003）

1. **误区（D02-new-003）：** 在「任务书五件套：UART 串口协议 R03 实战」中把「把目标、环境、约束、验收、交付物写成可复制任务书；场景为 UART 串口协议…」当成口号，没有写成可执行验收标准（D02-new-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D02-new-003）：** 处理「任务书五件套：UART 串口协议 R03 实战」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D02-new-003）；**纠正：** 为 D02-new-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-003）：** 撰写「任务书五件套：UART 串口协议 R03 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D02-new-003）；**纠正：** 回到 D02-new-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-new-003）：** 推进「任务书五件套：UART 串口协议 R03 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-003）；**纠正：** 对 D02-new-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-003）：** 交付「任务书五件套：UART 串口协议 R03 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-003）；**纠正：** 为 D02-new-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D02-new-003）

- [ ] 已写明「任务书五件套：UART 串口协议 R03 实战」的范围、禁止项与完成定义（D02-new-003）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D02-new-003）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D02-new-003）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-003）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D02-new-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-003）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-003）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-new-003）

## 延伸阅读（D02-new-003）

- R03 配套深化页：[r03-deepen-003-task-brief-five-uart-ab.md](r03-deepen-003-task-brief-five-uart-ab.md)
- 同模块关联：[r03-017-few-shot-spi.md](r03-017-few-shot-spi.md)（记录 D02-new-003）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-new-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-003）

## 来源（D02-new-003）

以下来源用于「任务书五件套：UART 串口协议 R03 实战」口径核对（记录 D02-new-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-003）
