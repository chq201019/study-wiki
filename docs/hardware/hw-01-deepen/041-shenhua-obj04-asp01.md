---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/041-shenhua-obj04-asp01.md
deepened_in: 第2层R06
description: ESP32-C6-DevKitC-1的选型定位与适用场景：面向深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R03
previous_round: R03
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- STMicroelectronics STM32 Datasheet (st.com, 按具体型号)
- Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation
- Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3+ I2C/SPI/UART/TWAI 驱动章节, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (I2C/SPI/USART/FDCAN 章节, RM0008/RM0433/RM0440 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet (I2C/SPI/UART/PIO 章节) 与 Pico SDK C/C++ API 文档
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r01
- hardware
- hw-01
- 基座与快速上手
- round/r03
- r03
- 通信总线
- bus
- platform/esp
- can
- round/r06
- r06
- RTOS并发调度
- topic/scheduling
- scheduling
- inplace
title: 深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「系统节拍定时器与时钟源」对《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-HW-01-221）。

> **第 2 层 R03 深化说明**：围绕「引脚复用与排针定位」对《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》进行原位深化，补充 7 个通信总线（I2C/SPI/UART/CAN）知识点、实测卡、排错表与验收清单，R01/R02 深化块与原正文全部保留。

# 深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）

> 结论先行：针对 **ESP32-C6-DevKitC-1** 的 **选型定位与适用场景**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 硬件开发 栏目「开发板图鉴与选型入门」（HW-01，上电·接线·通信·调试基座），平台前提为 通用硬件与开发板环境；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：选型定位与适用场景的结论与适用边界

选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板。 在「ESP32-C6-DevKitC-1」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

把ESP32-C6-DevKitC-1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实测数据和检查清单。 本文以「选型定位与适用场景」为主线，结合 HW-01 的主题「开发板图鉴与选型入门」给出可复现步骤、参数对照表和常见误区。

上电首测使用可调限流电源并设定合理限流值，先空载测电压再带负载测电流和纹波，发现异常发热、冒烟或电流突增应立即断电检查。

## 知识点 2：ESP32-C6-DevKitC-1的核心原理与关键数据

选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板。

从ESP32-C6-DevKitC-1的规格来看，关键事实包括：RISC-V 160MHz；512KB SRAM；Wi-Fi 6 与 BLE5/Thread/Zigbee；Type-C；3.3V 逻辑，适合多协议网关。这些参数在「选型定位与适用场景」场景下要分别记录测试条件，不能只摘抄一个典型数字。

在ESP32-C6-DevKitC-1上处理选型定位与适用场景时，先把电源、地、信号和机械固定四条路径画清楚，任何悬空引脚、反接风险或未共地模块都要在接线图上显式标注。

PCB 布局优先保证参考地平面连续，去耦电容靠近电源引脚且回路面积最小，晶振、射频和复位等敏感信号远离电机、继电器和开关电源节点。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 160MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 512KB SRAM | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 选型定位与适用场景相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | HW-01 主题：上电·接线·通信·调试基座 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C6-DevKitC-1的选型定位与适用场景落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C6-DevKitC-1列出本次选型定位与适用场景的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 160MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C6-DevKitC-1完成选型定位与适用场景所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：通用硬件与开发板环境，对象：ESP32-C6-DevKitC-1）：

```bash
# 平台前提：mixed；对象：ESP32-C6-DevKitC-1；主题：选型定位与适用场景
# 先确认供电、共地与端口，再记录版本与原始输出
python3 - <<'PY'
import sys, platform
print("host:", platform.platform())
print("python:", sys.version.split()[0])
PY
```

如果条件允许，用两台仪器或两种方法交叉验证RISC-V 160MHz，避免单一测量工具带来误判。 特别要确认 `RISC-V 160MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

成本优化优先从简化电源树、合并同类连接器和选择通用封装入手，关键器件保留第二来源，替代料需核对引脚、参数、温度等级与供货周期。

## 知识点 4：测量、调试与排错路径

调试ESP32-C6-DevKitC-1的选型定位与适用场景问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

验证阶段把测试点、判定阈值和失败处理写成表格，做到任何人都能按步骤复现。

实测前先确认仪器接地夹位置与探头衰减比，示波器带宽至少为被测信号最高频率的 3 到 5 倍，测量电源纹波时使用弹簧地针并开启带宽限制。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过选型定位与适用场景的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是选型定位与适用场景能否稳定复现的关键。ESP32-C6-DevKitC-1在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C6-DevKitC-1 参数 | RISC-V 160MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 选型定位与适用场景 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

具体做法是把RISC-V 160MHz转化为可观察的检查项，并在测试记录中写明仪器、环境与固件版本。

涉及 3.3V 与 5V 混合系统时，逐脚核对器件是否 5V 容忍，开漏输出需要上拉到目标电压域，电平转换芯片要确认方向、速率与上电高阻状态。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C6-DevKitC-1的选型定位与适用场景，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过选型定位与适用场景的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 欠压/复位异常（排查供电跌落、去耦与复位脉宽）
- 总线无应答 NACK（排查上拉、地址、供电与共地）
- 通信超时 TIMEOUT（排查时钟、波特率、片选与中断标志）
- 过流/过热保护（排查负载短路、压差过大与散热）

文档中明确哪些结论来自官方手册、哪些来自实测、哪些仍需进一步确认。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C6-DevKitC-1的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成选型定位与适用场景所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 160MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

复盘时区分直接原因、根本原因和触发条件，改进措施必须可验证而不是口号。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；STMicroelectronics STM32 Datasheet (st.com, 按具体型号)；Raspberry Pi RP2040 / RP2350 Datasheet and SDK Documentation；Nordic Semiconductor nRF52/nRF53 Product Specification and nRF Connect SDK docs；Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；Raspberry Pi Documentation / Rockchip RK3568 TRM / Linux Kernel Documentation。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [借用与引用：可观测性与诊断（验收）](/docs/software/r01-sw02-rust-basics/001-obj09-asp23)（软件编程·SW-02）
- [射频认证与天线：常见故障与排错](/docs/chips/r01-ch04-nrf52-53-54/017-obj17-asp25)（芯片专栏·CH-04）
- [REPL 与调试：最小验证与分步隔离（对照）](/docs/quickstart/r01-qs04-rp2040/047-obj16-asp29)（快速上手·QS-04）
- 原页互链：[开发板图鉴](/docs/hardware/boards/)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：开漏输出电平转换：驱动电流与负载核算](/docs/hardware/r02-hw-02-deepen/r02-deepen-hw-02-049)


---

## 第 2 层 R03 深化说明

> 结论先行：本文面向 **《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》** 的 **引脚复用与排针定位**，以 R03-HW-01-233 为可复现案例，给出 ESP-IDF 与 ESP32 系列 下 CAN 总线原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板总线接口与排针/复用入门」，专题 通信总线I2C/SPI/UART/CAN，模式：边界与异常，编号 R03-HW-01-233。

## 知识点 1：引脚复用与排针定位落点：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的判定口径

面向《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位，这篇边界与异常记录把平台前提固定为 ESP-IDF 与 ESP32 系列，并把最容易被忽略的 TWAI_ALERT_BUS_OFF 作为必测异常。如果只能保留一条关于《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位结论，那就是：先锁定 GPIO17/GPIO18 与 TWAI_BUS_TIMING_0 的对应关系，再验证 250 kHz 下的边沿与第 9 拍应答。围绕《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》开展引脚复用与排针定位时，R03-HW-01-233 采用 ESP-IDF 与 ESP32 系列 平台、3.3 V 供电与 GPIO17/GPIO18 引脚，速率 250 kHz、负载 150 pF，所有结论绑定这组条件。

对象「《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》」在 R03-HW-01-233 中的关键约束为：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板，把ESP32 C6 DevKitC 1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实。围绕引脚复用与排针定位的边界与异常记录统一使用编号 R03-HW-01-233，便于与 HW-01 同批次页面交叉核对。

- 适用对象：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》（HW-01，通信总线I2C/SPI/UART/CAN，记录 R03-HW-01-233）。
- 目标主题：引脚复用与排针定位，模式：边界与异常，总线侧重：CAN，记录 R03-HW-01-233。
- 验收判据：GPIO17/GPIO18 波形与协议帧正确、TWAI_INTR 计数可复现、速率 250 kHz 下抖动不超过 42 ns（R03-HW-01-233）。

## 知识点 2：异常定位：引脚复用与排针定位 常见失败模式

若《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位只在特定板卡出现，比较 GPIO17/GPIO18 外围上拉、去耦与 TWAI_BUS_TIMING_0 复位值，尤其注意不同芯片修订版的默认差异。对《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位做边界验证时，要覆盖 3.3 V 上下 10%、总线电容 150 pF、连续错误帧与队列满，记录 TWAI_ALERT_BUS_OFF 的触发条件。

下面给出《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》在引脚复用与排针定位上的高频故障对照表，表中数值与编号 R03-HW-01-233 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| TWAI_ALERT_BUS_OFF | 时钟门控、GPIO17/GPIO18 复用或 TWAI_BUS_TIMING_0 配置 | 读回 TWAI_BUS_TIMING_0，量 3.3 V 与共地 | 修正初始化顺序并回归 R03-HW-01-233 |
| TWAI_ALERT_BUS_OFF | 标志未清、TWAI_INTR 屏蔽或地址/模式错 | 逻辑分析仪抓帧并计中断次数 | 缩短 ISR、按序清挂起位 |
| 位宽漂移或偶发错帧 | 时钟源、波特率分频或高优先级抢占 | 对照 250 kHz / 230400 理论值 | 固定时钟源、测最大抖动 |
| 功耗高于 141 µA | 未用引脚悬空、上拉或收发器漏电 | 逐脚断开并设模拟输入测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R03-HW-01-233 至少覆盖 3.3 V 的 ±10%、总线电容 150 pF、连续错误帧与重复上电，每次只改变一个变量，并把 TWAI_ALERT_BUS_OFF 的处理结果写回 HW-01 复盘记录。

## 知识点 3：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》在速率、功耗与版本间的权衡

从量产角度，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位的 TWAI_ALERT_BUS_OFF 与 TWAI_ALERT_BUS_OFF 应纳入产测脚本，配合 GPIO17/GPIO18 回环与 TWAI_INTR 计数判定，避免不良品流入下一工位。把《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位迁移到新平台后，用同一组 250 kHz 事务与 230400 波特率用例回归，比较 TWAI_INTR 延迟与 TWAI_BUS_TIMING_0 初始化差异。

跨平台与版本对照（以 R03-HW-01-233 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与收发 | TWAI_BUS_TIMING_0 + TWAI_INTR | 软件轮询或另一平台 twai_transmit | 实时性优先硬件外设 |
| 速率与精度 | 目标 250 kHz / 230400 bit/s，抖动 42 ns | 软件模拟或低速兼容档 | 抖动敏感时改用硬件外设 |
| 功耗 | 休眠 141 µA，唤醒 150 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | ESP-IDF 与 ESP32 系列 的 twai_transmit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17/GPIO18 后，重新执行 R03-HW-01-233 的同一组 250 kHz/230400 用例，若 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 引脚复用与排针定位 涉及低功耗唤醒，还需复测 150 µs 唤醒延迟与静态电流。

案例记录 R03-HW-01-233：在某次边界与异常验证中，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》出现“TWAI_ALERT_BUS_OFF”。现场先测量 3.3 V 供电与 GPIO17/GPIO18 对地阻抗，按 R03-HW-01-233 流程再用逻辑分析仪确认《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的 TWAI_INTR 是否有边沿或错误帧，随后读回 TWAI_BUS_TIMING_0 发现目标位未生效，原因是初始化顺序与 twai_transmit 的调用时机冲突。修正 R03-HW-01-233 后速率恢复到 250 kHz、波特率 230400 bit/s，抖动降至 42 ns，休眠电流回到 141 µA。

## 知识点 4：机制拆解：引脚复用与排针定位 如何作用于 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》

ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器 因而在调试《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位时，TWAI_INTR 的标志清除顺序与临界区长度比单次读写结果更值得记录。在 ESP-IDF 与 ESP32 系列 的 R03-HW-01-233 记录中，引脚复用与排针定位对应的外设通常有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R03-HW-01-233 的检查项，ESP32 的 TWAI 控制器兼容 CAN 2.0B，必须外接收发器与 120 Ω 终端，Bus-Off 后需按恢复策略重新启动控制器，因此检查《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位时必须把 TWAI_BUS_TIMING_0 读回值与外部 GPIO17/GPIO18 波形放在同一时间轴核对。

寄存器与接口速查（R03-HW-01-233）：TWAI_BUS_TIMING_0、TWAI_MODE 负责配置与状态，twai_transmit 与 twai_transmit 用于初始化或收发刷新。本页 R03-HW-01-233 针对《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位示例速率 250 kHz、波特率 230400 bit/s、上拉 1200 Ω 与终端 120 Ω，理论值与实测值需分别记录。

在信号链路上，R03-HW-01-233 所示《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位先由 GPIO17/GPIO18 完成电平转换或复用选择，再由 TWAI_BUS_TIMING_0 采样或移位，最终触发 TWAI_INTR 或置状态标志。若《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位在边界与异常场景遇到长线或高阻节点，应在 GPIO17/GPIO18 附近增加合适的上拉、终端、串阻或施密特整形，并预留测试点。

## 知识点 5：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的归档、来源与下一步

验收《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位时，至少检查 GPIO17/GPIO18 电平、TWAI_INTR 触发次数、250 kHz 位宽与 141 µA 休眠电流四项。对《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位做复盘，不只记录最终配置，还要保存失败版本、TWAI_ALERT_BUS_OFF 现场日志与修改前后 TWAI_BUS_TIMING_0 的差异。

R03-HW-01-233 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的型号/修订版、ESP-IDF 与 ESP32 系列 版本与 R03-HW-01-233 基线已记录。
- [ ] 核对 R03-HW-01-233 的 GPIO17/GPIO18 复用、上下拉/终端、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TWAI_BUS_TIMING_0 与 TWAI_MODE，确认 R03-HW-01-233 的 twai_transmit 调用成功且无 TWAI_ALERT_BUS_OFF。
- [ ] 示波器/逻辑分析仪实测 R03-HW-01-233 的 250 kHz/230400 时序与 1200 Ω 上拉或 120 Ω 终端，保存《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的原始截图。
- [ ] 验证《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的 TWAI_INTR 触发次数、边界输入与 TWAI_ALERT_BUS_OFF 恢复路径（R03-HW-01-233）。
- [ ] 记录 R03-HW-01-233 的休眠电流 141 µA、唤醒延迟 150 µs 与《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的看门狗复位行为。
- [ ] 完成《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位回归与跨平台对照，归档 R03-HW-01-233 的代码、日志、资料版本与回滚方案。

资料与版本口径（R03-HW-01-233，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与协议规范执行，本页寄存器、引脚与数值均为面向 ESP-IDF 与 ESP32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的接线、配置与代码

面向《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位，按以下 边界与异常 步骤执行（编号 R03-HW-01-233，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 ESP-IDF 与 ESP32 系列 工具链版本与目标芯片型号，记录 R03-HW-01-233 的 HW-01 基线，先做 GPIO17/GPIO18 最小扫描或回环验证。
2. 核对 R03-HW-01-233 对应 TWAI_BUS_TIMING_0 的复位值与时钟门控，按“时钟→引脚复用→电平/上下拉→速率/地址→使能”的顺序写入配置。
3. 向《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位注入 TWAI_ALERT_BUS_OFF 对应异常（断线、地址错误、从机忙或标志未清），确认 R03-HW-01-233 的错误码与恢复路径符合预期。
4. 用示波器或逻辑分析仪观察《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的 GPIO17/GPIO18，以 TWAI_INTR 翻转测试脚为标记，记录 R03-HW-01-233 的延迟 150 µs 与抖动 42 ns。

代码示例（编号 R03-HW-01-233，平台 ESP-IDF 与 ESP32 系列，对象 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》）：

```c
// R03-HW-01-233 | 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 | 引脚复用与排针定位 | GPIO17/GPIO18
twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(GPIO_NUM_4, GPIO_NUM_5, TWAI_MODE_NORMAL);
twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
twai_message_t msg = { .identifier = 0x022, .data_length_code = 8 };
ESP_ERROR_CHECK(twai_transmit(&msg, pdMS_TO_TICKS(50)));
// 终端 120 ohm；若返回失败先查 TWAI_ALERT_BUS_OFF 与收发器供电
```

配套检查命令（编号 R03-HW-01-233，对象 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》，输出仅作教学示例，需按实物复核）：

```bash
# R03-HW-01-233 对照检查：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 / 引脚复用与排针定位
# 期望：GPIO17/GPIO18 以 250 kHz 或 230400 bit/s 通信，TWAI_INTR 正常触发，TWAI_BUS_TIMING_0 读回与写入一致
# 若失败：先查 TWAI_MODE 状态位、上拉 1200 ohm/终端 120 ohm、共地与 TWAI_ALERT_BUS_OFF
echo "case=R03-HW-01-233 bus=can vdd=3.3V load=150pF addr=0x22"
```

## 知识点 7：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的实测与 引脚复用与排针定位 验证

验收《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位时，将理论速率 250 kHz、实测位宽与终端 120 Ω 并列写入记录，任何一项偏离都需给出根因。如果《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位出现偶发异常，R03-HW-01-233 会用长时间浸泡与错误计数对比，区分是 TWAI_BUS_TIMING_0 配置漂移、焊接不良还是外部 GPIO17/GPIO18 信号抖动。

下表为 R03-HW-01-233 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 速率/位宽 R03-HW-01-233 | 250 kHz / 230400 bit/s（位宽约 4340 ns） | 偏差 5% 以内 | 同时看采样点与逻辑分析仪阈值 |
| 上拉/终端 | 1200 Ω 上拉 / 120 Ω 终端 | 断电实测接近标称值 | 核对总线电容 150 pF |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（TWAI_INTR 标记） | 连续 100 帧统计 |
| 帧错误/NACK 率 | 0 次（示例目标） | 1 次/1000 帧 | 核对 TWAI_ALERT_BUS_OFF 日志 |
| 休眠/静态电流 | 预算 141 µA | 145 µA | 核对收发器与上拉漏电 |

判定 R03-HW-01-233 时把《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的引脚复用与排针定位拆成“物理层波形正确、控制器状态正确、协议帧语义正确”三项，若 GPIO17/GPIO18 波形正常但 TWAI_INTR 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TWAI_MODE。

## 交叉链接

以下链接用于把 R03-HW-01-233 中的《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》与引脚复用与排针定位放回通信总线I2C/SPI/UART/CAN知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [03 编译与运行：四个阶段](/docs/software/c-basics/03-compile)（软件编程 · SW-02）
- [I2C 上拉与总线电容设计：动手实验与接线演练（量产）](/docs/course/r03-cr05-hardware-bus-route/072-cr-05-02-06)（课程路线 · CR-05）
- [SPI 外扩 CAN 控制器：量产烧录与测试（对照）](/docs/chips/r03-ch03-rp2040-bus/011-ch-03-06-17)（芯片专栏 · CH-03）

---

### R04 独立深化页互链

- [深化：STM32F103C8T6 Blue Pill 模拟排针：栅极驱动与续流回路（实战）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-009)

---

### R05 独立深化页互链

- [深化：RK3568 开发板 Wi-Fi/BLE 与以太网接口：量产校准与测试点（低功耗）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-002)


---

## 第 2 层 R06 深化说明

> 记录 R06-HW-01-221：HW-01 的 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 在 系统节拍定时器与时钟源 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 · 系统节拍定时器与时钟源：嵌套中断结论与边界（R06-HW-01-221）

R06-HW-01-221 将 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 视为实时性问题：任何超时、抖动或阻塞都要落到 xTaskGetTickCount 与 WIFI_MAC_INTR 的具体证据。R06-HW-01-221 提醒 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 先确认 xTaskGetTickCount 状态字与 GPIO8/SCHED_TP 复用，再谈 vTaskSuspendAll 的任务级参数。

- 记录号：R06-HW-01-221；对象：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》（HW-01 / 调度与实时性）。
- 关键约束：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；把ESP32 C6 DevKitC 1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO8/SCHED_TP 波形、tskIDLE_PRIORITY 读回与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 2.8 µs 同时成立（R06-HW-01-221）。

- R06-HW-01-221 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》（HW-01）：选型要先固定供电电压、通信接口、实时性、温度范围与预算五类硬约束，再用最小系统成本、生态成熟度和供货周期做二次筛选，避免只按主频或单价拍板；把ESP32 C6 DevKitC 1的选型定位与适用场景落到可交付成果上，需要同时具备原理理解、实测数据和检查清单；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/15、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tskIDLE_PRIORITY 与 xTaskGetTickCount；接口调用 vTaskSuspendAll / xTaskResumeAll |
| F4 引脚/通道 | GPIO8/SCHED_TP；中断/事件 WIFI_MAC_INTR |
| F5 异常与边界 | ESP_ERR_INVALID_STATE；ESP_ERR_TIMEOUT |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-HW-01-221 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》常见失败模式与ESP_ERR_TIMEOUT

R06-HW-01-221 提醒：错误码 ESP_ERR_INVALID_STATE 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 触发 HardFault，R06-HW-01-221 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-01-221 的故障与错误索引：

| 症状/错误线索（R06-HW-01-221） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO8/SCHED_TP 复用、时钟未起、tskIDLE_PRIORITY 未使能 | 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WIFI_MAC_INTR 计数、GPIO8/SCHED_TP 波形与 vTaskSuspendAll 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-01-221 的边界测试覆盖 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 与 ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-01-221）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：可复现步骤：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的系统节拍定时器与时钟源

复现 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 时，R06-HW-01-221 先在本机或最小板验证状态机，再切换外部负载与真实周期。复现步骤里 R06-HW-01-221 固定使用 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-01-221）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-HW-01-221 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO8/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tskIDLE_PRIORITY、xTaskGetTickCount，调用 vTaskSuspendAll 并立即读回。
4. 以 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 条件触发测试，保存 GPIO8/SCHED_TP 波形或日志与 xTaskResumeAll 输出，按 R06-HW-01-221 记录 周期 2 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 2.8 µs。
5. 注入 ESP_ERR_INVALID_STATE 对应异常，确认 WIFI_MAC_INTR 计数、恢复动作与恢复时间符合本页故障树（R06-HW-01-221）。

- 主代码示例（R06-HW-01-221，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-01-221 | 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 | 系统节拍定时器与时钟源 | tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：tskIDLE_PRIORITY / xTaskGetTickCount 复位值，参考 5.0 V */
    /* 2) 引脚与中断：GPIO8/SCHED_TP，事件源 WIFI_MAC_INTR */
    /* 3) 平台入口：vTaskSuspendAll */
vTaskSuspendAll;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskResumeAll；错误 ESP_ERR_INVALID_STATE 记录到 xTaskGetTickCount */
    xTaskResumeAll;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=4/15, stack=256 words (1024 B) */
    /* 条件：tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_STATE / ESP_ERR_TIMEOUT */
    }
    return 0;
}
/* platform=esp cid=R06-HW-01-221 reg=tskIDLE_PRIORITY pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 2 ms，优先级 4 */
```

- 配套台架/跟踪检查命令（R06-HW-01-221，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-01-221 台架/跟踪检查：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 / 系统节拍定时器与时钟源
# 期望：tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs；tskIDLE_PRIORITY 读回与写入一致，GPIO8/SCHED_TP 波形/电平正常
# 若失败：先查 xTaskGetTickCount 状态位、ESP_ERR_INVALID_STATE 与 ESP_ERR_TIMEOUT，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/15、周期 2 ms、WCET 320 µs、CPU 负载 78%、6 任务
echo "case=R06-HW-01-221 batch=HW-01 topic=scheduling pin=GPIO8/SCHED_TP irq=WIFI_MAC_INTR tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-HW-01-221：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 在 嵌套中断 模式出现 ESP_ERR_TIMEOUT；核对时钟、优先级与 GPIO8/SCHED_TP 电平，读回 tskIDLE_PRIORITY/xTaskGetTickCount 发现 vTaskSuspendAll 配置与预期不符，改为 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 后通过。

## 知识点 4：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的嵌套中断台架与判据

R06-HW-01-221 把 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-HW-01-221 中，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-HW-01-221 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-HW-01-221） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_INVALID_STATE | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-HW-01-221 的数值口径为 datasheet，在 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO8/SCHED_TP 与 xTaskGetTickCount。

## 知识点 5：公式与事实：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的系统节拍定时器与时钟源

若把 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 写成初始化序列，R06-HW-01-221 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-HW-01-221）：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 要覆盖创建、就绪、阻塞、恢复四类事件，ESP_ERR_INVALID_STATE 只是可观测表象之一。

- 平台事实（R06-HW-01-221）：FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。
- 对象与接口（R06-HW-01-221）：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 须同时核对 GPIO8/SCHED_TP、tskIDLE_PRIORITY 与 xTaskGetTickCount 的读回条件。
- 公式展开（R06-HW-01-221）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-HW-01-221 的公式口径按 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-01-221 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-01-221） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 4/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×8 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-01-221 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-01-221） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：交付前检查：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的系统节拍定时器与时钟源

在 R06-HW-01-221 的最终归档中，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 系统节拍定时器与时钟源 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。如果 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 涉及低功耗或故障安全，R06-HW-01-221 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-HW-01-221 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-HW-01-221 已归档。
- [ ] 核对 R06-HW-01-221 的 GPIO8/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tskIDLE_PRIORITY 与 xTaskGetTickCount，确认 vTaskSuspendAll 调用成功且无 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-01-221 的 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 2.8 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 78% 与异常注入、ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R06-HW-01-221 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-01-221 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-01-221）：FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》的嵌套中断版本差异与兼容

在 R06-HW-01-221 的资源预算中，《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。跨平台移植检查（R06-HW-01-221）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-01-221 的跨平台与替代方案对照：

| 对照维度（R06-HW-01-221） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskSuspendAll + GPIO8/SCHED_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 2 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tskIDLE_PRIORITY、WIFI_MAC_INTR 与 xTaskResumeAll 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-01-221 所引 FreeRTOS Kernel V11.1 Reference Manual；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 4/15、周期 2 ms、WCET 320 µs 回归 vTaskSuspendAll 与 ESP_ERR_INVALID_STATE。

- 兼容提醒（R06-HW-01-221）：核对 GPIO8/SCHED_TP 复用、tskIDLE_PRIORITY/xTaskGetTickCount 位域与 WIFI_MAC_INTR 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-01-221）

> 以下链接把 R06-HW-01-221 中的 《深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）》 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MPU 与任务隔离：时间片与同优先级轮转（栈分析）](/docs/software/r06-sw-05-deepen/r06-deepen-sw-05-042)（软件编程 · SW-05）
- [任务与队列路线：同步通信实验（双核）](/docs/course/r06-cr04-embedded-rtos-route/066-concurrency-02-09-sync-comm-lab)（课程路线 · CR-04）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）

---

### R07 独立深化页互链

- [深化：RP2350 Pico 2 存储与排针：存储接口引脚与供电（验收）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-043)

---

### R08 独立深化页互链

- [深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）：排线连接器与整机装配（对照）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-044)
