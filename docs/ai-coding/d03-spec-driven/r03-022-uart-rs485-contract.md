---
title: "UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收"
description: "为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spe（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收

「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…、关键参数与如何证明结果正确。本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-new-022）。

## 本页锚点与事实参数（D03-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-new-022 |
| 主题焦点 | 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚… · 记录 D03-new-022 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录 D03-new-022 · 记录 D03-new-022 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-new-022 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-022 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-new-022） · 记录 D03-new-022 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16（D03-new-022…；核验日期：2026-12-16 · 记录 D03-new-022 |

## 场景拆解与适用边界（D03-new-022）

以 uart-rs485-contract 为检索标识的这篇页面聚焦「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D03-new-022）。

从风险控制看，TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 是必须前置检查的项；同时要防止规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D03-new-022）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D03-new-022）。

场景补充（uart-rs485-contract）：对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，当前核验的版本与日期是 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-022） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-022）。

## 核心要点（D03-new-022）

1. **目标与边界。** 「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」的目标不是堆叠术语，而是把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」变成可复跑的动作、参数与证据，默认只改允许目录。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，先对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-022）。在 D03-new-022 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-022）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 UART 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-new-022）。长材料只保留与「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。本页记录 D03-new-022 要求把「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE…；涉及寄存器或配置字段时按 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-new-022）。在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 与硬件/仓库实际版本一致，再引用 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-022）。在 D03-new-022 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-022）。
4. **执行与步骤。** 落地「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART 转 RS-485 方向控制与超时的规格、任务拆解、实现与验收证据（D03-new-022）」的原始目标重新拆分。对于 D03-new-022，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-022）。
5. **验证与证据。** 对「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」的验收要把两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。对于 D03-new-022，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-022）。
6. **风险与反例。** 在「UART 转 RS-485 方向控制与超时接口契约规格：总线驱动规格与验收」中最容易踩的坑是 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」补一条回归用例（记录 D03-new-022）。对于 D03-new-022，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-022）。
7. **权限、合规与成本。** 执行「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D03-new-022）。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-022）。围绕 D03-new-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 复盘「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D03-new-022）。跨工具或跨版本迁移前，把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D03-new-022）。对于 D03-new-022，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-022）。

## 规格模板（D03-new-022）

```yaml
#  接口契约（记录 D03-new-022）：UART 转 RS-485 方向控制与超时 接口契约规格： 总线驱动规格与验收
spec_id: 
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…"
  registers: "ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4…"
  manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim…"
  timing: "波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-351
    given: "目标板、SDK 与手册版本已记录在 D03-new-022"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切"
  - id: AC-352
    given: "注入 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-022）

| 阶段 | 「UART 转 RS-485 方向控制与超时接口契约规格…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-new-022 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-022 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-022 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-022 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-new-022 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-new-022） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-new-022） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-new-022） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-new-022） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-022） |

## 对照表与判定矩阵（D03-new-022）

| 检查维度 | 「UART 转 RS-485 方向控制与超时接口契约规格…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-022） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-022） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-022） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D03-new-022 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-022 |

## 常见误区与纠正（D03-new-022）

1. **误区（D03-new-022）：** 在「UART 转 RS-485 方向控制与超时接口契约规格：…」中把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 /…」当成口号，没有写成可执行验收标准（D03-new-022）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-new-022）：** 处理「UART 转 RS-485 方向控制与超时接口契约规格：…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-new-022）；**纠正：** 为 D03-new-022 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-022）：** 撰写「UART 转 RS-485 方向控制与超时接口契约规格：…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-new-022）；**纠正：** 回到 D03-new-022 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-022）：** 推进「UART 转 RS-485 方向控制与超时接口契约规格：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-022）；**纠正：** 对 D03-new-022 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-022）：** 交付「UART 转 RS-485 方向控制与超时接口契约规格：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-022）；**纠正：** 为 D03-new-022 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-new-022）

- [ ] 已写明「UART 转 RS-485 方向控制与超时接口契约规格：…」的范围、禁止项与完成定义（D03-new-022）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D03-new-022）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-new-022）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-022）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-new-022）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-022）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-022）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-022）

## 延伸阅读（D03-new-022）

- 配套深化页：[r03-deepen-022-uart-rs485-contract-review.md](r03-deepen-022-uart-rs485-contract-review.md)
- 同模块关联：[r03-001-i2c-sensor-contract.md](r03-001-i2c-sensor-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-022）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-022）

## 资料来源与核验（D03-new-022）

以下来源用于「UART 转 RS-485 方向控制与超时接口契约规格：…」口径核对（记录 D03-new-022），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-022）

---

**上一篇**：[UART DMA 与环形缓冲接收验收标准与任务拆解：总线驱动规格与验收](./r03-021-uart-dma-ring-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：总线驱动规格与验](./r03-023-uart-rs485-prd-adr.md)
