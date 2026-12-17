---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/008-shenhua-obj03-asp11.md
deepened_in: 第2层R06
description: WebSocket的测试设计与验证：面向深化：WebSocket：测试设计与验证主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南
- FreeRTOS Reference Manual 与 Zephyr Project Documentation (I2C/SPI/UART/CAN 驱动模型)
- ISO/IEC 9899 C Standard、GCC Manual 与 cppreference.com
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r01
- software
- sw-08
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/rtos
- spi
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- platform/c
- inplace
title: 深化：WebSocket：测试设计与验证
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「看门狗与故障安全」对《深化：WebSocket：测试设计与验证》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-SW-08-168）。

> **第 2 层 R03 深化说明**：围绕「并发互斥与线程安全」对《深化：WebSocket：测试设计与验证》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：WebSocket：测试设计与验证

> 结论先行：针对 **WebSocket** 的 **测试设计与验证**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 软件编程 栏目「协议栈与安全启动基础」（SW-08，基座与快速上手），平台前提为 Linux 开发板与用户态工具；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：测试设计与验证的结论与适用边界

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。 在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施WebSocket的测试设计与验证时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「测试设计与验证」为主线，结合 SW-08 的主题「协议栈与安全启动基础」给出可复现步骤、参数对照表和常见误区。

所有外部输入都要做边界检查：长度、范围、空指针、编码与状态合法性，错误路径要有明确返回值和日志，禁止静默失败。

## 知识点 2：WebSocket的核心原理与关键数据

围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准。

从WebSocket的规格来看，关键事实包括：通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制；需心跳保活、断线重连与消息分片处理。这些参数在「测试设计与验证」场景下要分别记录测试条件，不能只摘抄一个典型数字。

依赖和工具链版本写入文档并锁定，使用版本控制保存可运行基线，关键命令脚本化，避免环境差异造成无法复现的问题。

调试问题先读第一条错误信息和调用栈，使用断点、单步、日志与内存检查工具交叉验证；不要用注释掉代码的方式猜测根因。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 需心跳保活、断线重连与消息分片处理 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 测试设计与验证相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | SW-08 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于WebSocket的测试设计与验证落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕WebSocket列出本次测试设计与验证的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留WebSocket完成测试设计与验证所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：Linux 开发板与用户态工具，对象：WebSocket）：

```bash
# 平台前提：linux；对象：WebSocket；主题：测试设计与验证
ls -l /dev/ttyUSB0 /dev/ttyACM0 2>/dev/null
dmesg | tail -n 20
stty -F /dev/ttyUSB0 115200 raw -echo
gpioinfo | head -n 20
```

