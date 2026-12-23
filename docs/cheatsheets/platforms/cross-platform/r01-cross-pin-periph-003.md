---
title: "跨平台引脚复用与电气外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）"
description: "跨平台引脚复用与电气外设/寄存器速查表：CAN / CAN-FD 控制器；适用 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 与各平台数据手册 Pin Definitions 章节。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台引脚复用与电气 / ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 / 各平台数据手册 Pin Definitions 章节"
sources:
  - "各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）"
  - "ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet"
  - "ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J"
  - "跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# 跨平台引脚复用与电气外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）

> **适用型号/版本**：跨平台引脚复用与电气（代表型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568）｜ **SDK/工具链**：各平台数据手册 Pin Definitions 章节 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568（跨平台引脚复用与电气）
- 芯片/内核：引脚复用、strapping、电平与驱动能力对照
- 存储/SDK 版本：按平台；各平台数据手册 Pin Definitions 章节
- 文档版本：各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- 表型/平台组：外设/寄存器（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **CAN / CAN-FD 控制器**：关键寄存器/接口 ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN；配置与用法：统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁；易错/边界：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
2. **音频 / I2S / PDM** 寄存器组：ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S；使用要点：音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA；限制条件：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波；初始化前先确认外设时钟/引脚复用与复位值。
3. **比较器 / 运放 / 模拟前端** — 配置入口 ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端；用于阈值检测/过零检测/传感器放大/低功耗唤醒；边界条件：输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **触摸 / 电容传感**：关键寄存器/接口 ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C；配置与用法：电容触摸受湿度/地平面/覆盖层/走线影响；易错/边界：需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置。
5. **Boot 配置 / Strapping 引脚** 寄存器组：ESP32 strapping（GPIO0/2/12/15 等）；STM32 BOOT0/BOOT1；RP2040 BOOTSEL/Flash CS；nRF 复位/UICR/APPROTECT；AVR RESET/fuse；8051 EA/RST/选项；MSP430 RST/SBW；Linux boot medium/JTAG straps；使用要点：上电瞬间外部电路不得改变 strapping/BOOT 电平；限制条件：外接模块/上拉下拉冲突会导致启动模式错误/无法下载；保留按键/测试点；初始化前先确认外设时钟/引脚复用与复位值。
6. **跨平台低功耗** — 配置入口 ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend；各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化；边界条件：实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **跨平台调试/烧录**：关键寄存器/接口 ESP32 USB-UART/JTAG/OpenOCD；STM32 ST-LINK/SWD；RP2040 SWD+UF2；nRF J-Link/nrfjprog；AVR ISP；8051 UART ISP；MSP430 SBW；Linux SSH/串口；配置与用法：调试接口/工具链不同；保留恢复/擦除手段（Maskrom/BOOT/BOOT0/BSL）；易错/边界：驱动/权限/线序/目标供电；APPROTECT/RDP/熔丝锁死风险；调试器与逻辑分析仪共地。
8. **GPIO 矩阵 / 复用功能（AF）** 寄存器组：ESP32 IO_MUX+GPIO 矩阵；STM32 MODER+AFR（F1 AFIO_MAPR）；RP2040 GPIO_CTRL F0–F8；nRF PSEL/设备树 pinctrl；AVR 固定引脚功能；8051 固定端口+STC 模式寄存器；MSP430 PxSEL；Linux pinctrl/设备树；使用要点：迁移前建立引脚→功能映射表；确认复用功能是否可任意映射还是固定引脚；限制条件：很多外设只在特定引脚组可用；复用冲突/strapping 冲突先查表；面包板接线前核对目标板丝印；初始化前先确认外设时钟/引脚复用与复位值。
9. **启动 ROM / Bootloader / 安全启动** — 配置入口 ESP32 ROM boot + 二级 bootloader + 分区表 + 安全启动/Flash 加密；STM32 ROM bootloader（USART/USB/DFU）+ BOOT0/BOOT1；RP2040 Bootrom + BOOTSEL + UF2；nRF MCUboot/DFU；AVR bootloader/fuse；8051 ISP/冷启动；MSP430 BSL/SBW；Linux U-Boot/UEFI/SPL；保留恢复/救砖入口；升级流程需要回滚/签名；边界条件：误烧 eFuse/OTP/RDP/APPROTECT/熔丝/选项字节可能导致不可恢复；启动配置/镜像地址/校验；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **低功耗定时 / RTC 唤醒**：关键寄存器/接口 ESP32 RTC timer/GPIO wake；STM32 RTC wakeup/Stop；RP2040 RTC alarm；nRF RTC/PPI；AVR WDT/Timer2 async；8051 STC WDT/掉电；MSP430 RTC/LPM；Linux rtcwake；配置与用法：低功耗定时器需独立时钟域（32.768kHz）与唤醒源；易错/边界：RTC 晶振负载电容/起振；RTC 寄存器写保护/BCD；唤醒后时钟恢复；测 µA 电流。
11. **USB 控制器** 寄存器组：ESP32-S2/S3 OTG + C3/C6/S3 Serial-JTAG；STM32 USB FS/HS（按系列）；RP2040 USB 1.1 FS；nRF52840/5340 USB FS；AVR ATmega32U4 USB；8051 STC8H USB（部分）；MSP430F5529 USB；Linux USB 主/设备控制器；使用要点：统一使用 TinyUSB/设备栈或厂商库；注意时钟/端点/描述符/枚举；限制条件：D+/D- 差分走线/ESD/供电；USB 时钟精度；不同芯片控制器版本/端点数量不同；使用 USB 时相关 GPIO 被占用；初始化前先确认外设时钟/引脚复用与复位值。
12. **时钟源 / 晶振 / RC** — 配置入口 ESP32 40MHz 晶振 + 32.768k（可选）；STM32 HSE 4–26MHz + LSE 32.768k；RP2040 12MHz XOSC；nRF 32MHz + 32.768k；AVR 16MHz/内部 RC；8051 11.0592/12MHz/IRC；MSP430 32.768k + DCO；Linux 晶振/SoC PMIC；时钟精度影响 UART/CAN/USB/RF；低功耗用低频时钟；边界条件：负载电容 CL 匹配/ESR/起振时间；晶振脚不可作 GPIO 或需配置；内部 RC 精度有限；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| CAN / CAN-FD 控制器 | ESP32 TWAI（CAN 2.0）；STM32 bxCAN/FDCAN；RP2040 无内置 CAN（需 SPI MCP2515/2518）；nRF 无内置 CAN（需 SPI）；AVR/8051/MSP430 无内置 CAN（SPI 扩展）；Linux SocketCAN | 统一上层 CAN 帧接口；确认是否支持 CAN-FD/过滤器数量/仲裁 | 需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复 |
| 音频 / I2S / PDM | ESP32 I2S/PDM（按型号）；STM32 I2S/SAI（部分）；RP2040 PIO I2S/PDM；nRF I2S/PDM（按型号）；AVR/8051 无（PWM/外部 DAC）；MSP430 无（PWM/定时）；Linux ALSA/I2S | 音频需要稳定时钟（MCLK/BCLK/LRCLK）与缓冲/DMA | I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波 |
| 比较器 / 运放 / 模拟前端 | ESP32 无独立运放/比较器（部分型号）；STM32 COMP/OPAMP/PGA（部分）；RP2040 无（ADC 外部）；nRF COMP/LPCOMP；AVR ACSR；8051 部分 STC 比较器；MSP430 COMP_E/OA；Linux 外置模拟前端 | 用于阈值检测/过零检测/传感器放大/低功耗唤醒 | 输入共模范围/滞回/失调；电源噪声；低功耗比较器唤醒；配置寄存器按手册 |
| 触摸 / 电容传感 | ESP32 classic/S2/S3 Touch；STM32 TSC（部分）；RP2040 可用 PIO/ADC 电容检测；nRF 无专用；AVR 可用 ADC 电容感应库；8051 STC 部分电容触摸；MSP430 CapTIvate（部分 FR）；Linux 触摸屏/触摸控制器 I2C | 电容触摸受湿度/地平面/覆盖层/走线影响 | 需基线校准/防误触/EMC；专用控制器比软件 ADC 方案稳定；低功耗唤醒配置 |
| Boot 配置 / Strapping 引脚 | ESP32 strapping（GPIO0/2/12/15 等）；STM32 BOOT0/BOOT1；RP2040 BOOTSEL/Flash CS；nRF 复位/UICR/APPROTECT；AVR RESET/fuse；8051 EA/RST/选项；MSP430 RST/SBW；Linux boot medium/JTAG straps | 上电瞬间外部电路不得改变 strapping/BOOT 电平 | 外接模块/上拉下拉冲突会导致启动模式错误/无法下载；保留按键/测试点 |
| 跨平台低功耗 | ESP32 deep/light sleep；STM32 Sleep/Stop/Standby；RP2040 dormant；nRF System ON idle/System OFF；AVR power-down；STC 空闲/掉电；MSP430 LPM0–4.5；Linux suspend | 各模式关闭的时钟域/唤醒源不同；外设漏电需单独优化 | 实测 µA 电流；拆除调试器/LED/上拉；唤醒后重配时钟与外设 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台引脚复用与电气
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：CAN / CAN-FD 控制器
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

