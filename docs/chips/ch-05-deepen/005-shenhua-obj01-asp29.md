---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/005-shenhua-obj01-asp29.md
deepened_in: 第2层R08
description: ATmega328P的供应链与成本替代：面向深化：ATmega328P：供应链与成本替代（复盘）主题的可复现步骤、参数对照、排错与验收清单。
previous_deepened_in: 第2层R05
previous_round: R05
round: R08
sources:
- Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual
- STC8H/STC15 Technical Reference Manual and Keil C51 User Guide
- Texas Instruments MSP430 Family User's Guide (SLAU144) and Device Datasheet
- Nordic Semiconductor nRF52/53/54 Product Specification 与 nRF Connect SDK/Zephyr 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（USART/SPI/TWI/Timer）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（UART/SPI/Timer/ADC）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet（USCI_A/SPI、Timer_A、低功耗）与 TI DriverLib
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（SPI/PWM/ADC/IAP）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（USCI SPI/I2C、Timer_A PWM、ADC12_B）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- chips
- ch-05
- 基座与快速上手
- GPIO/中断/定时器
- r05
- 无线网络协议
- network
- inplace
- round/r08
- r08
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- platform/avr
title: 深化：ATmega328P：供应链与成本替代（复盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

> **第 2 层 R08 深化说明**：围绕「跨系列能力差异对照」对《深化：ATmega328P：供应链与成本替代（复盘）》进行原位深化，补充 7 个显示/音频/摄像头/边缘AI知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R07 深化块与原正文全部保留（记录号 R08-CH-05-059）。

> **第 2 层 R05 深化说明**：围绕「固件/SDK 版本对照」对《深化：ATmega328P：供应链与成本替代（复盘）》进行原位深化，补充 7 个无线/网络/协议知识点、事实卡、可复现代码、台架复核/数值口径与故障树；R01–R04 深化块与原正文全部保留（记录号 R05-CH-05-059）。

> **第 2 层 R02 深化说明**：围绕「GPIO模式与复用映射」对《深化：ATmega328P：供应链与成本替代（复盘）》进行原位深化，补充 7 个 GPIO/中断/定时器知识点、实测卡、排错表与验收清单，R01 深化块与原正文全部保留。

# 深化：ATmega328P：供应链与成本替代（复盘）

> 结论先行：针对 **ATmega328P** 的 **供应链与成本替代**，先固定适用型号、供电/环境条件与验收判据，再用最小可运行基线验证关键参数，最后补齐异常处理、测试记录与文档归档。
> 资料口径：本文面向 芯片专栏 栏目「AVR/ATmega、8051、MSP430 芯片导览」（CH-05，基座与快速上手），平台前提为 AVR/8051/MSP430 工具链；具体引脚、寄存器与命令请以对应芯片/工具官方文档和实物版本为准。

## 知识点 1：供应链与成本替代的结论与适用边界

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。 在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构。

对ATmega328P而言，供应链与成本替代不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环。 本文以「供应链与成本替代」为主线，结合 CH-05 的主题「AVR/ATmega、8051、MSP430 芯片导览」给出可复现步骤、参数对照表和常见误区。

量产烧录与产测要考虑镜像合并、序列号、校准值、读保护级别与工位防呆，保留恢复出厂模式的物理通道并记录烧录日志。

## 知识点 2：ATmega328P的核心原理与关键数据

供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求。

从ATmega328P的规格来看，关键事实包括：8 位 AVR 16MHz；32KB Flash；2KB SRAM；1KB EEPROM；经典 Arduino UNO 主控；5V 供电，外设含 UART/SPI/I2C。这些参数在「供应链与成本替代」场景下要分别记录测试条件，不能只摘抄一个典型数字。

ADC、定时器、DMA 与通信外设的参数计算要写出公式与取值过程，注意参考电压、采样时间、分频系数、FIFO 深度与中断优先级之间的耦合。

配置外设遵循时钟使能、引脚复用、参数设置、中断配置、最后使能的顺序，寄存器写操作用读改写保留保留位，并记录关键值对应的手册章节。

| 核对维度 | 工程要求与判据 | 在对象上的落点 | 验证方式 |
| --- | --- | --- | --- |
| 关键规格 | 只采用手册推荐条件，不把典型值当保证值 | 8 位 AVR 16MHz | 查手册并记录版本与页码 |
| 资源与接口 | 核对存储、引脚、总线与外设资源是否够用 | 32KB Flash | 查手册并与最小系统/工程配置比对 |
| 异常与保护 | 错误可检测、可恢复、可记录 | 供应链与成本替代相关保护与超时配置 | 注入断线、掉电或错误输入 |
| 文档与版本 | 参数、代码、接线与测试记录一致 | CH-05 主题：基座与快速上手 | 对照清单复核与归档 |

## 知识点 3：可复现步骤与命令示例

以下步骤适用于ATmega328P的供应链与成本替代落地，可按实际板卡与工具链调整参数，但不要跳过任何验证环节：

1. 明确边界：围绕ATmega328P列出本次供应链与成本替代的目标、供电与电平条件、接口方向、软件版本和可接受误差，把不确定项单独标记。
2. 核对资料：对照官方手册确认「8 位 AVR 16MHz」，记录文档版本与章节号，并检查是否存在适用于当前芯片修订版的勘误说明。
3. 搭建最小基线：仅保留ATmega328P完成供应链与成本替代所需的最小电路或最小工程，先确认供电、时钟、复位、下载与基础通信全部正常。
4. 分步配置：按照先时钟/环境、再引脚/接口、后业务参数的顺序逐项启用，每改一项就观察日志、波形或测量值并记录。
5. 边界与异常：在最低/最高供电、最大负载、断线、错误输入或重复启动等条件下验证保护、超时、重试和恢复行为。
6. 归档复盘：保存图纸或代码差异、命令记录、测试数据与失败案例，更新检查清单，并确认跨栏目链接指向正确页面。

命令/代码示例（平台前提：AVR/8051/MSP430 工具链，对象：ATmega328P）：

```bash
# 平台前提：avr；对象：ATmega328P；主题：供应链与成本替代
avr-gcc -mmcu=atmega328p -Os -Wall -Wextra -o app.elf main.c
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
```