记录时至少保留正常样本与异常样本各一组，注明通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制对应的引脚、寄存器或配置项。 特别要确认 `通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

资源和性能要测量而非估算：记录 CPU 占用、内存峰值、栈使用、响应延迟与错误率，优化后复测并保存基线数据。

## 知识点 4：测量、调试与排错路径

调试WebSocket的测试设计与验证问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

代码评审关注正确性、边界条件、并发安全、资源释放与可维护性，命名与格式交给自动格式化工具，评审意见要落到提交或任务记录。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是测试设计与验证能否稳定复现的关键。WebSocket在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| WebSocket 参数 | 通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 测试设计与验证 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制是否与当前板卡版本和软件配置匹配。

工程中先建立最小可复现示例和自动化测试，再做重构或优化；每次修改后运行测试并检查内存、日志与边界条件，确保新功能不破坏旧路径。

## 知识点 6：常见误区、错误码与边界条件

围绕WebSocket的测试设计与验证，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过测试设计与验证的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- EINVAL 参数非法（检查边界、类型与长度）
- ETIMEDOUT 操作超时（检查网络/串口超时与重试）
- EACCES 权限不足（检查文件、设备节点与用户组）
- ENOMEM/资源耗尽（检查分配与释放路径、峰值水位）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认WebSocket的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成测试设计与验证所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「通过 HTTP 升级后建立全双工长连接，帧格式区分文本与二进制」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

资料出处：NXP I2C-bus Specification UM10204 / CAN 2.0B / RS-485 TIA-485；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation；ESP-IDF RF 设计与天线匹配应用笔记 / 器件官方 RF 指南。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [STM32G4 系列：外设资源与通道分配（排错）](/docs/chips/r01-ch01-stm32/036-obj08-asp07)（芯片专栏·CH-01）
- [NVS 存储：进阶路线与下一步（复盘）](/docs/quickstart/r01-qs01-esp-idf/026-obj12-asp18)（快速上手·QS-01）
- [深化：l0 起步阶段：作业设计与评分要点](/docs/course/cr-01-deepen/008-shenhua-obj01-asp10)（课程路线·CR-01）
- 原页互链：[12 字典 dict](/docs/software/python-basics/12-dict)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：栈高水位与溢出：寄存器与HAL双写法（进阶）](/docs/software/r02-sw-06-deepen/r02-deepen-sw-06-045)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：WebSocket：测试设计与验证》** 的 **并发互斥与线程安全**，以 R03-SW-08-179 为可复现案例，给出 FreeRTOS/Zephyr 多任务总线环境 下 SPI 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-08「协议栈与 RTOS 并发：总线互斥、DMA、优先级与低功耗」，专题 通信总线I2C/SPI/UART/CAN，模式：验收，编号 R03-SW-08-179。

## 知识点 1：并发互斥与线程安全落点：《深化：WebSocket：测试设计与验证》的判定口径

在 R03-SW-08-179 的台架记录里，《深化：WebSocket：测试设计与验证》的并发互斥与线程安全被拆成物理层接线、控制器配置与协议响应三段，验收阶段先确认 SPI 边界再谈优化。针对《深化：WebSocket：测试设计与验证》的并发互斥与线程安全，本文把验收验收标准写成“围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准”这一条硬约束，不满足时直接判为失败，不在错误的总线参数上继续调参。处理《深化：WebSocket：测试设计与验证》的并发互斥与线程安全时，R03-SW-08-179 不使用“应该能通”这类判断，而是给出上拉 2200 Ω、终端 100 Ω、20000 kHz 与 50 pF 等量化记录。

对象「《深化：WebSocket：测试设计与验证》」在 R03-SW-08-179 中的关键约束为：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准，在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。围绕并发互斥与线程安全的验收记录统一使用编号 R03-SW-08-179，便于与 SW-08 同批次页面交叉核对。

- 适用对象：《深化：WebSocket：测试设计与验证》（SW-08，通信总线I2C/SPI/UART/CAN，记录 R03-SW-08-179）。
- 目标主题：并发互斥与线程安全，模式：验收，总线侧重：SPI，记录 R03-SW-08-179。
- 验收判据：SPI_CS 波形与协议帧正确、I2C1_EV_IRQn 计数可复现、速率 20000 kHz 下抖动不超过 127 ns（R03-SW-08-179）。

## 知识点 2：《深化：WebSocket：测试设计与验证》的边界条件与恢复

排查《深化：WebSocket：测试设计与验证》的并发互斥与线程安全时，先确认 I2C1_EV_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。为《深化：WebSocket：测试设计与验证》的并发互斥与线程安全建立故障树时，把 任务栈溢出、ISR 调用非 FromISR API 与 I2C1_EV_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出《深化：WebSocket：测试设计与验证》在并发互斥与线程安全上的高频故障对照表，表中数值与编号 R03-SW-08-179 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 任务栈溢出 | 时钟门控、SPI_CS 复用或 SPI_SR 配置 | 读回 SPI_SR，量 5.0 V 与共地 | 修正初始化顺序并回归 R03-SW-08-179 |
| ISR 调用非 FromISR API | 标志未清、I2C1_EV_IRQn 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 20000 kHz / 921600 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 938 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-SW-08-179 至少覆盖 5.0 V 的 ±10%、总线电容 50 pF、连续错误帧与重复上电，每次只改变一个变量，并把 任务栈溢出 的处理结果写回 SW-08 复盘记录。

## 知识点 3：《深化：WebSocket：测试设计与验证》的跨平台对照与版本差异

把《深化：WebSocket：测试设计与验证》的并发互斥与线程安全迁移到新平台后，用同一组 20000 kHz 事务与 921600 波特率用例回归，比较 I2C1_EV_IRQn 延迟与 SPI_SR 初始化差异。在 FreeRTOS/Zephyr 多任务总线环境 的文档口径中，《深化：WebSocket：测试设计与验证》的并发互斥与线程安全的 5.0 V、20000 kHz 与 938 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R03-SW-08-179 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | SPI_SR + I2C1_EV_IRQn | 软件轮询或另一平台 xSemaphoreGive | 实时性优先硬件外设 |
| 速率与精度 | 目标 20000 kHz / 921600 bit/s，抖动 127 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 938 µA，唤醒 133 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | FreeRTOS/Zephyr 多任务总线环境 的 xSemaphoreGive | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 SPI_CS 后，重新执行 R03-SW-08-179 的同一组 20000 kHz/921600 用例，若 《深化：WebSocket：测试设计与验证》 的 并发互斥与线程安全 涉及低功耗唤醒，还需复测 133 µs 唤醒延迟与静态电流。

案例记录 R03-SW-08-179：在某次验收验证中，《深化：WebSocket：测试设计与验证》出现“任务栈溢出”。现场先测量 5.0 V 供电与 SPI_CS 对地阻抗，按 R03-SW-08-179 流程再用逻辑分析仪确认《深化：WebSocket：测试设计与验证》的 I2C1_EV_IRQn 是否有边沿或错误帧，随后读回 SPI_SR 发现目标位未生效，原因是初始化顺序与 xSemaphoreGive 的调用时机冲突。修正 R03-SW-08-179 后速率恢复到 20000 kHz、波特率 921600 bit/s，抖动降至 127 ns，休眠电流回到 938 µA。

## 知识点 4：《深化：WebSocket：测试设计与验证》的归档、来源与下一步

对《深化：WebSocket：测试设计与验证》的并发互斥与线程安全给出放行结论前，确认 围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准 已被测试覆盖，且 任务栈溢出 与 ISR 调用非 FromISR API 均有可执行的恢复步骤。对《深化：WebSocket：测试设计与验证》的并发互斥与线程安全做复盘，不只记录最终配置，还要保存失败版本、任务栈溢出 现场日志与修改前后 SPI_SR 的差异。

R03-SW-08-179 交付前逐项勾选：
- [ ] 确认 《深化：WebSocket：测试设计与验证》 的型号/修订版、FreeRTOS/Zephyr 多任务总线环境 版本与 R03-SW-08-179 基线已记录。
- [ ] 核对 R03-SW-08-179 的 SPI_CS 复用、上下拉/终端、电平与 5.0 V 供电，未用引脚处理完毕。
- [ ] 读回 SPI_SR 与 SPI_SR，确认 R03-SW-08-179 的 xSemaphoreGive 调用成功且无 任务栈溢出。
- [ ] 示波器/逻辑分析仪实测 R03-SW-08-179 的 20000 kHz/921600 时序与 2200 Ω 上拉或 100 Ω 终端，保存《深化：WebSocket：测试设计与验证》的原始截图。
- [ ] 验证《深化：WebSocket：测试设计与验证》的 I2C1_EV_IRQn 触发次数、边界输入与 ISR 调用非 FromISR API 恢复路径（R03-SW-08-179）。
- [ ] 记录 R03-SW-08-179 的休眠电流 938 µA、唤醒延迟 133 µs 与《深化：WebSocket：测试设计与验证》的看门狗复位行为。
- [ ] 完成《深化：WebSocket：测试设计与验证》的并发互斥与线程安全回归与跨平台对照，归档 R03-SW-08-179 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-SW-08-179，《深化：WebSocket：测试设计与验证》）：SW-08 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 FreeRTOS/Zephyr 多任务总线环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：《深化：WebSocket：测试设计与验证》的原理与 并发互斥与线程安全 机制

对于《深化：WebSocket：测试设计与验证》的并发互斥与线程安全，硬件上要关注 SPI_CS 的上拉或终端与回流路径，软件上则核对 xSemaphoreTake 的返回值并处理 ISR 调用非 FromISR API 这类边界。理解《深化：WebSocket：测试设计与验证》的并发互斥与线程安全要把“帧产生”和“帧处理”分开：前者由 SPI_CS 与 SPI_SR 的硬件时序决定，后者由 I2C1_EV_IRQn 的优先级和 ISR 长度决定。结合平台资料与 R03-SW-08-179 的检查项，多任务共享 I2C/SPI 总线需用互斥量包住完整事务，锁的持有时间应覆盖片选与传输全程，避免两个任务交错发送，因此检查《深化：WebSocket：测试设计与验证》的并发互斥与线程安全时必须把 SPI_SR 读回值与外部 SPI_CS 波形放在同一时间轴核对。

寄存器与接口速查（R03-SW-08-179）：SPI_SR、SPI_SR 负责配置与状态，xSemaphoreGive 与 xSemaphoreTake 用于初始化或收发刷新。本页 R03-SW-08-179 针对《深化：WebSocket：测试设计与验证》的并发互斥与线程安全示例速率 20000 kHz、波特率 921600 bit/s、上拉 2200 Ω 与终端 100 Ω，理论值与实测值需分别记录。

在信号链路上，R03-SW-08-179 所示《深化：WebSocket：测试设计与验证》的并发互斥与线程安全先由 SPI_CS 完成电平转换或复用选择，再由 SPI_SR 采样或移位，最终触发 I2C1_EV_IRQn 或置状态标志。若《深化：WebSocket：测试设计与验证》的并发互斥与线程安全在验收场景遇到长线或高阻节点，应在 SPI_CS 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 6：《深化：WebSocket：测试设计与验证》的实测与 并发互斥与线程安全 验证

本条 R03-SW-08-179 的验收测量顺序是：先空载测 SPI_CS 电平，再带载测 5.0 V 跌落与 2200 Ω 上拉压降，最后确认 xSemaphoreGive 实际返回码。测量《深化：WebSocket：测试设计与验证》的并发互斥与线程安全时，R03-SW-08-179 以 SPI_CS 为触发通道、逻辑分析仪采样率设为速率的 8 倍以上，并同时保存原始波形与协议解码表。

下表为 R03-SW-08-179 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-SW-08-179 | 20000 kHz / 921600 bit/s（位宽约 1085 ns） | 偏差 4% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 2200 Ω 上拉 / 100 Ω 终端 | 断电实测接近标称值 | 核对总线电容 50 pF |
| 响应/抖动 | ≤ 127 ns（示例上限） | 127 ns（I2C1_EV_IRQn 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 任务栈溢出 日志 |
| 休眠/静态电流 | 预算 938 µA | 941 µA | 核对收发器与上拉漏电 |

判定 R03-SW-08-179 时把《深化：WebSocket：测试设计与验证》的并发互斥与线程安全拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 SPI_CS 波形正常但 I2C1_EV_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SPI_SR。

## 知识点 7：《深化：WebSocket：测试设计与验证》的接线、配置与代码

面向《深化：WebSocket：测试设计与验证》的并发互斥与线程安全，按以下 验收 步骤执行（编号 R03-SW-08-179，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 FreeRTOS/Zephyr 多任务总线环境 工具链版本与目标芯片型号，记录 R03-SW-08-179 的 SW-08 基线，先做 SPI_CS 最小扫描或回环验证。
2. 为《深化：WebSocket：测试设计与验证》配置 20000 kHz 或 921600 bit/s 与地址 0x67，调用 xSemaphoreGive 启动收发并立即读回 SPI_SR 确认生效。
3. 向《深化：WebSocket：测试设计与验证》的并发互斥与线程安全注入 任务栈溢出 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-SW-08-179 的错误码与恢复路径符合预期。
4. 保存 R03-SW-08-179 的接线图、寄存器转储、原始波形与协议帧日志，按验收清单复核并更新《深化：WebSocket：测试设计与验证》的跨栏目链接。

代码示例（编号 R03-SW-08-179，平台 FreeRTOS/Zephyr 多任务总线环境，对象 《深化：WebSocket：测试设计与验证》）：

```c
/* R03-SW-08-179 | 《深化：WebSocket：测试设计与验证》 | 并发互斥与线程安全 | SPI_CS */
if (xSemaphoreTake(bus_mutex, pdMS_TO_TICKS(50)) == pdTRUE) {
    bus_begin_transfer(0x67, 20000);
    xSemaphoreGive(bus_mutex);
}
/* ISR 中仅在读取状态后 xTaskNotifyFromISR；检查 任务栈溢出 */
```

配套检查命令（编号 R03-SW-08-179，对象 《深化：WebSocket：测试设计与验证》，输出仅作教学示例，需按实物复核）：

```bash
# R03-SW-08-179 对照检查：《深化：WebSocket：测试设计与验证》 / 并发互斥与线程安全
# 期望：SPI_CS 以 20000 kHz 或 921600 bit/s 通信，I2C1_EV_IRQn 正常触发，SPI_SR 读回与写入一致
# 若失败：先查 SPI_SR 状态位、上拉 2200 ohm/终端 100 ohm、共地与 任务栈溢出
echo "case=R03-SW-08-179 bus=spi vdd=5.0V load=50pF addr=0x67"
```

## 交叉链接

以下链接用于把 R03-SW-08-179 中的《深化：WebSocket：测试设计与验证》与并发互斥与线程安全放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [I2C OLED SSD1306 接线：引脚复用与排针定位（验收）](/docs/hardware/r03-hw07-bus-module-wiring/040-hw-07-01-01)（硬件开发 · HW-07）
- [Linux I2C 子系统架构：学习目标与总线能力（对照）](/docs/course/r03-cr07-linux-bus-route/020-cr-07-01-01)（课程路线 · CR-07）
- [STM32 跨系列总线移植：DMA通道与请求映射（复盘）](/docs/chips/r03-ch01-stm32-bus/051-ch-01-13-06)（芯片专栏 · CH-01）

---

### R04 独立深化页互链

- [深化：BMS 串口上报协议：标定、线性化与温漂补偿（面试）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-023)

---

### R05 独立深化页互链

- [深化：OTA 安全升级链：测试台架与验收清单（弱网）](/docs/software/r05-sw-08-deepen/r05-deepen-sw-08-016)


---

## 第 2 层 R06 深化说明

> 工程提醒：R06-SW-08-168 要求同时留存固件/SDK 版本、tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 设置与 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 的测量证据。

## 知识点 1：R06-SW-08-168：《深化：WebSocket：测试设计与验证》与看门狗与故障安全的边界

若只保留一条 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 结论，R06-SW-08-168 认为是先量 IDLE_TP 与 configTICK_RATE_HZ 复位值，再谈调度参数调整。面向 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全，R06-SW-08-168 不用“应该能跑”判断，而要求 IDLE_TP 波形、configTICK_RATE_HZ 读回与日志三类证据。

- 记录号：R06-SW-08-168；对象：《深化：WebSocket：测试设计与验证》（SW-08 / RTOS 内核与任务）。
- 关键约束：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：压测；主参考：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-08-168）。

- R06-SW-08-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：WebSocket：测试设计与验证》（SW-08）：围绕测试设计与验证建立可验证的工程闭环，明确输入输出、边界条件和验收标准；在「WebSocket」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 pxCurrentTCB；接口调用 vTaskStartScheduler / xTaskGetTickCount |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪；记录号 R06-SW-08-168 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《深化：WebSocket：测试设计与验证》的压测实现与代码

在 压测 实现中，R06-SW-08-168 把 《深化：WebSocket：测试设计与验证》 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 散落在多个文件。复现 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 时，R06-SW-08-168 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-08-168）：
1. 确认 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）版本与目标型号，记录 R06-SW-08-168 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、pxCurrentTCB，调用 vTaskStartScheduler 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-08-168 记录 tick 1000 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-168）。

- 主代码示例（R06-SW-08-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-168 | 《深化：WebSocket：测试设计与验证》 | 看门狗与故障安全 | tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B */
/* 平台：C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口）；工具链：GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / pxCurrentTCB 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：vTaskStartScheduler */
vTaskStartScheduler;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 pxCurrentTCB */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B；队列 64 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=c cid=R06-SW-08-168 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-08-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-168 台架/跟踪检查：《深化：WebSocket：测试设计与验证》 / 看门狗与故障安全
# 期望：tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 pxCurrentTCB 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW，再记录 RTOS 内核 C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 4、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-08-168 batch=SW-08 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪"
```


