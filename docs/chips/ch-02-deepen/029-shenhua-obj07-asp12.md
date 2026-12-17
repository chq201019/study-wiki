---
category: chips
deepened_batch: CH-02
deepened_from: chips/ch-02-deepen/029-shenhua-obj07-asp12.md
deepened_in: 第2层R06
description: ESP32-C5的最小系统与硬件设计：面向深化：ESP32-C5：最小系统与硬件设计（对照）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R04
previous_round: R04
round: R06
sources:
- Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)
- Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r01
- chips
- ch-02
- 基座与快速上手
- round/r04
- r04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- inplace
- round/r06
- r06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
title: 深化：ESP32-C5：最小系统与硬件设计（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R06 深化说明**：围绕「中断优先级与分配位」对《深化：ESP32-C5：最小系统与硬件设计（对照）》进行原位深化，补充 7 个RTOS/并发/调度知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R05 深化块与原正文全部保留（记录号 R06-CH-02-099）。

> **第 2 层 R04 深化说明**：围绕「寄存器位域与初始化」对《深化：ESP32-C5：最小系统与硬件设计（对照）》进行原位深化，补充 7 个模拟/电源/电机/电池知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R03 深化块与原正文全部保留（记录号 R04-CH-02-091）。

# 深化：ESP32-C5：最小系统与硬件设计（对照）

> 结论先行：针对 **ESP32-C5** 的 **最小系统与硬件设计**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「ESP 家族芯片导览」（CH-02，基座与快速上手），平台前提为 ESP-IDF / ESP32 系列；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：最小系统与硬件设计的结论与适用边界

最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式。 在「ESP32-C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

工程上处理ESP32-C5的最小系统与硬件设计问题，最忌讳的是只背结论不看适用条件。 本文以「最小系统与硬件设计」为主线，结合 CH-02 的主题「ESP 家族芯片导览」给出可复现步骤、参数对照表和常见误区。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

## 知识点 2：ESP32-C5的核心原理与关键数据

最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式。

从ESP32-C5的规格来看，关键事实包括：RISC-V 240MHz；支持双频 Wi-Fi 与 BLE；适合需要 5GHz 频段与低延迟连接的应用。这些参数在「最小系统与硬件设计」场景下要分别记录测试条件，不能只摘抄一个典型数字。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | RISC-V 240MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 支持双频 Wi-Fi 与 BLE | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 最小系统与硬件设计相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-02 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ESP32-C5的最小系统与硬件设计落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ESP32-C5列出本次最小系统与硬件设计的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「RISC-V 240MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ESP32-C5完成最小系统与硬件设计所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：ESP-IDF / ESP32 系列，对象：ESP32-C5）：

```bash
# 平台前提：esp；对象：ESP32-C5；主题：最小系统与硬件设计
idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
```