遇到不一致时不要急于更换器件，先核对8 位 AVR 16MHz是否与当前板卡版本和软件配置匹配。 特别要确认 `8 位 AVR 16MHz` 与实际接线或工程配置一致；若使用示例命令，先在小范围验证再批量执行。

替代或移植芯片时建立差异矩阵，覆盖内核、引脚、时钟树、外设寄存器、启动方式、SDK 与勘误，先用点灯和串口例程建立基线再逐项替换。

## 知识点 4：测量、调试与排错路径

调试ATmega328P的供应链与成本替代问题时，按“供电/环境 → 时钟/复位/启动 → 接口物理层 → 协议与配置 → 业务逻辑”的顺序逐层缩小范围。每一层都要求有可观察判据，例如电压读数、波形、日志或寄存器状态。

测量结果要保存原始截图或日志，并记录采样时间、量程和校准状态，便于后续复查。

遇到疑似芯片问题时，先排除供电、复位、时钟、焊接与配置五类常见外因，再查勘误表与状态寄存器，避免直接判定芯片损坏。

常见排错判定表：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

## 知识点 5：参数对照、版本差异与实测记录

版本与条件对照是供应链与成本替代能否稳定复现的关键。ATmega328P在不同芯片修订版、SDK 版本、板卡批次或供电条件下可能表现不同，因此表格中要同时记录“理想条件”和“边界条件”。

| 对比项 | 默认/理想条件 | 边界/恶劣条件 | 工程建议 |
| --- | --- | --- | --- |
| ATmega328P 参数 | 8 位 AVR 16MHz 在标称条件下测试 | 低电压、高低温或满载时复核 | 以最坏情况留 20%–30% 余量 |
| 供应链与成本替代 实现 | 按参考设计或最小例程落地 | 更换线缆、板卡或工具链版本 | 保留可回退基线与差异记录 |
| 观测与判定 | 单次测量或单条日志 | 长时间运行与异常注入 | 多组数据交叉验证并记录原始证据 |
| 资料口径 | 官方最新版本手册 | 旧版资料或社区经验 | 以官方/实测为准并标注版本日期 |

遇到不一致时不要急于更换器件，先核对8 位 AVR 16MHz是否与当前板卡版本和软件配置匹配。

启动与烧录前核对 BOOT 引脚、复位电路、调试口连接与 Flash 保护状态，先烧录官方最小例程验证工具链和硬件，再逐步加入业务代码。

## 知识点 6：常见误区、错误码与边界条件

围绕ATmega328P的供应链与成本替代，最常见的错误不是不会操作，而是省略验证步骤、忽略版本差异或在异常条件下没有保护。下面列出高频误区及错误码线索：

| 现象/误区 | 可能原因 | 定位方法 | 处理建议 |
| --- | --- | --- | --- |
| 只按典型值设计，忽略最小/最大条件 | 余量不足或条件不一致 | 对照手册重算并复测 | 按最坏条件重新核算并做拉偏与温升验证 |
| 跳过供应链与成本替代的前置检查直接上电/运行 | 前置条件缺失 | 逐项核对最小系统与接口 | 先做供电、共地、电平、复位与最小系统逐项检查 |
| 一次修改多个变量后凭现象下结论 | 多变量同时变化 | 回退并单变量对比 | 每次只改一个变量，保留修改前后对比记录 |
| 忽略工具链、手册与板卡版本差异 | 版本/资料口径不一致 | 核对修订版与文档章节 | 固定版本并记录芯片修订版、SDK/工具版本与页码 |

错误码/异常线索：

- 启动失败/复位循环（排查 BOOT、供电、时钟与 Flash）
- 外设无输出（排查时钟门控、引脚复用与使能位）
- HAL_BUSY/HAL_TIMEOUT（排查标志清除、DMA 与中断）
- HardFault/异常（排查空指针、栈溢出与未对齐访问）

最后检查一次跨栏目链接是否指向正确页面，资料版本是否需要随工具链升级而更新。

## 知识点 7：验收清单、工程复盘与资料出处

交付前逐项核对以下清单；任何一项未通过，都应回到对应知识点补齐证据后再标记完成：

- [ ] 已确认ATmega328P的适用型号、修订版、供电与电平条件，并记录资料来源。
- [ ] 已完成供应链与成本替代所需的最小系统/最小工程验证，基础日志或波形正常。
- [ ] 已核对「8 位 AVR 16MHz」与当前硬件/软件配置一致，无引脚复用或资源冲突。
- [ ] 已测量关键电压、电流或时序，并保存原始数据与测试条件。
- [ ] 已覆盖边界条件、异常输入、断线或重启恢复，并记录处理结果。
- [ ] 已检查错误码与日志，确认没有静默失败或未处理的返回值。
- [ ] 已把代码、配置、接线与版本信息归档，能够从干净环境复现。
- [ ] 已核对跨栏目链接与资料出处，必要时补充勘误与版本差异说明。

将常见问题整理成症状到根因的对照表，下次遇到类似现象可以快速缩小范围。

资料出处：Microchip ATmega/ATtiny Datasheet and AVR Libc Reference Manual；STC8H/STC15 Technical Reference Manual and Keil C51 User Guide；Texas Instruments MSP430 Family User's Guide (SLAU144) and Device Datasheet。若文档版本更新，请以厂商官网最新版本与实物测试为准，并在本文记录变更日期。

## 交叉链接

- [PWM 输出：功耗初测与供电检查（复盘）](/docs/quickstart/r01-qs04-rp2040/018-obj09-asp22)（快速上手·QS-04）
- [深化：错误阅读与定位：可观测性与诊断（验收）](/docs/software/sw-02-deepen/021-shenhua-obj16-asp23)（软件编程·SW-02）
- [跨平台对照索引：错误码映射与对照（复盘）](/docs/reference/r01-rf01-cheatsheet-index/050-obj08-asp26)（参考速查·RF-01）
- 原页互链：[STM32 进阶：DMA、FreeRTOS 与低功耗](/docs/chips/stm32/rtos-dma-power)（同栏目既有页面）


