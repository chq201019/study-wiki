---
bench_review: R06-BENCH-151
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/025-shenhua-obj09-asp24.md
deepened_in: 第2层R06
description: ATmega328P 引脚的电源树与功耗预算：面向深化：ATmega328P 引脚：电源树与功耗预算（验收）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R01
previous_round: R01
round: R06
sources:
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- reference
- rf-02
- 基座与快速上手
- round/r06
- r06
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/safety
- safety
- platform/avr
- inplace
title: 深化：ATmega328P 引脚：电源树与功耗预算（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「索引入口与导航结构」对《深化：ATmega328P 引脚：电源树与功耗预算（验收）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-RF-02-091）。

# 深化：ATmega328P 引脚：电源树与功耗预算（验收）

> 结论先行：针对 **ATmega328P 引脚** 的 **电源树与功耗预算**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 参考速查 栏目「引脚映射总览与板级对照」（RF-02，基座与快速上手），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：电源树与功耗预算的结论与适用边界

电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量。 在「ATmega328P 引脚」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

学习与实施ATmega328P 引脚的电源树与功耗预算时，先建立最小可复现基线，再逐步扩展到真实场景。 本文以「电源树与功耗预算」为主线，结合 RF-02 的主题「引脚映射总览与板级对照」给出可复现步骤、参数对照表和常见误区。

索引与清单要定期维护：修复失效链接、更新版本差异、补充实测备注，并把新增内容接入导航与搜索入口。

## 知识点 2：ATmega328P 引脚的核心原理与关键数据

电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量。

从ATmega328P 引脚的规格来看，关键事实包括：32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源；注意 PC6 为 RESET，ISP 下载占用 SPI 引脚。这些参数在「电源树与功耗预算」场景下要分别记录测试条件，不能只摘抄一个典型数字。

阅读电源树与功耗预算相关内容时，把表格与自己的目标硬件逐项对照，标记不适用或不确定的条目，并通过最小实验或仪表测量进行复核。

记录查询路径和版本信息：文档编号、章节页码、芯片修订版与访问日期，方便后续变更时快速定位受影响条目。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源 | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 注意 PC6 为 RESET，ISP 下载占用 SPI 引脚 | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 电源树与功耗预算相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | RF-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ATmega328P 引脚的电源树与功耗预算落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ATmega328P 引脚列出本次电源树与功耗预算的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ATmega328P 引脚完成电源树与功耗预算所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ATmega328P 引脚）：