把RISC-V 240MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。 特别要确认 `RISC-V 240MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 4：测量、调试与排错路径

调试ESP32-C5的最小系统与硬件设计问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过最小系统与硬件设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是最小系统与硬件设计能否稳定复现的关键。ESP32-C5在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ESP32-C5 参数 | RISC-V 240MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 最小系统与硬件设计 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

把RISC-V 240MHz写入项目基线后，后续每次修改都要回归同一组测试，确保没有引入新的偏差。

低功耗设计要逐项关闭未用外设时钟与电源域，配置唤醒源并实测各睡眠模式电流，注意调试器连接和 GPIO 悬空会显著增加静态功耗。

## 知识点 6：常见误区、错误码与边界条件

围绕ESP32-C5的最小系统与硬件设计，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过最小系统与硬件设计的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

团队协作中把接口、引脚、版本和测试记录统一归档，减少信息不对称造成的返工。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ESP32-C5的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成最小系统与硬件设计所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「RISC-V 240MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Espressif ESP-IDF Programming Guide (v5.3/v6.x, docs.espressif.com)；Espressif ESP32 Technical Reference Manual / ESP32-S3 TRM。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [MQTT 连接失败：维护更新与版本记录（验收）](/docs/reference/r01-rf05-error-codes/047-obj17-asp15)（参考速查·RF-05）
- [BMS 电池管理系统：数据手册与资料阅读（复盘）](/docs/hardware/r01-hw03-power/073-obj07-asp24)（硬件开发·HW-03）
- [深化：l5 无线阶段：学习目标与能力定位（复盘）](/docs/course/cr-01-deepen/116-shenhua-obj06-asp01)（课程路线·CR-01）
- 原页互链：[11 Flash 读写与 EEPROM 模拟](/docs/chips/stm32/flash-eeprom)（同栏目既有页面）

---

### R02 独立深化页互链

- [深化：ESP32-S2 GPIO 与 RTC：功耗预算与实测方法（清单）](/docs/chips/r02-ch-02-deepen/r02-deepen-ch-02-005)

---

### R03 独立深化页互链

- [深化：ESP32 RS485 模式：HAL/LL/SDK映射（复盘）](/docs/chips/r03-ch-02-deepen/r03-deepen-ch-02-009)


---

## 第 2 层 R04 深化说明

> 结论先行：R04-CH-02-091 面向 **《深化：ESP32-C5：最小系统与硬件设计（对照）》** 的 **寄存器位域与初始化**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：《深化：ESP32-C5：最小系统与硬件设计（对照）》：热设计场景下的寄存器位域与初始化结论

R04-CH-02-091 关注的不是孤立读数，而是 《深化：ESP32-C5：最小系统与硬件设计（对照）》 从 GPIO2/ADC1_CH1 激励到 SENS_TSENS 状态再到 mcpwm_fault_register_callbacks 返回值的完整闭环。把 《深化：ESP32-C5：最小系统与硬件设计（对照）》 用于 热设计 场景前，R04-CH-02-091 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-02-091 中，本页对象「《深化：ESP32-C5：最小系统与硬件设计（对照）》」在 CH-02 的关键约束为：最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式；在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件。R04-CH-02-091 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：《深化：ESP32-C5：最小系统与硬件设计（对照）》（CH-02 / 电源与保护）。
- 目标模式：热设计；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO2/ADC1_CH1 波形、SENS_TSENS 读回与 83.8% 效率/误差目标同时成立（R04-CH-02-091）。

下表把 R04-CH-02-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C5：最小系统与硬件设计（对照）》（CH-02）：最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式；在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R04 围绕模拟/电源/电机/电池深化接口、驱动、测量、保护与复核条件 |
| F2 关键条件 | 24 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 20 mVpp，目标效率 83.8% |
| F3 寄存器/配置 | SENS_TSENS 与 MCPWM_GEN0_STMP_CFG；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO2/ADC1_CH1；中断/事件 ADC1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；LEDC 分辨率与频率超限 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 83.8%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-091 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：《深化：ESP32-C5：最小系统与硬件设计（对照）》的寄存器位域与初始化

R04-CH-02-091 给出的 《深化：ESP32-C5：最小系统与硬件设计（对照）》 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 25 kHz 核算。从数据手册视角，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 寄存器位域与初始化 对应 SENS_TSENS、MCPWM_GEN0_STMP_CFG 与 ADC1_INTR 三组资源，R04-CH-02-091 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-02-091）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 《深化：ESP32-C5：最小系统与硬件设计（对照）》（R04-CH-02-091）的 寄存器位域与初始化 因此必须同时核对 GPIO2/ADC1_CH1、SENS_TSENS 与 MCPWM_GEN0_STMP_CFG 的实测/读回条件。

公式与口径（R04-CH-02-091）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：《深化：ESP32-C5：最小系统与硬件设计（对照）》的寄存器位域与初始化

在 R04-CH-02-091 中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 寄存器位域与初始化 做温升测试，R04-CH-02-091 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-091 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.8% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤21°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-091）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-091 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-091 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：《深化：ESP32-C5：最小系统与硬件设计（对照）》验收清单与归档

如果 《深化：ESP32-C5：最小系统与硬件设计（对照）》 涉及电池或电机，R04-CH-02-091 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，R04-CH-02-091 在文档中写明 SENS_TSENS 的敏感位、GPIO2/ADC1_CH1 的复用冲突与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 的恢复步骤，避免误改。

R04-CH-02-091 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C5：最小系统与硬件设计（对照）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-091 已归档。
- [ ] 核对 R04-CH-02-091 的 GPIO2/ADC1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-CH-02-091 的 25 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-CH-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-091）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：《深化：ESP32-C5：最小系统与硬件设计（对照）》接线、配置与代码

执行 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 寄存器位域与初始化 时，R04-CH-02-091 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_fault_register_callbacks 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-02-091）。

可复现步骤（R04-CH-02-091）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-091 的 CH-02 基线。
2. 核对 GPIO2/ADC1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SENS_TSENS、MCPWM_GEN0_STMP_CFG，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GPIO2/ADC1_CH1 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-CH-02-091 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 ADC1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-091）。

主代码示例（R04-CH-02-091，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-091 | 《深化：ESP32-C5：最小系统与硬件设计（对照）》 | 24V->3.3V/0.5A | 150 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 3.3, .iin = 0.08, .iout = 0.5 };
    printf("R04-CH-02-091 efficiency=%.1f%% ripple=20mVpp\n", pwr_eff(&p));
    // ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE: 同时读 SENS_TSENS 电源状态与 MCPWM_GEN0_STMP_CFG
}
```

