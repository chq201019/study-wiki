---
title: "跨平台工具链命令外设/寄存器速查表：CAN / CAN-FD 控制器（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）"
description: "跨平台工具链命令外设/寄存器速查表：CAN / CAN-FD 控制器；适用 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 与各工具链 2026-12 核验版本。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台工具链命令 / ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux / 各工具链 2026-12 核验版本"
sources:
  - "ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs"
  - "Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs"
  - "probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考"
  - "跨平台工具链命令 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台工具链命令外设/寄存器速查表：CAN / CAN-FD 控制器（ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）

> **适用型号/版本**：跨平台工具链命令（代表型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux）｜ **SDK/工具链**：各工具链 2026-12 核验版本 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux（跨平台工具链命令）
- 芯片/内核：构建、烧录、调试、串口、擦除、恢复命令对照
- 存储/SDK 版本：按平台；各工具链 2026-12 核验版本
- 文档版本：ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN / CAN-FD 控制器**：关键寄存器/接口 ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；配置与用法：统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；易错/边界：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
2. **跨平台 UART 配置** 寄存器组：ESP32 uart_param_config；STM32 HAL_UART_Init/USART_BRR；RP2040 uart_init；nRF UARTE PSEL/BAUDRATE；AVR UBRR/UCSR；8051 SCON/TMOD/TH1；MSP430 UCAxBRW/MCTL；Linux termios；使用要点：波特率计算依赖时钟树；数据位/校验/停止位/流控默认 8N1；限制条件：波特率误差大先查时钟源；3.3V/5V TTL 电平；TX/RX 交叉 + 共地；初始化前先确认外设时钟/引脚复用与复位值。
3. **跨平台 DMA** — 配置入口 ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine；无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射；边界条件：迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **DAC / 模拟输出**：关键寄存器/接口 ESP32 classic/S2 DAC 8-bit；STM32 DAC 12-bit（部分）；RP2040 无 DAC（PWM+RC/PIO）；nRF 无 DAC；AVR 无 DAC；8051 外接 DAC；MSP430 无 DAC（PWM/比较器）；Linux 外接 I2C/SPI DAC 或 PWM；配置与用法：无 DAC 平台用 PWM+RC/I2S/I2C DAC 替代；注意分辨率/带宽/带载；易错/边界：DAC 输出带载能力弱需运放缓冲；PWM RC 滤波截止频率/纹波；DAC 引脚复用与参考电压。
5. **低功耗定时 / RTC 唤醒** 寄存器组：ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；使用要点：低功耗定时器需独立时钟域（32.768kHz）与唤醒源；限制条件：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台调试/烧录** — 配置入口 ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；边界条件：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **启动 ROM / Bootloader / 安全启动**：关键寄存器/接口 ESP32 ROM boot + 二级 bootloader + 分区表 + 安全启动/Flash 加密；STM32 ROM bootloader（USART/USB/DFU）+ BOOT0/BOOT1；RP2040 Bootrom + BOOTSEL + UF2；nRF MCUboot/DFU；AVR bootloader/fuse；8051 ISP/冷启动；MSP430 BSL/SBW；Linux U-Boot/UEFI/SPL；配置与用法：保留恢复/救砖入口；升级流程需要回滚/签名；易错/边界：误烧 eFuse/OTP/RDP/APPROTECT/熔丝/选项字节可能导致不可恢复；启动配置/镜像地址/校验。
8. **看门狗 / 复位源** 寄存器组：ESP32 TWDT/RTC WDT；STM32 IWDG/WWDG；RP2040 WATCHDOG；nRF WDT；AVR WDT；8051 STC WDT；MSP430 WDT+；Linux watchdog；使用要点：上电默认状态不同；复位源寄存器用于诊断；限制条件：MSP430/AVR 上电默认 WDT 开启；IWDG 不可关闭；调试暂停冻结；喂狗策略不要掩盖死锁；初始化前先确认外设时钟/引脚复用与复位值。
9. **比较器 / 运放 / 模拟前端** — 配置入口 ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；用于阈值检测/过零检测/传感器放大/低功耗唤醒；边界条件：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **调试 / Trace 接口**：关键寄存器/接口 ESP32 JTAG/USB-JTAG/OpenOCD；STM32 SWD/JTAG + SWO/ETM（部分）；RP2040 SWD + 2 针调试排针；nRF SWD + RTT/ETM；AVR ISP/JTAG/debugWIRE；8051 无硬件调试/Keil 模拟；MSP430 SBW/JTAG；Linux gdbserver/ftrace/perf；配置与用法：预留调试接口/测试点；量产可关闭/锁定调试口；易错/边界：SWD 接线/电平/复位；APPROTECT/RDP/熔丝会锁调试；RTT 需 J-Link；Linux 调试需符号/内核配置。
11. **跨平台 ADC/PWM** 寄存器组：ESP32 ADC oneshot/continuous + LEDC；STM32 ADC+DMA + TIM PWM；RP2040 ADC/DMA + PWM；nRF SAADC + PWM；AVR ADC + Timer PWM；STC ADC/PWM；MSP430 ADC10/12 + Timer；Linux IIO + pwmchip；使用要点：ADC 参考电压/输入范围/分辨率不同；PWM 频率=时钟/(分频*(ARR/TOP+1))；限制条件：输入限幅与阻抗匹配；PWM 引脚映射；低端平台无 DAC 时用 PWM+RC 或外置 DAC；初始化前先确认外设时钟/引脚复用与复位值。
12. **音频 / I2S / PDM** — 配置入口 ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S；音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA；边界条件：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| CAN / CAN-FD 控制器 | ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN | 统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁 | 需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复 |
| 跨平台 UART 配置 | ESP32 uart_param_config；STM32 HAL_UART_Init/USART_BRR；RP2040 uart_init；nRF UARTE PSEL/BAUDRATE；AVR UBRR/UCSR；8051 SCON/TMOD/TH1；MSP430 UCAxBRW/MCTL；Linux termios | 波特率计算依赖时钟树；数据位/校验/停止位/流控默认 8N1 | 波特率误差大先查时钟源；3.3V/5V TTL 电平；TX/RX 交叉 + 共地 |
| 跨平台 DMA | ESP32 GDMA；STM32 DMA/DMAMUX；RP2040 DMA；nRF EasyDMA；AVR/8051 无 DMA；MSP430 DMA；Linux dmaengine | 无 DMA 平台用中断/环形缓冲；有 DMA 注意 Cache 一致性与通道映射 | 迁移时去掉对 DMA 的硬依赖；测吞吐与 CPU 占用；缓冲区对齐 |
| DAC / 模拟输出 | ESP32 classic/S2 DAC 8-bit；STM32 DAC 12-bit（部分）；RP2040 无 DAC（PWM+RC/PIO）；nRF 无 DAC；AVR 无 DAC；8051 外接 DAC；MSP430 无 DAC（PWM/比较器）；Linux 外接 I2C/SPI DAC 或 PWM | 无 DAC 平台用 PWM+RC/I2S/I2C DAC 替代；注意分辨率/带宽/带载 | DAC 输出带载能力弱需运放缓冲；PWM RC 滤波截止频率/纹波；DAC 引脚复用与参考电压 |
| 低功耗定时 / RTC 唤醒 | ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake | 低功耗定时器需独立时钟域（32.768kHz）与唤醒源 | RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流 |
| 跨平台调试/烧录 | ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口 | 调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL） | 驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台工具链命令
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：CAN / CAN-FD 控制器
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台工具链命令的「CAN / CAN-FD 控制器」检查单：硬件上先查 ESP-IDF / STM32CubeIDE / Pico SDK / nRF Connect SDK / Arduino AVR / Keil C51 / CCS / Linux 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
- 边界条件：波特率误差大先查时钟源；3.3V/5V TTL 电平；TX/RX 交叉 + 共地。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台工具链命令对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 nRF52 迁到 STM32F4 时：先核对目标平台 Pin Definitions/设备树中与「CAN / CAN-FD 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN / CAN-FD 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ESP-IDF v5.5 / STM32CubeIDE v1.19 / pico-sdk v2.1 / nRF Connect SDK v3.0 Docs
- Arduino CLI 1.x / avrdude 8.0 / Keil C51 v9.61 / TI CCS v12 Docs
- probe-rs / OpenOCD / J-Link / ST-LINK / nrfjprog 命令参考
- 跨平台工具链命令 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-toolchain-periph-006](./r01-cross-toolchain-periph-006.md)

---

**上一篇**：[跨平台工具链命令外设/寄存器速查表：硬件加密 / 随机数（ESP-IDF / STM32Cub](./r01-cross-toolchain-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台工具链命令外设/寄存器速查表：内存架构 / DMA 可达性（ESP-IDF / STM3](./r01-cross-toolchain-periph-006.md)