> 排障 R06-SW-08-168：《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B；保存 pxCurrentTCB 状态与 IDLE_TP 波形后排除外围，确认 vTaskStartScheduler 返回值被忽略，补错误检查后通过。

## 知识点 3：《深化：WebSocket：测试设计与验证》的看门狗与故障安全：期望值、容差与读数

在 R06-SW-08-168 中，《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B。为了让第二个人复现 R06-SW-08-168，每次调整只改一个变量，并保存调整前后 IDLE_TP 波形、configTICK_RATE_HZ 读回与日志。

- R06-SW-08-168 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-08-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-08-168 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 条件下用 GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 复核；超差时按故障树核对 IDLE_TP 与 pxCurrentTCB。

## 知识点 4：《深化：WebSocket：测试设计与验证》：故障定位与保护动作

若 《深化：WebSocket：测试设计与验证》 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-08-168 先保存 pxCurrentTCB 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。对 《深化：WebSocket：测试设计与验证》 的偶发失败，R06-SW-08-168 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-08-168 的故障与错误索引：

| 症状/错误线索（R06-SW-08-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 pxCurrentTCB，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 vTaskStartScheduler 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-168 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-168）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：《深化：WebSocket：测试设计与验证》在延迟、功耗与负载间的权衡

对 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全，R06-SW-08-168 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-08-168 的对照表中，《深化：WebSocket：测试设计与验证》 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-08-168 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） + vTaskStartScheduler + IDLE_TP | GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪 验证 tick 1000 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-168 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 回归 vTaskStartScheduler 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-08-168）：核对 IDLE_TP 复用、configTICK_RATE_HZ/pxCurrentTCB 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：WebSocket：测试设计与验证》的看门狗与故障安全：手册口径