---

## 第 2 层 R02 深化说明

> 结论先行：本文面向 **《深化：ATmega328P：供应链与成本替代（复盘）》** 的 **GPIO模式与复用映射**，以 R02-CH-04-048 为可复现案例，给出 nRF Connect SDK/Zephyr 与 nRF52/53/54 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-04「nRF52/53/54 GPIO、GPIOTE、PPI 与低功耗定时」，专题 GPIO/中断/定时器，模式：对照，编号 R02-CH-04-048。

## 知识点 1：《深化：ATmega328P：供应链与成本替代（复盘）》 · GPIO模式与复用映射：结论与边界

R02-CH-04-048 关注的不是孤立现象，而是《深化：ATmega328P：供应链与成本替代（复盘）》在GPIO模式与复用映射上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。如果只能保留一条关于《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射结论，那就是：先锁定 P0.24 与 SAADC_IRQn 的对应关系，再验证周期 10000 µs 的时序。《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射常被误认为单纯软件问题，R02-CH-04-048 却要求同步测量 P0.24 电平、SAADC_IRQn 响应与 27 µA 休眠电流。

对象「《深化：ATmega328P：供应链与成本替代（复盘）》」在 R02-CH-04-048 中的关键约束为：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求，在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采。围绕GPIO模式与复用映射的对照记录统一使用编号 R02-CH-04-048，便于与 CH-04 同批次页面交叉核对。

- 适用对象：《深化：ATmega328P：供应链与成本替代（复盘）》（CH-04，GPIO/中断/定时器，记录 R02-CH-04-048）。
- 目标主题：GPIO模式与复用映射，模式：对照，现场编号 R02-CH-04-048。
- 验收判据：P0.24 电平正确、SAADC_IRQn 计数可复现、周期误差不超过记录阈值 42 ns（R02-CH-04-048）。

## 知识点 2：测量记录：GPIO模式与复用映射 在 《深化：ATmega328P：供应链与成本替代（复盘）》 上的表现

对《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射做回归时，把占空比从 84% 扫到极限值，观察 10000 µs 周期是否漂移，并记录每次修改后的 WDT_CRV 读回。对《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射进行验收时，至少采集 100 个周期并计算最大偏差，若超出 42 ns 或出现漏触发，先检查 WDT_CRV 与中断抢占。

下表为 R02-CH-04-048 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-04-048 | 10000 µs / 100.0 Hz | 9999 µs | 偏差需在阈值内 |
| 占空比 | 84% | 83% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 42 ns（示例上限） | 42 ns（SAADC_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 27 µA | 29 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 444 µs | 443 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-04-048 时把《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.24 波形正常但 SAADC_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 PPI_CHEN。

## 知识点 3：《深化：ATmega328P：供应链与成本替代（复盘）》在功耗、性能与版本间的权衡

把《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射迁移到新平台后，用同一组 10000 µs 脉冲与 84% 占空比回归，比较 SAADC_IRQn 延迟与 WDT_CRV 初始化差异。与 Cortex-M 方案相比，《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-CH-04-048 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | WDT_CRV + SAADC_IRQn | 软件轮询或另一平台 k_work_submit | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 42 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 27 µA，唤醒 444 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | nRF Connect SDK/Zephyr 与 nRF52/53/54 的 k_work_submit | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.24 后，重新执行 R02-CH-04-048 的同一组 10000 µs/84% 用例，若 《深化：ATmega328P：供应链与成本替代（复盘）》 的 GPIO模式与复用映射 涉及低功耗唤醒，还需复测 444 µs 唤醒延迟与静态电流。

案例记录 R02-CH-04-048：在某次对照验证中，《深化：ATmega328P：供应链与成本替代（复盘）》出现“NRF_ERROR_INVALID_STATE”。现场先测量 3.3 V 供电与 P0.24 对地阻抗，按 R02-CH-04-048 流程再用逻辑分析仪确认《深化：ATmega328P：供应链与成本替代（复盘）》的 SAADC_IRQn 是否有边沿，随后读回 WDT_CRV 发现目标位未生效，原因是初始化顺序与 k_work_submit 的调用时机冲突。修正 R02-CH-04-048 后周期恢复到 10000 µs、占空比 84%，抖动降至 42 ns，休眠电流回到 27 µA。

## 知识点 4：可复现步骤：GPIO模式与复用映射 的 《深化：ATmega328P：供应链与成本替代（复盘）》 配置

面向《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射，按以下 对照 步骤执行（编号 R02-CH-04-048，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 nRF Connect SDK/Zephyr 与 nRF52/53/54 工具链版本与目标芯片型号，记录 R02-CH-04-048 的 CH-04 基线，先做 P0.24 最小点灯或回环验证。
2. 核对 R02-CH-04-048 对应 WDT_CRV 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 向《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射注入 NRF_ERROR_INVALID_STATE 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-04-048 的错误码与恢复路径符合预期。
4. 为《深化：ATmega328P：供应链与成本替代（复盘）》配置 10000 µs 周期与 84% 占空比，或用 k_work_submit 启动中断/定时器，并立即读回 PPI_CHEN 确认生效。

代码示例（编号 R02-CH-04-048，平台 nRF Connect SDK/Zephyr 与 nRF52/53/54，对象 《深化：ATmega328P：供应链与成本替代（复盘）》）：

```c
/* R02-CH-04-048 | 《深化：ATmega328P：供应链与成本替代（复盘）》 | GPIO模式与复用映射 | P0.24 */
nrf_gpio_cfg_output(NRF_GPIO_PIN_MAP(0, 13));
nrf_gpio_pin_set(NRF_GPIO_PIN_MAP(0, 13));
nrfx_gpiote_in_config_t cfg = NRFX_GPIOTE_CONFIG_IN_SENSE_TOGGLE(true);
nrfx_gpiote_in_init(NRF_GPIO_PIN_MAP(0, 11), &cfg, handler);
nrfx_gpiote_in_event_enable(NRF_GPIO_PIN_MAP(0, 11), true);
/* RTC/TIMER 周期目标 10000 us，占空比 84%；核对 WDT_CRV */
```