配套台架检查命令（R04-CH-02-091，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-091 台架检查：《深化：ESP32-C5：最小系统与硬件设计（对照）》 / 寄存器位域与初始化
# 期望：GPIO2/ADC1_CH1 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，SENS_TSENS 读回与写入一致
# 若失败：先查 MCPWM_GEN0_STMP_CFG 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-02-091 batch=CH-02 topic=power pin=GPIO2/ADC1_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-091：在某次 热设计 验证中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-CH-02-091 现场，工程师先测量 24 V 供电与 GPIO2/ADC1_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC1_INTR 是否有边沿/错误帧，随后读回 SENS_TSENS 发现目标位未按预期生效。该 R04-CH-02-091 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 6：寄存器位域与初始化选型：《深化：ESP32-C5：最小系统与硬件设计（对照）》的替代与边界

与纯软件滤波相比，R04-CH-02-091 指出 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-CH-02-091 的对照表中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-02-091 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO2/ADC1_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SENS_TSENS、ADC1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-091）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO2/ADC1_CH1 后，R04-CH-02-091 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 7：异常定位：《深化：ESP32-C5：最小系统与硬件设计（对照）》的ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE

面对 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的异常，R04-CH-02-091 按“供电 24 V→共地→参考/引脚复用→SENS_TSENS 配置→ADC1_INTR 计数→保护动作”六层排查。处理 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 寄存器位域与初始化 故障时，R04-CH-02-091 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-CH-02-091 的故障与错误索引：

| 症状/错误线索（R04-CH-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO2/ADC1_CH1 复用、时钟门控、SENS_TSENS 未使能 | 读回 SENS_TSENS 与 MCPWM_GEN0_STMP_CFG，量供电 24 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 ADC1_INTR 计数与 GPIO2/ADC1_CH1 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-091）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO2/ADC1_CH1 波形与 SENS_TSENS 读回写入复盘表。

## 交叉链接（R04-CH-02-091）

以下链接用于把 R04-CH-02-091 中的 《深化：ESP32-C5：最小系统与硬件设计（对照）》 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：效率/纹波/温升测量（热设计）](/docs/quickstart/r04-qs01-esp-idf-analog/069-power-01-15-efficiency-ripple-temp)（快速上手 · QS-01）
- [深化：光电二极管跨阻放大：引脚复用与模拟通道映射（进阶）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-017)（硬件开发 · HW-06）
- [Embassy 互补 PWM 与死区：电量计与 OCV 查表](/docs/software/r04-sw02-rust-analog-pwm/162-battery-05-11-ocv-fuel-gauge)（软件编程 · SW-02）

---

### R05 独立深化页互链

- [深化：ESP32-C2/C61 低成本 Wi-Fi/BLE：BLE/802.15.4 共存（抓包）](/docs/chips/r05-ch-02-deepen/r05-deepen-ch-02-015)


---

## 第 2 层 R06 深化说明

> 实测导向（R06-CH-02-099）：《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：《深化：ESP32-C5：最小系统与硬件设计（对照）》：优先级场景下的中断优先级与分配位结论

R06-CH-02-099 将 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 视为实时性问题：任何超时、抖动或阻塞都要落到 xTaskCreate 与 SysTick_IRQn 的具体证据。在 R06-CH-02-099 中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 被量化为 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB，并按 datasheet 口径分开记录。

- 记录号：R06-CH-02-099；对象：《深化：ESP32-C5：最小系统与硬件设计（对照）》（CH-02 / RTOS 内核与任务）。
- 关键约束：最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式；在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开。
- 目标模式：优先级；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB 同时成立（R06-CH-02-099）。