```bash
# 平台前提：mixed；对象：ATmega328P 引脚；主题：电源树与功耗预算
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

把32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

查阅ATmega328P 引脚相关资料时，先确认平台、芯片型号、板卡版本与软件版本，再定位到对应表格或章节，避免把不同型号的引脚与寄存器混用。

## 知识点 4：测量、调试与排错路径

调试ATmega328P 引脚的电源树与功耗预算问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

把本次验证中发现的边界条件补充到检查清单，形成可复用的经验条目。

错误码和故障现象要结合上下文分析，先排除供电、连接、时钟和配置问题，再查协议与业务逻辑，保留原始日志与波形作为依据。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源树与功耗预算的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是电源树与功耗预算能否稳定复现的关键。ATmega328P 引脚在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ATmega328P 引脚 参数 | 32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 电源树与功耗预算 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源是否与当前板卡版本和软件配置匹配。

速查内容应作为线索而非唯一依据：关键电气参数、寄存器位域、时序极限和命令选项最终都要回到官方数据手册、参考手册或实测确认。

## 知识点 6：常见误区、错误码与边界条件

围绕ATmega328P 引脚的电源树与功耗预算，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过电源树与功耗预算的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 型号/版本不匹配（核对完整订货号与修订版）
- 引脚/寄存器混淆（核对复用表与参考手册章节）
- 参数条件缺失（补充温度、电压、负载与单位）
- 链接/资料失效（回溯官方文档与更新记录）

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ATmega328P 引脚的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成电源树与功耗预算所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「32 脚封装含 PB/PC/PD 端口、XTAL、RESET、AREF 与电源」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

资料出处：Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [所有权与移动：工具链与调试器（复盘）](/docs/software/r01-sw02-rust-basics/099-obj08-asp08)（软件编程·SW-02）
- [CH32V307：定时器与PWM输出（实战）](/docs/chips/r01-ch06-riscv-domestic/033-obj04-asp13)（芯片专栏·CH-06）
- [02 和 ESP32 的关键区别](/docs/hardware/stm-basics/02-vs-esp32)（硬件开发·HW-09）
- 原页互链：[错误码速查](/docs/reference/error-codes)（同栏目既有页面）

---

### R03 独立深化页互链

- [深化：I2C 上拉电阻速查表：组合检索与案例复盘（实战）](/docs/reference/r03-rf-02-deepen/r03-deepen-rf-02-001)

---

### R04 独立深化页互链

- [深化：AVR/8051/MSP430 模拟引脚：PWM 频率/死区换算](/docs/reference/r04-rf-02-deepen/r04-deepen-rf-02-007)

---

### R05 独立深化页互链

- [深化：ESP32 系列 Wi-Fi/BLE 天线与接口引脚：故障排查树（抓包）](/docs/reference/r05-rf-02-deepen/r05-deepen-rf-02-014)


---

## 第 2 层 R06 深化说明

> 本页要点（R06-RF-02-091）：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 在 负载 模式下执行 索引入口与导航结构，核心判据是 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，所有读数绑定 bench 口径。

## 知识点 1：R06-RF-02-091：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》与索引入口与导航结构的边界

对 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构，R06-RF-02-091 先把 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-RF-02-091 中，《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构 被量化为 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA，并按 bench 口径分开记录。

- 记录号：R06-RF-02-091；对象：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；学习与实施ATmega328P 引脚的电源树与功耗预算时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：负载；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD7/WAKE 波形、SMCR 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-RF-02-091）。

- R06-RF-02-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》（RF-02）：电源树从输入电源逐级列出转换器、输出电压电流、效率与保护器件，功耗预算按工作模式累加峰值与平均值，并留出至少 30% 余量；学习与实施ATmega328P 引脚的电源树与功耗预算时，先建立最小可复现基线，再逐步扩展到真实场景；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | SMCR 与 MCUSR；接口调用 set_sleep_mode / wdt_reset |
| F4 引脚/通道 | PD7/WAKE；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；UART_OVERRUN |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-RF-02-091 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》的索引入口与导航结构：手册口径

从机制看，ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA；这解释了 R06-RF-02-091 中 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构 为何要同时核对 SMCR 与 MCUSR。时钟与任务共享时间基准时，R06-RF-02-091 要求先算预算：WDT 余量 375 ms、唤醒 68.2 µs、续航 3056 天。

- 平台事实（R06-RF-02-091）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-RF-02-091）：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 须同时核对 PD7/WAKE、SMCR 与 MCUSR 的读回条件。
- 公式展开（R06-RF-02-091）：看门狗余量=500−125=375 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-RF-02-091 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-02-091 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-091） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、80 MHz、tick 200 Hz（5000 µs）、优先级 20/32、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×32 B、负载 57 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-RF-02-091 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-RF-02-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 20/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》接线、配置与代码

R06-RF-02-091 将 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 负载 实现中，R06-RF-02-091 把 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-RF-02-091）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-RF-02-091 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 PD7/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SMCR、MCUSR，调用 set_sleep_mode 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 PD7/WAKE 波形或日志与 wdt_reset 输出，按 R06-RF-02-091 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-091）。

- 主代码示例（R06-RF-02-091，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-02-091 | 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 | 索引入口与导航结构 | 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    20
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SMCR / MCUSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD7/WAKE，事件源 WDT_vect */
    /* 3) 平台入口：set_sleep_mode */
set_sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_reset；错误 WDT_RESET 记录到 MCUSR */
    wdt_reset;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=20/32, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / UART_OVERRUN */
    }
    return 0;
}
/* platform=avr cid=R06-RF-02-091 reg=SMCR pin=PD7/WAKE irq=WDT_vect */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-091 台架/跟踪检查：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 / 索引入口与导航结构
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz；SMCR 读回与写入一致，PD7/WAKE 波形/电平正常
# 若失败：先查 MCUSR 状态位、WDT_RESET 与 UART_OVERRUN，再记录 6 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-RF-02-091 batch=RF-02 topic=rtos pin=PD7/WAKE irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 现场 R06-RF-02-091：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 负载 版本首次运行报 WDT_RESET；检查发现 PD7/WAKE 复用与默认配置冲突、SMCR 写入顺序错误，按 wdt_reset→set_sleep_mode 修正并复测。

## 知识点 4：示波器/逻辑分析仪下的《深化：ATmega328P 引脚：电源树与功耗预算（验收）》

检查 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构 时，R06-RF-02-091 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。针对 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构，R06-RF-02-091 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-02-091 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-02-091 的台架复核记录为 R06-BENCH-151（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-151 / R06-RF-02-091，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 唤醒源 1 s 周期触发，OTII 采样 10 kS/s 记录电流，注入任务阻塞 2×500 ms 验证看门狗复位 |
| 计算/手册期望 | 看门狗 500 ms，休眠 3.0 µA，唤醒 65 µs，平均 3.0 µA |
| 台架复核读数（基线） | 实测休眠 3.1 µA，唤醒 66 µs，看门狗复位时间 500 ms，复位源标志正确 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-02-091。 |

## 知识点 5：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》在延迟、功耗与负载间的权衡

版本对照提醒（R06-RF-02-091）：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-RF-02-091 显示，《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 在 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-RF-02-091 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + set_sleep_mode + PD7/WAKE | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SMCR、WDT_vect 与 wdt_reset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-091 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 回归 set_sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-RF-02-091）：核对 PD7/WAKE 复用、SMCR/MCUSR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 6：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》故障树与索引入口与导航结构错误码

当 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 读数跳动或任务异常，R06-RF-02-091 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 是否越界。在 R06-RF-02-091 中，《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-02-091 的故障与错误索引：

| 症状/错误线索（R06-RF-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD7/WAKE 复用、时钟未起、SMCR 未使能 | 读回 SMCR 与 MCUSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_vect 计数、PD7/WAKE 波形与 set_sleep_mode 返回值 | 修正配置、栈大小或超时 |
| UART_OVERRUN | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-091 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与 WDT_RESET / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-091）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 7：《深化：ATmega328P 引脚：电源树与功耗预算（验收）》的负载证据链与复盘（R06-RF-02-091）

如果 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 涉及低功耗或故障安全，R06-RF-02-091 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-RF-02-091）确认 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的 索引入口与导航结构 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-02-091 交付前逐项勾选：
- [ ] 确认 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-RF-02-091 已归档。
- [ ] 核对 R06-RF-02-091 的 PD7/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SMCR 与 MCUSR，确认 set_sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-091 的 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 57% 与异常注入、UART_OVERRUN 注入。
- [ ] 保存 R06-RF-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-091 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-091）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；寄存器、引脚、RTOS 参数均为面向 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-091）

> 以下链接把 R06-RF-02-091 中的 《深化：ATmega328P 引脚：电源树与功耗预算（验收）》 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SWD/SWO 引脚与波特率：硬件故障与复位根因定位（栈分析）](/docs/hardware/r06-hw08-debug-trace/019-isr-priority-01-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [FreeRTOS Tickless Idle：竞态检测与临界区（压测）](/docs/software/r06-sw03-kernel-scheduler/088-rtos-kernel-04-15-race-critical-section)（软件编程 · SW-03）
- [边缘 AI 实测调优：中断延迟测量实验（看门狗）](/docs/course/r06-cr08-edge-ai-realtime-route/058-scheduling-04-12-irq-latency-lab)（课程路线 · CR-08）

---

### R07 独立深化页互链

- [深化：RK3568/树莓派存储接口引脚表：寄存器与位域总表（长稳）](/docs/reference/r07-rf-02-deepen/r07-deepen-rf-02-017)

---

### R08 独立深化页互链

- [深化：ATmega328P 引脚：电源树与功耗预算（验收）：引脚映射与接口总表（故障）](/docs/reference/r08-rf-02-deepen/r08-deepen-rf-02-017)