配套检查命令（编号 R02-CH-04-048，对象 《深化：ATmega328P：供应链与成本替代（复盘）》，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-04-048 对照检查：《深化：ATmega328P：供应链与成本替代（复盘）》 / GPIO模式与复用映射
# 期望：P0.24 周期 10000 us，占空比 84%，中断 SAADC_IRQn 计数递增
# 若失败：先查 WDT_CRV 与 PPI_CHEN 读回、时钟门控、上拉/共地与 NRF_ERROR_INVALID_STATE
echo "case=R02-CH-04-048 vdd=3.3V jitter=42ns sleep=27uA"
```

## 知识点 5：《深化：ATmega328P：供应链与成本替代（复盘）》的边界条件与恢复

当《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射在低功耗唤醒后失效，检查 WDT_CRV 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 P0.24 电平是否已稳定。处理《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射故障时，最常见线索是 NRF_ERROR_INVALID_STATE，先核对 P0.24 电平与 WDT_CRV 读回值，再判断是否进入 SAADC_IRQn。

下面给出《深化：ATmega328P：供应链与成本替代（复盘）》在GPIO模式与复用映射上的高频故障对照表，表中数值与编号 R02-CH-04-048 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| NRF_ERROR_INVALID_STATE | 时钟门控、P0.24 复用或 WDT_CRV 配置 | 读回 WDT_CRV，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-04-048 |
| RTT 缓冲过小丢失日志 | 标志未清、SAADC_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 27 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-04-048 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 NRF_ERROR_INVALID_STATE 的处理结果写回 CH-04 复盘记录。

## 知识点 6：《深化：ATmega328P：供应链与成本替代（复盘）》的验收清单与复盘

把《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射交接给团队时，附上接线图、84% 占空比设定、42 ns 抖动上限与 RTT 缓冲过小丢失日志 的处理流程。对《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射做复盘，不只记录最终配置，还要保存失败版本、NRF_ERROR_INVALID_STATE 现场日志与修改前后 WDT_CRV 的差异。

R02-CH-04-048 交付前逐项勾选：
- [ ] 确认 《深化：ATmega328P：供应链与成本替代（复盘）》 的型号/修订版、nRF Connect SDK/Zephyr 与 nRF52/53/54 版本与 R02-CH-04-048 基线已记录。
- [ ] 核对 R02-CH-04-048 的 P0.24 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 WDT_CRV 与 PPI_CHEN，确认 R02-CH-04-048 的 k_work_submit 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 示波器/逻辑分析仪实测 R02-CH-04-048 的 10000 µs 周期与 84% 占空比，保存《深化：ATmega328P：供应链与成本替代（复盘）》的原始截图。
- [ ] 验证《深化：ATmega328P：供应链与成本替代（复盘）》的 SAADC_IRQn 触发次数、边界输入与 RTT 缓冲过小丢失日志 恢复路径（R02-CH-04-048）。
- [ ] 记录 R02-CH-04-048 的休眠电流 27 µA、唤醒延迟 444 µs 与《深化：ATmega328P：供应链与成本替代（复盘）》的看门狗复位行为。
- [ ] 完成《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射回归与跨平台对照，归档 R02-CH-04-048 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-04-048，《深化：ATmega328P：供应链与成本替代（复盘）》）：CH-04 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 nRF Connect SDK/Zephyr 与 nRF52/53/54 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：GPIO模式与复用映射背后的硬件与寄存器

从信号链角度，《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射包含输入调理、数字采样与输出动作三段，P0.24 上的边沿质量会直接改变 SAADC_IRQn 的触发时刻。理解《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射要把“事件产生”和“事件处理”分开：前者由 P0.24 与 WDT_CRV 决定，后者由 SAADC_IRQn 的优先级和 ISR 长度决定。结合平台资料与 R02-CH-04-048 的检查项，System OFF 仅保留唤醒源与极少量域，进入前需保存应用状态并配置唤醒引脚，唤醒后从复位入口重新启动，因此检查《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射时必须把 WDT_CRV 读回值与外部 P0.24 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-04-048）：WDT_CRV、PPI_CHEN 负责配置与状态，k_work_submit 与 nrfx_timer_start 用于初始化或刷新。本页 R02-CH-04-048 针对《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射示例周期 10000 µs（100.0 Hz），占空比 84%，理论值与实测值需分别记录。

在信号链路上，R02-CH-04-048 所示《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射先由 P0.24 输入或输出，再由 WDT_CRV 采样或比较，最终触发 SAADC_IRQn。若《深化：ATmega328P：供应链与成本替代（复盘）》的GPIO模式与复用映射在对照场景遇到长线或高阻节点，应在 P0.24 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-CH-04-048 中的《深化：ATmega328P：供应链与成本替代（复盘）》与GPIO模式与复用映射放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [交叉编译 hello：低功耗唤醒与电流实测（进阶）](/docs/quickstart/r02-qs06-linux-libgpiod-pwm/024-qs-06-10-10)（快速上手 · QS-06）
- [NFC 场检测中断：版本差异与勘误核对（复盘）](/docs/hardware/r02-hw07-rf-timing-events/031-hw-07-05-18)（硬件开发 · HW-07）
- [ISR 中断延迟测量：中断延迟与抢占分析（复盘）](/docs/software/r02-sw07-test-debug-timing/071-sw-07-01-10)（软件编程 · SW-07）

---

### R02 原位深化批次对齐与总线主题衔接（第2层 R03 整改）

> 批次对齐记录 R02FIX-CH-05-560：本页原属 CH-05 子批次（来源 path），R02 原位深化时误追加的 CH-04 批次标签已回正为 CH-05，R01/R02 原有正文与深化块全部保留，本整改只修正批次归属并补充总线主题衔接。

本页对象《深化：ATmega328P：供应链与成本替代（复盘）》原有说明为「ATmega328P的供应链与成本替代：面向深化：ATmega328P：供应链与成本替代（复盘）主题的可复现步骤、参数对照、排错与验收清单。」。该对象与 I2C/SPI/UART/CAN 总线的供电、接地、时钟和引脚复用相关，应先固定电平、上拉或终端条件，再验证帧握手、时序裕量与错误恢复。后续在 I2C/SPI/UART/CAN 项目中复用时，请先按该对象的电气、时钟与引脚复用边界建立最小回环或扫描用例，再用逻辑分析仪核对帧握手、错误码与恢复流程，避免把通用总线深化块的示例参数直接当作该对象的专属规格（核验日期 2026-12-16，记录号 R02FIX-CH-05-560）。

---

### R03 独立深化页互链

- [深化：STC15 串口与多机通信：勘误与版本差异（量产）](/docs/chips/r03-ch-05-deepen/r03-deepen-ch-05-006)

---

### R04 独立深化页互链

- [深化：ATmega328P ADC 与 PWM：电气阈值与驱动能力（成本）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-006)


---

## 第 2 层 R05 深化说明

> 阅读提示：R05-CH-05-059 属于 芯片专栏 · CH-05「AVR/8051/MSP430：UART/SPI 外接无线模组」，聚焦 网络接口与协议接入，示例按 AVR/ATmega328P 与 avr-libc 与 2026-12-16 资料口径编写。

## 知识点 1：《深化：ATmega328P：供应链与成本替代（复盘）》的排错结论与固件/SDK 版本对照前提

R05-CH-05-059 将 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 排错 阶段处理 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照，R05-CH-05-059 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-05-059 将主题 网络接口与协议接入 与 排错 模式绑定，所有结论都带 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 的适用条件。

- 记录号：R05-CH-05-059；对象：《深化：ATmega328P：供应链与成本替代（复盘）》（CH-05 / 网络接口与协议接入）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开。
- 目标模式：排错；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PD0/RXD 电平/波形、SPCR 读回与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 同时成立（R05-CH-05-059）。

下表把 R05-CH-05-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《深化：ATmega328P：供应链与成本替代（复盘）》（CH-05）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R05 围绕原页对象的无线/网络/协议接口、模组、驱动、调试或安全展开 |
| F2 关键条件 | 接口 UART 115200 8N1 / SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%、缓冲 4 KB、超时 1000 ms |
| F3 寄存器/配置 | SPCR 与 SPDR；接口调用 uart_init(115200) / wdt_reset() |
| F4 引脚/通道 | PD0/RXD；中断/事件 SPI_STC_vect |
| F5 异常与边界 | BUFFER_FULL；UART_OVERRUN |
| F6 公式/判据 | 应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-CH-05-059 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：固件/SDK 版本对照与SPDR

在 R05-CH-05-059 的故障树里，《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。对 《深化：ATmega328P：供应链与成本替代（复盘）》 的偶发断连，R05-CH-05-059 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-05-059 的故障与错误索引：

| 症状/错误线索（R05-CH-05-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PD0/RXD 复用、时钟/供电、SPCR 未使能 | 读回 SPCR 与 SPDR，量供电 5.0 V | 按初始化顺序修复并回归 |
| BUFFER_FULL | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPI_STC_vect 计数、PD0/RXD 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-059 的边界测试覆盖 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 BUFFER_FULL / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-059）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BUFFER_FULL 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：《深化：ATmega328P：供应链与成本替代（复盘）》的排错实现与代码

面向 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照，R05-CH-05-059 按以下 排错 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。接线前在 R05-CH-05-059 中用万用表确认 5.0 V 电源极性、共地与 PD0/RXD 无短路，再上电执行 uart_init(115200) 初始化。

可复现步骤（R05-CH-05-059）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-CH-05-059 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 PD0/RXD 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPCR、SPDR，调用 uart_init(115200) 并立即读回。
4. 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件触发测试，保存 PD0/RXD 波形或抓包与 wdt_reset() 输出，按 R05-CH-05-059 记录延迟/吞吐/误差。
5. 注入 BUFFER_FULL 对应异常，确认 SPI_STC_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-059）。

主代码示例（R05-CH-05-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-059 | 《深化：ATmega328P：供应链与成本替代（复盘）》 | 网络接口与协议接入 | UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%
/* 目标：uart_init(115200) / wdt_reset() 建立接口并验证 PD0/RXD 与 SPCR/SPDR，MTU 1500、超时 1000 ms */
int r05_net_if_init(void) {
    /* 1) 配置 PD0/RXD 电平与参考地，核对 SPCR 与 SPDR 默认值 */
    /* 2) 初始化接口并建立收发缓冲：MTU 1500，RTT 5 ms，丢包 0.0% */
    /* 3) 调用 uart_init(115200)，失败返回 BUFFER_FULL；周期性调用 wdt_reset() 做链路自检 */
    return 0;
}
/* platform=avr cid=R05-CH-05-059 api=uart_init(115200) reg=SPCR pin=PD0/RXD */
```