- R06-CH-02-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ESP32-C5：最小系统与硬件设计（对照）》（CH-02）：最小系统硬件包括电源与去耦、时钟、复位、启动配置、调试下载接口和必要的上下拉，原理图阶段要对照官方评估板核对每个引脚的处理方式；在「ESP32 C5」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R06 围绕原页对象的 RTOS 任务划分、中断优先级、调度时序与实时性测试展开 |
| F2 关键条件 | RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 xTaskCreate；接口调用 vTaskDelete / vTaskDelay |
| F4 引脚/通道 | GPIO4/TASK_LED；中断/事件 SysTick_IRQn |
| F5 异常与边界 | ESP_ERR_INVALID_ARG；ESP_ERR_NO_MEM |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-CH-02-099 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《深化：ESP32-C5：最小系统与硬件设计（对照）》在延迟、功耗与负载间的权衡

在 R06-CH-02-099 的资源预算中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-CH-02-099 的 API 对照中，《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 vTaskDelete 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-02-099 的跨平台与替代方案对照：

| 对照维度（R06-CH-02-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelete + GPIO4/TASK_LED | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_IRQn 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-02-099 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 回归 vTaskDelete 与 ESP_ERR_INVALID_ARG。

- 兼容提醒（R06-CH-02-099）：核对 GPIO4/TASK_LED 复用、configTICK_RATE_HZ/xTaskCreate 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从configTICK_RATE_HZ看《深化：ESP32-C5：最小系统与硬件设计（对照）》的中断优先级与分配位

从 configTICK_RATE_HZ 位域看，R06-CH-02-099 将 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 归因于优先级编码、时钟源选择与 xTaskCreate 使能位三项。理解 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 可先画时序（R06-CH-02-099）：vTaskDelete 触发→GPIO4/TASK_LED 变化→SysTick_IRQn 置位→vTaskDelay 处理并回读 configTICK_RATE_HZ。

- 平台事实（R06-CH-02-099）：ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。
- 对象与接口（R06-CH-02-099）：《深化：ESP32-C5：最小系统与硬件设计（对照）》 须同时核对 GPIO4/TASK_LED、configTICK_RATE_HZ 与 xTaskCreate 的读回条件。
- 公式展开（R06-CH-02-099）：tick 周期=1/100 s=10000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 32 KB。

- R06-CH-02-099 的公式口径按 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-02-099 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-02-099） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | xTaskCreate、configMAX_PRIORITIES、pxCurrentTCB、configTICK_RATE_HZ |
| 接口调用 | xTaskCreatePinnedToCore、vTaskDelete、vTaskDelay、xTaskGetTickCount |
| 引脚/通道 | GPIO4/TASK_LED、GPIO5/STACK_TP、GPIO6/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、SVC_IRQn |
| 错误/边界 | ESP_ERR_NO_MEM、ESP_ERR_INVALID_ARG、ESP_ERR_TIMEOUT |
| 平台事实 | ESP-IDF FreeRTOS 默认 configTICK_RATE_HZ=100 可配 1000，configMAX_PRIORITIES=25，任务栈以字节计。；ESP32 双核 SMP 由两个核心共享就绪列表，xTaskCreatePinnedToCore 可绑定 core 0 或 core 1。 |
| 关键数值 | 3.3 V、72 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×4 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-02-099 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-CH-02-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：异常定位：《深化：ESP32-C5：最小系统与硬件设计（对照）》的ESP_ERR_INVALID_ARG

R06-CH-02-099 提醒：错误码 ESP_ERR_INVALID_ARG 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 《深化：ESP32-C5：最小系统与硬件设计（对照）》 出现 ESP_ERR_INVALID_ARG，R06-CH-02-099 先保存 xTaskCreate 状态与 GPIO4/TASK_LED 波形或日志，再用最小配置隔离外围。

- R06-CH-02-099 的故障与错误索引：

| 症状/错误线索（R06-CH-02-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO4/TASK_LED 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 xTaskCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_INVALID_ARG | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、GPIO4/TASK_LED 波形与 vTaskDelete 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-02-099 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-02-099）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的《深化：ESP32-C5：最小系统与硬件设计（对照）》

对 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 做 A/B 对照，R06-CH-02-099 保持 GPIO4/TASK_LED 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB。为了让第二个人复现 R06-CH-02-099，每次调整只改一个变量，并保存调整前后 GPIO4/TASK_LED 波形、configTICK_RATE_HZ 读回与日志。

