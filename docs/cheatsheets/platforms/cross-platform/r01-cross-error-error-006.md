---
title: "跨平台错误码对照错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照错误码速查表：HardFault/崩溃/跑飞（跨平台）；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "跨平台错误码对照 / ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC / 各平台官方工具链与 SDK 文档 2026-12 核验版"
sources:
  - "各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）"
  - "ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ"
  - "nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors"
  - "跨平台错误码对照 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# 跨平台错误码对照错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：错误码（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **HardFault/崩溃/跑飞（跨平台）**：可能原因：栈溢出/野指针/数组越界/中断优先级/时钟/Flash latency/Cache/链接脚本/函数指针/看门狗；排查与修复：启用调试符号/断言/栈高水位/ASan（如支持）；查 fault 寄存器/backtrace（GDB/addr2line）；检查栈大小与堆；确认链接脚本/向量表/Cache 配置；边界/易误判：Cortex-M 查 SCB->CFSR/HFSR/MMFAR/BFAR；RISC-V 查 mcause/mtval；AVR/8051 查栈/内存覆盖；Linux 查 dmesg/core dump。
2. **时钟配置错误导致频率不对** — 触发条件：UART 乱码、PWM 频率偏差、定时器不准确、USB/CAN 不工作：系统/PLL/总线时钟或分频算错；处理步骤：核对时钟树配置与数据手册；用 MCO/CLKOUT/示波器测量实际频率；重新计算 BRR/ARR/PSC/波特率；检查 HSE/XOSC 是否起振；注意：不同平台默认时钟源/倍频不同（MSP430 DCO 1MHz、AVR CKDIV8、RP2040 12MHz XOSC、ESP32 40MHz XTAL）；先保留原始日志/错误码再修改。
3. **编译/链接错误（跨平台共性）**：原因头文件/库缺失、器件宏未定义、链接脚本溢出、重复定义、C/C++ 标准差异；修复先读首个 error/warning；核对工具链与目标宏（USE_HAL_DRIVER/IDF_TARGET/F_CPU/-mmcu/--mcpu）；查看 .map/size；清理重建；边界条件/易错：不同平台错误文本不同，但根因类似；不要用“加 -w 忽略警告”掩盖问题；记录工具链版本；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **烧录/连接失败（跨平台排查顺序）**：可能原因：驱动/权限 → 端口/调试器识别 → 线序/共地/供电 → BOOT/strapping/复位 → 速率 → 保护/熔丝；排查与修复：按顺序逐项排除，一次只改一个变量；用示波器/逻辑分析仪/万用表验证信号；准备恢复/擦除路径（BOOT0/BOOTSEL/APPROTECT/ISP/BSL/BSL/Maskrom）；边界/易误判：ESP32/UART、STM32 SWD、RP2040 SWD+UF2、nRF SWD、AVR ISP、8051 UART ISP、MSP430 SBW、Linux SSH/串口各不相同；先查对应平台表。
5. **I2C 地址冲突/设备不响应** — 触发条件：多个从机同地址/地址配置脚/模块兼容芯片/扫描能见但读写失败；处理步骤：读取模块原理图确认地址配置（A0/A1/AD0）；用 i2cdetect/扫描；确认寄存器/上电时序/复位；分离总线或使用 I2C mux（TCA9548A）；注意：某些模块标注地址与实际芯片不同（兼容芯片）；同型号多模块默认同地址；电平/上拉影响扫描结果；先保留原始日志/错误码再修改。
6. **外设时钟未使能（跨平台）**：原因写入外设寄存器无效或读回 0/卡死：忘记开 RCC/AHB/APB/外设时钟门控（STM32/其他平台）；修复检查时钟使能寄存器/设备树 clocks/时钟驱动，打开对应外设时钟后再配置；确认复位后默认时钟状态；边界条件/易错：不同平台外设时钟门控命名不同；ESP32 大部分外设时钟自动/由驱动管理；Linux 设备树缺 clock 会 probe 失败；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **传感器读数异常/噪声大**：可能原因：供电/参考电压/上拉/通信错误/校准/采样时间/量程/环境干扰；排查与修复：查数据手册典型应用电路；电源去耦/LDO；I2C/SPI 通信读数校验（WHO_AM_I/ID）；按量程/分辨率/滤波/校准配置；与已知传感器对比；边界/易误判：BME280/BMP280 地址/模式；MPU6050 初始化/量程；模拟传感器阻抗/滤波；长线屏蔽。
8. **中断风暴/CPU 占用 100%** — 触发条件：外设中断标志未清/边沿抖动/中断优先级/电平触发持续/ISR 过长；处理步骤：在 ISR 中清中断标志并记录原因；按键/编码器硬件 RC 消抖；必要时禁用/轮询；逻辑分析仪/GPIO 翻转测 ISR 时长；RTOS 检查优先级；注意：电平触发中断在清源前会反复进入；GPIO 中断标志/共享中断需读状态寄存器；Linux 中断线程化/软中断；先保留原始日志/错误码再修改。
9. **引脚复用/功能选择错误**：原因外设无信号或波形不对：GPIO 未切换到外设功能（AF/PIO/PSEL/pinctrl）或映射到错误引脚；修复核对数据手册引脚功能表与 SDK 引脚映射（STM32 AFR/F1 AFIO/ESP IO_MUX/RP GPIO_CTRL/nRF PSEL/Linux pinmux）；用 `gpioinfo`/逻辑分析仪确认；边界条件/易错：同一外设可映射多组引脚；复用配置错/冲突很常见，先确认引脚复用再查协议；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **网络/无线连接失败（跨平台）**：可能原因：射频/天线/供电/协议栈配置/SSID 密码/信道/证书/防火墙/驱动；排查与修复：先用最小示例/扫描确认射频与驱动；查看错误码/日志；确认天线连接与供电去耦；检查协议/安全配置；缩短距离/换信道测试；检查防火墙/路由；边界/易误判：ESP32 Wi-Fi/BLE/802.15.4 共存、nRF BLE 协议核、Linux Wi-Fi 驱动/firmware、以太网 PHY 链路；不同平台日志位置不同。
11. **PWM 无输出/频率错误（跨平台）** — 触发条件：定时器时钟/预分频/周期/比较值/输出模式/引脚复用/高级定时器 MOE/通道资源冲突；处理步骤：核对定时器时钟源与 APB 倍频；计算 PSC/ARR/CCR；确认输出引脚复用与极性；高级定时器使能 MOE；示波器测输出；检查库/RTOS 冲突；注意：8051/AVR 软件 PWM/定时器冲突、ESP32 LEDC 通道/分辨率限制、STM32 高级定时器、RP2040 PWM slice 共享 wrap、nRF PWM 实例、Linux PWM overlay；先保留原始日志/错误码再修改。
12. **外设通信失败（I2C/SPI/UART/CAN）**：原因接线/上拉/电平/共地/引脚复用/时钟配置/地址/波特率/片选/终端电阻；修复先确认共地与电平；I2C 查上拉+地址+速率；SPI 查模式+CS+时钟；UART 查交叉+波特率；CAN 查 120Ω 终端+波特率；逻辑分析仪抓波形；边界条件/易错：跨平台迁移时复用功能/引脚映射不同（STM32 AFR/F1 AFIO/ESP32 GPIO 矩阵/RP2040 GPIO CTRL/nRF PSEL/Linux pinmux），不要照搬引脚号；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| HardFault/崩溃/跑飞（跨平台） | 栈溢出/野指针/数组越界/中断优先级/时钟/Flash latency/Cache/链接脚本/函数指针/看门狗 | 启用调试符号/断言/栈高水位/ASan（如支持）；查 fault 寄存器/backtrace（GDB/addr2line）；检查栈大小与堆；确认链接脚本/向量表/Cache 配置 | Cortex-M 查 SCB->CFSR/HFSR/MMFAR/BFAR；RISC-V 查 mcause/mtval；AVR/8051 查栈/内存覆盖；Linux 查 dmesg/core dump |
| 时钟配置错误导致频率不对 | UART 乱码、PWM 频率偏差、定时器不准确、USB/CAN 不工作：系统/PLL/总线时钟或分频算错 | 核对时钟树配置与数据手册；用 MCO/CLKOUT/示波器测量实际频率；重新计算 BRR/ARR/PSC/波特率；检查 HSE/XOSC 是否起振 | 不同平台默认时钟源/倍频不同（MSP430 DCO 1MHz、AVR CKDIV8、RP2040 12MHz XOSC、ESP32 40MHz XTAL） |
| 编译/链接错误（跨平台共性） | 头文件/库缺失、器件宏未定义、链接脚本溢出、重复定义、C/C++ 标准差异 | 先读首个 error/warning；核对工具链与目标宏（USE_HAL_DRIVER/IDF_TARGET/F_CPU/-mmcu/--mcpu）；查看 .map/size；清理重建 | 不同平台错误文本不同，但根因类似；不要用“加 -w 忽略警告”掩盖问题；记录工具链版本 |
| 烧录/连接失败（跨平台排查顺序） | 驱动/权限 → 端口/调试器识别 → 线序/共地/供电 → BOOT/strapping/复位 → 速率 → 保护/熔丝 | 按顺序逐项排除，一次只改一个变量；用示波器/逻辑分析仪/万用表验证信号；准备恢复/擦除路径（BOOT0/BOOTSEL/APPROTECT/ISP/BSL/BSL/Maskrom） | ESP32/UART、STM32 SWD、RP2040 SWD+UF2、nRF SWD、AVR ISP、8051 UART ISP、MSP430 SBW、Linux SSH/串口各不相同；先查对应平台表 |
| I2C 地址冲突/设备不响应 | 多个从机同地址/地址配置脚/模块兼容芯片/扫描能见但读写失败 | 读取模块原理图确认地址配置（A0/A1/AD0）；用 i2cdetect/扫描；确认寄存器/上电时序/复位；分离总线或使用 I2C mux（TCA9548A） | 某些模块标注地址与实际芯片不同（兼容芯片）；同型号多模块默认同地址；电平/上拉影响扫描结果 |
| 外设时钟未使能（跨平台） | 写入外设寄存器无效或读回 0/卡死：忘记开 RCC/AHB/APB/外设时钟门控（STM32/其他平台） | 检查时钟使能寄存器/设备树 clocks/时钟驱动，打开对应外设时钟后再配置；确认复位后默认时钟状态 | 不同平台外设时钟门控命名不同；ESP32 大部分外设时钟自动/由驱动管理；Linux 设备树缺 clock 会 probe 失败 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：HardFault/崩溃/跑飞（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

把本表当作跨平台错误码对照的「HardFault/崩溃/跑飞（跨平台）」检查单：硬件上先查 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易误判：Cortex-M 查 SCB->CFSR/HFSR/MMFAR/BFAR；RISC-V 查 mcause/mtval；AVR/8051 查栈/内存覆盖；Linux 查 dmesg/core dump。
- 边界条件：核对时钟树配置与数据手册；用 MCO/CLKOUT/示波器测量实际频率；重新计算 BRR/ARR/PSC/波特率；检查 HSE/XOSC 是否起振。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ATmega328P 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「HardFault/崩溃/跑飞（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「HardFault/崩溃/跑飞（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- 各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- ESP-IDF Troubleshooting / STM32CubeProgrammer UM2237 / pico-sdk FAQ
- nRF Connect SDK Troubleshooting / avrdude 8.0 Manual / Keil C51 & SDCC Errors
- 跨平台错误码对照官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-cross-error-error-004](./r01-cross-error-error-004.md)

---

**上一篇**：[跨平台错误码对照错误码速查表：外设 DMA/中断/DMA 传输失败（ESP32 / STM32](./r01-cross-error-error-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32 / STM32](./r01-cross-error-error-007.md)