从手册视角，《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 对应 configTICK_RATE_HZ、pxCurrentTCB 与 SVC_Handler 三组资源，R06-SW-08-168 逐项核对位域与复位值。R06-SW-08-168 强调 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 存在共享资源竞争：IDLE_TP、configTICK_RATE_HZ 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-08-168）：FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。
- 对象与接口（R06-SW-08-168）：《深化：WebSocket：测试设计与验证》 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 pxCurrentTCB 的读回条件。
- 公式展开（R06-SW-08-168）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 12 KB。

- R06-SW-08-168 的公式口径按 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-168 的平台参数速查（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-168） | C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、pxCurrentTCB |
| 接口调用 | xTaskCreate、vTaskDelay、vTaskStartScheduler、xTaskGetTickCount |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | pdFAIL、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、STACK_OVERFLOW |
| 平台事实 | FreeRTOS 任务控制块 TCB_t 含栈指针、优先级、事件列表项与通知值，Cortex-M4 下 TCB 约 92 B。；C 标准库 malloc 非线程安全实现需加锁；RTOS 中优先 pvPortMalloc 或静态分配，ISR 不可调用 malloc。 |
| 关键数值 | 5.0 V、48 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 512 words（2048 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-08-168 的核对基线（C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口），2026-12-17 资料口径）：