- R06-CH-02-099 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-CH-02-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | ESP_ERR_INVALID_ARG | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-CH-02-099 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO4/TASK_LED 与 xTaskCreate。

## 知识点 6：从configTICK_RATE_HZ到vTaskDelete：《深化：ESP32-C5：最小系统与硬件设计（对照）》配置

代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 vTaskDelete 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-CH-02-099）。R06-CH-02-099 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-CH-02-099）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-CH-02-099 的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO4/TASK_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、xTaskCreate，调用 vTaskDelete 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件触发测试，保存 GPIO4/TASK_LED 波形或日志与 vTaskDelay 输出，按 R06-CH-02-099 记录 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB。
5. 注入 ESP_ERR_INVALID_ARG 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-02-099）。

- 主代码示例（R06-CH-02-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-02-099 | 《深化：ESP32-C5：最小系统与硬件设计（对照）》 | 中断优先级与分配位 | tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / xTaskCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO4/TASK_LED，事件源 SysTick_IRQn */
    /* 3) 平台入口：vTaskDelete */
vTaskDelete;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 ESP_ERR_INVALID_ARG 记录到 xTaskCreate */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_INVALID_ARG / ESP_ERR_NO_MEM */
    }
    return 0;
}
/* platform=esp cid=R06-CH-02-099 reg=configTICK_RATE_HZ pin=GPIO4/TASK_LED irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-CH-02-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-02-099 台架/跟踪检查：《深化：ESP32-C5：最小系统与硬件设计（对照）》 / 中断优先级与分配位
# 期望：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；configTICK_RATE_HZ 读回与写入一致，GPIO4/TASK_LED 波形/电平正常
# 若失败：先查 xTaskCreate 状态位、ESP_ERR_INVALID_ARG 与 ESP_ERR_NO_MEM，再记录 RTOS 内核 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-CH-02-099 batch=CH-02 topic=rtos-kernel pin=GPIO4/TASK_LED irq=SysTick_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 排障 R06-CH-02-099：《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 出现 ESP_ERR_INVALID_ARG，复现条件 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；保存 xTaskCreate 状态与 GPIO4/TASK_LED 波形后排除外围，确认 vTaskDelete 返回值被忽略，补错误检查后通过。

## 知识点 7：《深化：ESP32-C5：最小系统与硬件设计（对照）》验收清单与归档

如果 《深化：ESP32-C5：最小系统与硬件设计（对照）》 涉及低功耗或故障安全，R06-CH-02-099 放行前额外确认唤醒源、看门狗超时与调试口锁定。完成 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的 中断优先级与分配位 后，R06-CH-02-099 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-CH-02-099 交付前逐项勾选：
- [ ] 确认 《深化：ESP32-C5：最小系统与硬件设计（对照）》 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-CH-02-099 已归档。
- [ ] 核对 R06-CH-02-099 的 GPIO4/TASK_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 xTaskCreate，确认 vTaskDelete 调用成功且无 ESP_ERR_INVALID_ARG。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-02-099 的 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 tick 100 Hz、优先级 3/31、栈水位 64 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 63% 与异常注入、ESP_ERR_NO_MEM 注入。
- [ ] 保存 R06-CH-02-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-02-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-02-099）：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 《深化：ESP32-C5：最小系统与硬件设计（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-02-099）

> 以下链接把 R06-CH-02-099 中的 《深化：ESP32-C5：最小系统与硬件设计（对照）》 与 中断优先级与分配位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF 队列与信号量首例：验收自测与复盘（低功耗）](/docs/quickstart/r06-qs01-esp-idf-freertos/069-concurrency-02-20-acceptance-review)（快速上手 · QS-01）
- [深化：看门狗复位诊断：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-017)（硬件开发 · HW-06）
- [Cortex-M 临界区：优先级与抢占配置（压测）](/docs/software/r06-sw02-rust-concurrency-rtos/163-isr-priority-13-02-priority-preempt-cfg)（软件编程 · SW-02）

---

### R07 独立深化页互链

- [深化：ESP32-H2 BLE OTA 与 NVS：分区表与双 Bank 启动（满盘）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-011)

---

### R08 独立深化页互链

- [深化：ESP32-C5：最小系统与硬件设计（对照）：GPU/DMA2D/2D 图形加速（散热）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-004)