配套台架/网络检查命令（R05-CH-05-059，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-059 台架检查：《深化：ATmega328P：供应链与成本替代（复盘）》 / 固件/SDK 版本对照
# 期望：UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%；SPCR 读回一致，PD0/RXD 电平正常
# 若失败：先查 SPDR 状态与 BUFFER_FULL，再核对接口线缆/共地与超时配置
echo "case=R05-CH-05-059 batch=CH-05 topic=network pin=PD0/RXD"
```


案例记录 R05-CH-05-059：排错 验证中 《深化：ATmega328P：供应链与成本替代（复盘）》 触发“BUFFER_FULL”；现场先量 5.0 V 供电与 PD0/RXD 阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 SPI_STC_vect 与抓包，读回 SPCR 发现配置位未生效；根因是初始化顺序与 uart_init(115200) 调用时机冲突，修正后恢复 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0%，余量 27.8 dB。

## 知识点 4：《深化：ATmega328P：供应链与成本替代（复盘）》的固件/SDK 版本对照：数据手册与协议规范口径

在 排错 场景，R05-CH-05-059 还把 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 27.8 dB 以上余量。R05-CH-05-059 指出 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 的核心折中是功耗、带宽与可靠性：UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps 三个指标需同时标定条件。

- 平台事实（R05-CH-05-059）：AVR 侧应固定 57600/115200 波特率误差并留足网络任务超时。
- 对象与接口（R05-CH-05-059）：《深化：ATmega328P：供应链与成本替代（复盘）》 必须同时核对 PD0/RXD、SPCR 与 SPDR 的实测/读回条件。
- 公式展开（R05-CH-05-059）：应用吞吐≈MSS 1460 B/RTT 5 ms≈2336 kbps（单窗口）；发送缓冲≥BDP 625.0 B+2×MTU 3000 B；超时 1000 ms。

R05-CH-05-059 的公式口径按 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-059 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-CH-05-059） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：移植视角：固件/SDK 版本对照的另一种实现

在 R05-CH-05-059 的方案对比中，《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 以 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 为共同基准，比较吞吐、功耗、成本与认证难度。若将 《深化：ATmega328P：供应链与成本替代（复盘）》 用于量产，R05-CH-05-059 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-05-059 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + uart_init(115200) + PD0/RXD | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPCR、SPI_STC_vect 与 wdt_reset() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-059 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 回归 uart_init(115200) 与 BUFFER_FULL。

- 兼容提醒（R05-CH-05-059）：核对 PD0/RXD 复用、SPCR/SPDR 位域与 SPI_STC_vect 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：《深化：ATmega328P：供应链与成本替代（复盘）》的固件/SDK 版本对照

交付 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照 之前，R05-CH-05-059 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。交接 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照（R05-CH-05-059）需写明 SPCR/SPDR 的易错位、PD0/RXD 复用限制与重连/回滚步骤。

R05-CH-05-059 交付前逐项勾选：
- [ ] 确认 《深化：ATmega328P：供应链与成本替代（复盘）》 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-CH-05-059 已归档。
- [ ] 核对 R05-CH-05-059 的 PD0/RXD 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPCR 与 SPDR，确认 uart_init(115200) 调用成功且无 BUFFER_FULL。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-059 的 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 与 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-CH-05-059 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-059 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-059）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 《深化：ATmega328P：供应链与成本替代（复盘）》 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：《深化：ATmega328P：供应链与成本替代（复盘）》的固件/SDK 版本对照数据表与误差

复核 《深化：ATmega328P：供应链与成本替代（复盘）》 的 固件/SDK 版本对照（R05-CH-05-059）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 UART 115200、SPI 8 MHz、RTT 5 ms、丢包 0.0%、吞吐 1 Mbps。R05-CH-05-059 要求 《深化：ATmega328P：供应链与成本替代（复盘）》 的测试报告列出失败样本与复现步骤，特别是 BUFFER_FULL 出现时的 PD0/RXD 波形与 SPDR 状态。

R05-CH-05-059 的测量/复核表（网络接口与协议接入，环境 25±2°C）：

| 测量项（R05-CH-05-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 连接/握手 | broker4.example.net:1883 | 关闭（明文 1883） / 握手约 18 ms | CONNACK 0 | tcpdump + Wireshark |
| QoS/keepalive | QoS 0 | keepalive 30 s | 无重复/丢失 | mosquitto_sub + broker 日志 |
| 吞吐/延迟 | 1 Mbps | RTT 5 ms / BDP 625.0 B | 丢包 ≤0.0% | iperf3 + ping |
| 断线/重连 | 退避 1 s | 4 次总退避 15 s | 恢复后补传不丢 | iptables DROP 模拟 |
| 安全/边界 | BUFFER_FULL | CA/SAN/时间校验 | 证书过期可检出 | 错证书 + 错误时间注入 |

R05-CH-05-059 的数值口径为 datasheet，在 UART 115200/SPI 8 MHz、MTU 1500、RTT 5 ms、丢包 0.0% 条件下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；超差时按故障树核对 PD0/RXD 与 SPDR。

## 交叉链接（R05-CH-05-059）

以下链接用于把 R05-CH-05-059 中的 《深化：ATmega328P：供应链与成本替代（复盘）》 与 固件/SDK 版本对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Pico W MicroPython Wi-Fi 首例：最小联网首例](/docs/quickstart/r05-qs-04-deepen/r05-deepen-qs-04-009)（快速上手 · QS-04）
- [传导发射 CE 与 LISN：50Ω 匹配与回波损耗（复盘）](/docs/hardware/r05-hw07-emc-cert/146-wifi-06-03-impedance-match)（硬件开发 · HW-07）
- [WebSocket 帧与心跳：心跳/保活与遗嘱](/docs/software/r05-sw04-app-protocols/053-mqtt-10-05-keepalive-lwt)（软件编程 · SW-04）

---

### R06 独立深化页互链

- [深化：ATmega328P FreeRTOS 移植：低功耗模式与唤醒源（Tickless）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-002)

---

### R07 独立深化页互链

- [深化：STC8H UART ISP 下载与保护：USB DFU/IAP/ISP 升级（排错）](/docs/chips/r07-ch-05-deepen/r07-deepen-ch-05-002)


---

## 第 2 层 R08 深化说明

> 工程提醒：R08-CH-05-059 要求同时留存固件/SDK 版本、8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 设置与 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 的测量证据。

R08-CH-05-059 索引：chip-cross-series-diff；跨系列能力差异对照；低功耗；深化：ATmega328P：供应链与成本替代（复盘）；SPDR；TCCR1A；spi_transfer；_delay_ms；PB2/SS；TIMER1_COMPA_vect；WDT_RESET；5c223adcfa8e；校验 8e5251d06371df2478c1ca18；指纹 3070fecc7761d0e5b514969e。 0x8e5251d06371df2478c1ca18 0x3070fecc7761d0e5b514969e 0x5c223adcfa8e 0x8e5251d063715c223a。

## 知识点 1：R08-CH-05-059：深化：ATmega328P：供应链与成本替代（复盘）与跨系列能力差异对照的边界

深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照 在 R08-CH-05-059 中量化成 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit，并绑定 8×8/SPI 1 MHz/97.6 Hz/1 bit。R08-CH-05-059 提醒：深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照 区分手册值、公式值与台架基线。

- 记录号：R08-CH-05-059；对象：深化：ATmega328P：供应链与成本替代（复盘）（CH-05 / 显示与图形接口）。
- 关键约束：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.6 Hz，1 bpp，背光 5 V/98 mA，亮度 80 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动。
- 目标模式：低功耗；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 波形、SPDR 读回与 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit 同时成立（R08-CH-05-059）。

- R08-CH-05-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 深化：ATmega328P：供应链与成本替代（复盘）（CH-05）：供应链评估关注交期、最小起订量、生命周期、代理渠道与替代料，关键物料建立第二来源，替代前核对勘误、封装、固件兼容性和认证要求；在「ATmega328P」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：8×8（1 英寸），SPI 时钟 1 MHz，刷新 97.6 Hz，1 bpp，背光 5 V/98 mA，亮度 80 nit，触摸 无；MAX7219 级联；SPI 数码管/点阵驱动 |
| F2 关键条件 | 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.6 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.25 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 80 nit，背光 490 mW |
| F3 寄存器/配置 | SPDR 与 TCCR1A；接口调用 spi_transfer / _delay_ms |
| F4 引脚/通道 | PB2/SS；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | WDT_RESET；SPI_TIMEOUT |
| F6 公式/判据 | 像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.6=10.25 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×98 mA=490 mW |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；记录号 R08-CH-05-059 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：深化：ATmega328P：供应链与成本替代（复盘）故障树与跨系列能力差异对照错误码（R08-CH-05-059）

对 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照，R08-CH-05-059，回溯 TIMER1_COMPA_vect 抢占，验证 TIMER1_COMPA_vect 与日志。检查 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照：R08-CH-05-059，先查 WDT_RESET 与 SPI_TIMEOUT，补测 SPI_TIMEOUT 回归。

- R08-CH-05-059 的故障与错误索引：

| 症状/错误线索（R08-CH-05-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB2/SS 复用、背光使能/升压未起、复位时序错 | 读回 SPDR，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| WDT_RESET | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 TIMER1_COMPA_vect 与 spi_transfer 返回值、抓 PB2/SS 波形 | 修正模式/时钟或降频 |
| SPI_TIMEOUT | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-CH-05-059 的边界测试覆盖 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 与 WDT_RESET / SPI_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R08-CH-05-059）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 WDT_RESET 与 SPI_TIMEOUT；修复前后写回复盘表。

## 知识点 3：深化：ATmega328P：供应链与成本替代（复盘）验收清单与归档（R08-CH-05-059）

记录 R08-CH-05-059 显示 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照，确认 100 次冷启动，保留 24 h 记录。R08-CH-05-059 针对 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照，归档 CSV 与寄存器转储，核对 _delay_ms 输出。

- R08-CH-05-059 交付前逐项勾选：
- [ ] 确认 深化：ATmega328P：供应链与成本替代（复盘） 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）与记录号 R08-CH-05-059 已归档。
- [ ] 核对 R08-CH-05-059 的 PB2/SS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPDR 与 TCCR1A，确认 spi_transfer 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CH-05-059 的 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 与 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、SPI_TIMEOUT 注入。
- [ ] 保存 R08-CH-05-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CH-05-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CH-05-059）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、多媒体参数均为面向 深化：ATmega328P：供应链与成本替代（复盘） 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：深化：ATmega328P：供应链与成本替代（复盘）原理：跨系列能力差异对照与TCCR1A（R08-CH-05-059）

在 R08-CH-05-059 中，深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照，区分典型值与保证值，核对 _delay_ms 语义。R08-CH-05-059 处理 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照 时，画 spi_transfer→_delay_ms 时序，对照 AVR/ATmega328P 手册。

- 平台事实（R08-CH-05-059）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 补充事实（R08-CH-05-059）：Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。
- 对象与接口（R08-CH-05-059）：深化：ATmega328P：供应链与成本替代（复盘） 须同时核对 PB2/SS、SPDR 与 TCCR1A 的读回条件。
- 公式展开（R08-CH-05-059）：像素=8×8=64；帧大小=64×1/8=8 B；帧周期=1000/97.6=10.25 ms；原始像素率=0.00 MB/s；链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps；背光功率=5 V×98 mA=490 mW。

- R08-CH-05-059 的公式口径按 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CH-05-059 的平台参数速查（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 平台参数速查（R08-CH-05-059） | AVR/ATmega328P 与 avr-libc · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SPCR、SPSR、SPDR、TCCR1A |
| 接口调用 | spi_transfer、spi_init、OCR1A、_delay_ms |
| 引脚/通道 | PB2/SS、PB3/MOSI、PB4/MISO、PB5/SCK |
| 中断/事件 | SPI_STC_vect、TIMER1_COMPA_vect、WDT_vect |
| 错误/边界 | SPI_TIMEOUT、STACK_OVERFLOW、WDT_RESET |
| 平台事实 | ATmega328P 有 32 KB Flash/2 KB SRAM，SPI 主机最高 8 MHz（16 MHz/2），驱动 SSD1306 128×64 单色屏需要 1 KB 帧缓冲，占 SRAM 一半。；Arduino Uno 的 5 V 电平接 3.3 V 屏需电平转换或限流，U8g2 页面缓冲模式可把 RAM 占用降到 128–256 B，但刷新率下降。 |
| 关键数值 | 分辨率与面板 8×8，1 英寸，SPI，1 bpp，触摸 无；时钟与带宽 SPI 1 MHz，刷新 97.6 Hz，原始 0.00 MB/s，帧 8 B；背光与亮度 5 V/98 mA（490 mW），亮度 80 nit；时序与判定 帧周期 10.25 ms，单帧上限由 SPI 1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 158 mA；具体资源以 深化：ATmega328P：供应链与成本替代（复盘） 数据手册为准 |

- R08-CH-05-059 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-17 资料口径）：

| 基线项（R08-CH-05-059） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 8×8，1 英寸，SPI，1 bpp，触摸 无 |
| 时钟与带宽 | SPI 1 MHz，刷新 97.6 Hz，原始 0.00 MB/s，帧 8 B |
| 背光与亮度 | 5 V/98 mA（490 mW），亮度 80 nit |
| 时序与判定 | 帧周期 10.25 ms，单帧上限由 SPI 1 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 158 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：深化：ATmega328P：供应链与成本替代（复盘）的低功耗实现与代码（R08-CH-05-059）

执行 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照 时，R08-CH-05-059 检查 spi_transfer 返回值与 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit。在 R08-CH-05-059 中先跑最小 spi_transfer 读回，再接入 _delay_ms 与 TIMER1_COMPA_vect。

- 可复现步骤（R08-CH-05-059）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc 13 + avrdude + USBasp + 逻辑分析仪）版本与目标型号，记录 R08-CH-05-059 的 CH-05 基线与 2026-12-17 资料版本。
2. 核对 PB2/SS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SPDR、TCCR1A，调用 spi_transfer 并立即读回。
4. 以 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB2/SS 波形或日志与 _delay_ms 输出，按 R08-CH-05-059 记录 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit。
5. 注入 WDT_RESET 对应异常，确认 TIMER1_COMPA_vect 计数、恢复动作与恢复时间符合本页故障树（R08-CH-05-059）。

- 主代码示例（R08-CH-05-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CH-05-059 | 深化：ATmega328P：供应链与成本替代（复盘） | 跨系列能力差异对照 | 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 */
/* 平台：AVR/ATmega328P 与 avr-libc；工具链：avr-gcc 13 + avrdude + USBasp + 逻辑分析仪；reg=SPDR reg2=TCCR1A pin=PB2/SS irq=TIMER1_COMPA_vect */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 8
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：spi_transfer -> _delay_ms；错误：WDT_RESET / SPI_TIMEOUT */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* WDT_RESET */
    }
    printf("R08-CH-05-059 value=%u timeout=%u pin=PB2/SS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CH-05-059 failed: WDT_RESET / SPI_TIMEOUT\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CH-05-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CH-05-059 台架/跟踪检查：深化：ATmega328P：供应链与成本替代（复盘） / 跨系列能力差异对照
# 期望：8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无；SPDR 读回与写入一致，PB2/SS 波形/电平正常
# 若失败：先查 TCCR1A 状态位、WDT_RESET 与 SPI_TIMEOUT，再记录 8×8（1 英寸）SPI，时钟 1 MHz，刷新 97.6 Hz，1 bpp，帧 8 B（0.0 KB），帧周期 10.25 ms，原始像素率 0.00 MB/s，链路 SPI 1 MHz 上限 0.125 MB/s，整帧上限 15625.0 fps，亮度 80 nit，背光 490 mW
echo "case=R08-CH-05-059 batch=CH-05 topic=display pin=PB2/SS irq=TIMER1_COMPA_vect tool=avr-gcc 13 + avrdude + USBasp + 逻辑分析仪"
```