排查跨平台引脚复用与电气的「CAN / CAN-FD 控制器」问题时，先对照本表确认 ESP32-S3 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / 树莓派 / RK3568 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：需外部收发器（3.3V/5V）与 120Ω 终端；总线共地/隔离；波特率时钟计算；bus-off 恢复。
- 边界条件：I2S 时钟/格式（Philips/左对齐）、主从配置；功放电源/爆音；PDM 需抽取滤波。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台引脚复用与电气对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32-S3 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「CAN / CAN-FD 控制器」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「CAN / CAN-FD 控制器」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台 Datasheet Pin Definitions / Pinout 章节（2026-12 核验）
- ESP32-S3 Datasheet v1.7 / STM32F4 DS8626 / RP2040 Datasheet
- ATmega328P DS40002061B / STC89/STC8 Datasheet / MSP430G2x53 SLAS735J
- 跨平台引脚复用与电气 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-cross-pin-periph-006](./r01-cross-pin-periph-006.md)

---

**上一篇**：[跨平台引脚复用与电气外设/寄存器速查表：CAN / CAN-FD 控制器（ESP32-S3 /](./r01-cross-pin-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台引脚复用与电气外设/寄存器速查表：音频 / I2S / PDM（ESP32-S3 / S](./r01-cross-pin-periph-004.md)