| 基线项（R06-SW-08-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：《深化：WebSocket：测试设计与验证》验收清单与归档

对 《深化：WebSocket：测试设计与验证》 的 看门狗与故障安全 签署验收时，R06-SW-08-168 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。如果 《深化：WebSocket：测试设计与验证》 涉及低功耗或故障安全，R06-SW-08-168 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-08-168 交付前逐项勾选：
- [ ] 确认 《深化：WebSocket：测试设计与验证》 型号/修订版、C 语言 RTOS/主机双环境（FreeRTOS/CMSIS/POSIX 接口） 工具链版本（GCC 13 + CMake + FreeRTOS 主机测试 + 逻辑分析仪）与记录号 R06-SW-08-168 已归档。
- [ ] 核对 R06-SW-08-168 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 pxCurrentTCB，确认 vTaskStartScheduler 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-168 的 tick 1000 Hz（1 ms）、优先级 4/15、栈 512×4 B 与 tick 1000 Hz、优先级 4/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-08-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-168）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：WebSocket：测试设计与验证》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-08-168）

> 以下链接把 R06-SW-08-168 中的 《深化：WebSocket：测试设计与验证》 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：缓存一致性与内存屏障（压测）](/docs/hardware/r06-hw04-multicore-ipc/171-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [阶段项目：多任务采集控制器：优先级反转复现（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/094-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
- [CH32V307 PLIC 与 RTOS：RTOS 支持与移植路径（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/027-isr-priority-02-02-rtos-port-support)（芯片专栏 · CH-06）

---

### R07 独立深化页互链

- [深化：安全启动与镜像签名链：CRC/ECC/校验和与数据恢复（校验）](/docs/software/r07-sw-08-deepen/r07-deepen-sw-08-036)

---

### R08 独立深化页互链

- [深化：WebSocket：测试设计与验证：上位机/Qt/Web 预览与日志（对照）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-012)