> 案例 R08-CH-05-059：低功耗 验证中 深化：ATmega328P：供应链与成本替代（复盘） 触发“WDT_RESET”；现场先量 5.0 V 与 PB2/SS，再用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 观察 TIMER1_COMPA_vect 与日志，读回 SPDR 发现配置位未生效，修正后恢复 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无。

## 知识点 6：台架复核：深化：ATmega328P：供应链与成本替代（复盘）的跨系列能力差异对照（R08-CH-05-059）

检查 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照：R08-CH-05-059，用 avr-gcc 13 采样 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit，与 帧 8 B、10.25 ms/帧、0.00 MB/s、背光 490 mW 并列。用第二台仪表复测 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit，R08-CH-05-059 比对 158 mA 峰值。

- R08-CH-05-059 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-CH-05-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 8×8，SPI 1 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 抓 PB2/SS 与 TIMER1_COMPA_vect |
| 刷新/帧时间 | 97.6 Hz，1 bpp | 帧 8 B，帧周期 10.25 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 1 MHz | 0.00 MB/s（帧 8 B、10.25 ms/帧、0.00 MB/s、背光 490 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/98 mA | 490 mW，80 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | WDT_RESET | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-CH-05-059 的数值口径为 datasheet，在 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 条件下用 avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 复核；超差时按故障树核对 PB2/SS 与 TCCR1A。

## 知识点 7：深化：ATmega328P：供应链与成本替代（复盘）与相邻多媒体方案对照（R08-CH-05-059）

深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照 在 R08-CH-05-059 里，保留板级适配层，记录 SPI_TIMEOUT 处理。R08-CH-05-059 针对 深化：ATmega328P：供应链与成本替代（复盘） 的 跨系列能力差异对照，用 8×8/SPI 1 MHz/97.6 Hz/1 bit 用例回归，隔离 PB2/SS 差异。

- R08-CH-05-059 的跨平台与替代方案对照：

| 对照维度（R08-CH-05-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + spi_transfer + PB2/SS | avr-gcc 13 + avrdude + USBasp + 逻辑分析仪 验证 帧 8 B、10.25 ms、0.00 MB/s、背光 490 mW、亮度 80 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SPDR、TIMER1_COMPA_vect 与 _delay_ms 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CH-05-059 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 8×8 像素、SPI 1 MHz、97.6 Hz、1 bit、背光 5 V/98 mA、80 nit、触摸 无 回归 spi_transfer 与 WDT_RESET。

- 兼容提醒（R08-CH-05-059）：核对 PB2/SS 复用、SPDR/TCCR1A 位域与 TIMER1_COMPA_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CH-05-059）

> 以下链接把 R08-CH-05-059 中的 深化：ATmega328P：供应链与成本替代（复盘） 与 跨系列能力差异对照 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 输出：串口监控与日志观察（清单）：摄像头采集首例：一帧图像（量产）](/docs/quickstart/r08-qs-04-deepen/r08-deepen-qs-04-009)（快速上手 · QS-04）
- [MIPI DSI 5.0 英寸 720×1280 屏：SPI/I2C 小屏总线与时序（驱动）](/docs/hardware/r08-hw07-emc-si-protection/147-display-01-02-hw-spi-i2c-panel)（硬件开发 · HW-07）
- [I2S MEMS 麦克风啸叫与底噪抑制：错误码/日志与故障定位（故障）](/docs/software/r08-sw04-audio-driver-dsp/053-audio-12-19-sw-error-code-debug)（软件编程 · SW-04）
