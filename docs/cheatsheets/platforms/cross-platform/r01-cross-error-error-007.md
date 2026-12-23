---
title: "跨平台错误码对照错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）"
description: "跨平台错误码对照错误码速查表：PWM 无输出/频率错误（跨平台）；适用 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 与各平台官方工具链与 SDK 文档 2026-12 核验版。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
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

# 跨平台错误码对照错误码速查表：PWM 无输出/频率错误（跨平台）（ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）

> **适用型号/版本**：跨平台错误码对照（代表型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC）｜ **SDK/工具链**：各平台官方工具链与 SDK 文档 2026-12 核验版 ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC（跨平台错误码对照）
- 芯片/内核：编译、烧录、启动、外设、总线、网络错误映射
- 存储/SDK 版本：按平台；各平台官方工具链与 SDK 文档 2026-12 核验版
- 文档版本：各平台官方文档错误码 / Troubleshooting 章节（2026-12 核验）
- 表型/平台组：错误码（cross-platform）
- 核验日期：2026-12-16

## 12 个核心要点

1. **PWM 无输出/频率错误（跨平台）**：可能原因：定时器时钟/预分频/周期/比较值/输出模式/引脚复用/高级定时器 MOE/通道资源冲突；排查与修复：核对定时器时钟源与 APB 倍频；计算 PSC/ARR/CCR；确认输出引脚复用与极性；高级定时器使能 MOE；示波器测输出；检查库/RTOS 冲突；边界/易误判：8051/AVR 软件 PWM/定时器冲突、ESP32 LEDC 通道/分辨率限制、STM32 高级定时器、RP2040 PWM slice 共享 wrap、nRF PWM 实例、Linux PWM overlay。
2. **网络/无线连接失败（跨平台）** — 触发条件：射频/天线/供电/协议栈配置/SSID 密码/信道/证书/防火墙/驱动；处理步骤：先用最小示例/扫描确认射频与驱动；查看错误码/日志；确认天线连接与供电去耦；检查协议/安全配置；缩短距离/换信道测试；检查防火墙/路由；注意：ESP32 Wi-Fi/BLE/802.15.4 共存、nRF BLE 协议核、Linux Wi-Fi 驱动/firmware、以太网 PHY 链路；不同平台日志位置不同；先保留原始日志/错误码再修改。
3. **烧录器/调试器不支持芯片**：原因无法识别/无法烧录/选项缺失：调试器固件/工具版本不支持新芯片（nRF54/STM32H5/U5/RP2350/S3 等）；修复升级调试器固件/工具链（J-Link/nrfjprog/nrfutil/OpenOCD/probe-rs/ST-LINK/CubeProgrammer/picotool）；核对器件支持列表与目标/板名；必要时用官方最新工具；边界条件/易错：新芯片常需新 OpenOCD/pack/支持包；克隆调试器无法升级/兼容性差；先查官方支持矩阵；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **文件系统/存储卡损坏**：可能原因：FATFS/LittleFS/SD 卡挂载失败/数据丢失/掉电损坏：写中断电/热插拔/坏卡/格式/时钟；排查与修复：先备份/换卡；重新格式化 FAT32/exFAT；确保供电与去耦；写入后 sync/关文件；使用日志式/双备份/CRC；不要带电拔卡；边界/易误判：SPI 模式下 SD 卡初始化/兼容性；FAT 长文件名/簇大小；Flash 擦写寿命/磨损均衡。
5. **外设 DMA/中断/DMA 传输失败** — 触发条件：数据不更新/丢包/DMA 卡死：DMA 通道/请求/对齐/缓冲生命周期/Cache/中断标志未清；处理步骤：检查 DMA 通道映射/触发源/传输长度/地址递增/缓冲区常驻 RAM；Cache clean/invalidate；处理传输完成/错误中断并清标志；先用轮询验证外设；注意：不同平台 DMA 架构差异大；STM32 F7/H7 Cache、ESP32 PSRAM、nRF EasyDMA、RP2040 DMA 通道限制；先保留原始日志/错误码再修改。
6. **烧录后程序校验失败/无法启动（跨平台）**：原因镜像地址/格式/Flash 模式/分区表/目标芯片型号/供电/写保护；修复核对烧录偏移与链接脚本；确认目标型号/target 匹配；擦除整片重烧；降低烧录速率；检查供电/去耦；查看校验日志/启动日志；边界条件/易错：ESP32 分区表/偏移、STM32 RDP/BOOT0、RP2040 UF2 family ID、nRF APPROTECT/merged.hex、AVR fuse/bootloader、8051 选项字节、MSP430 WDT/FRAM 等待周期；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **跨平台移植后外设不工作（高频根因）**：可能原因：引脚编号/复用映射变化、strapping/BOOT 冲突、时钟树不同、电平/上拉、DMA/中断分配、寄存器差异、SDK API 变化；排查与修复：先列引脚/外设对照表与默认电平表；逐项验证（点灯→串口→I2C→SPI→ADC→PWM）；用逻辑分析仪；查目标系列勘误/迁移指南；回归测试清单；边界/易误判：不要只改芯片型号就编译；先做最小系统可启动/可串口，再逐个搬外设；记录每个外设的验收信号。
8. **串口乱码/无输出（跨平台）** — 触发条件：波特率不匹配/时钟配置错（HSE/CKDIV8/IRC/1T-12T）/TX-RX 接反/GND 缺失/电平不匹配/console 占用；处理步骤：确认时钟树与波特率计算；TX/RX 交叉 + GND；3.3V/5V TTL 电平匹配；确认串口未被 console/其他外设占用；示波器看波形；注意：8051 12T/1T、AVR CKDIV8、STM32 HSE、ESP32 晶振/时钟源、MSP430 DCO、Linux console 是各自最常见根因；先保留原始日志/错误码再修改。
9. **电源/去耦/上电时序问题**：原因随机复位、Brownout、ADC 噪声、无线掉线、芯片不启动：供电跌落/纹波/去耦不足/上电时序；修复检查各电源域电压与纹波（示波器）；加去耦 100nF+10uF+大容量储能；大电流外设独立供电共地；核对上电时序/复位时间；边界条件/易错：USB 线材压降/电池内阻；电机/继电器/Wi-Fi 发射瞬态电流；VCAP/内核电压电容不可省；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **编译/链接错误（跨平台共性）**：可能原因：头文件/库缺失、器件宏未定义、链接脚本溢出、重复定义、C/C++ 标准差异；排查与修复：先读首个 error/warning；核对工具链与目标宏（USE_HAL_DRIVER/IDF_TARGET/F_CPU/-mmcu/--mcpu）；查看 .map/size；清理重建；边界/易误判：不同平台错误文本不同，但根因类似；不要用“加 -w 忽略警告”掩盖问题；记录工具链版本。
11. **驱动/权限问题（Linux/调试器）** — 触发条件：无法访问 /dev/ttyUSB0 / dev/gpiochip* / 调试器无法打开：权限/udev/驱动缺失/组未生效；处理步骤：加入 dialout/gpio/i2c/spi 组并重新登录；安装驱动/udev 规则；确认设备节点/调试器固件；不要在容器中忘记映射设备/权限；注意：IDE/终端需要重启继承组；ModemManager 抢占串口；克隆调试器驱动兼容性；先保留原始日志/错误码再修改。
12. **工具链/环境配置错误**：原因 PATH/工具链版本/虚拟环境/依赖缺失/权限/编码/换行符；修复固定 SDK/工具链版本并记录；使用容器/venv/官方安装器；检查 `--version` 与支持列表；清理 build/pristine 重建；查看首个 error/log；边界条件/易错：ESP-IDF/STM32CubeIDE/NCS/Vivado 等环境脚本未 source；Windows 路径/中文/权限；CI 复现；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| PWM 无输出/频率错误（跨平台） | 定时器时钟/预分频/周期/比较值/输出模式/引脚复用/高级定时器 MOE/通道资源冲突 | 核对定时器时钟源与 APB 倍频；计算 PSC/ARR/CCR；确认输出引脚复用与极性；高级定时器使能 MOE；示波器测输出；检查库/RTOS 冲突 | 8051/AVR 软件 PWM/定时器冲突、ESP32 LEDC 通道/分辨率限制、STM32 高级定时器、RP2040 PWM slice 共享 wrap、nRF PWM 实例、Linux PWM overlay |
| 网络/无线连接失败（跨平台） | 射频/天线/供电/协议栈配置/SSID 密码/信道/证书/防火墙/驱动 | 先用最小示例/扫描确认射频与驱动；查看错误码/日志；确认天线连接与供电去耦；检查协议/安全配置；缩短距离/换信道测试；检查防火墙/路由 | ESP32 Wi-Fi/BLE/802.15.4 共存、nRF BLE 协议核、Linux Wi-Fi 驱动/firmware、以太网 PHY 链路；不同平台日志位置不同 |
| 烧录器/调试器不支持芯片 | 无法识别/无法烧录/选项缺失：调试器固件/工具版本不支持新芯片（nRF54/STM32H5/U5/RP2350/S3 等） | 升级调试器固件/工具链（J-Link/nrfjprog/nrfutil/OpenOCD/probe-rs/ST-LINK/CubeProgrammer/picotool）；核对器件支持列表与目标/板名；必要时用官方最新工具 | 新芯片常需新 OpenOCD/pack/支持包；克隆调试器无法升级/兼容性差；先查官方支持矩阵 |
| 文件系统/存储卡损坏 | FATFS/LittleFS/SD 卡挂载失败/数据丢失/掉电损坏：写中断电/热插拔/坏卡/格式/时钟 | 先备份/换卡；重新格式化 FAT32/exFAT；确保供电与去耦；写入后 sync/关文件；使用日志式/双备份/CRC；不要带电拔卡 | SPI 模式下 SD 卡初始化/兼容性；FAT 长文件名/簇大小；Flash 擦写寿命/磨损均衡 |
| 外设 DMA/中断/DMA 传输失败 | 数据不更新/丢包/DMA 卡死：DMA 通道/请求/对齐/缓冲生命周期/Cache/中断标志未清 | 检查 DMA 通道映射/触发源/传输长度/地址递增/缓冲区常驻 RAM；Cache clean/invalidate；处理传输完成/错误中断并清标志；先用轮询验证外设 | 不同平台 DMA 架构差异大；STM32 F7/H7 Cache、ESP32 PSRAM、nRF EasyDMA、RP2040 DMA 通道限制 |
| 烧录后程序校验失败/无法启动（跨平台） | 镜像地址/格式/Flash 模式/分区表/目标芯片型号/供电/写保护 | 核对烧录偏移与链接脚本；确认目标型号/target 匹配；擦除整片重烧；降低烧录速率；检查供电/去耦；查看校验日志/启动日志 | ESP32 分区表/偏移、STM32 RDP/BOOT0、RP2040 UF2 family ID、nRF APPROTECT/merged.hex、AVR fuse/bootloader、8051 选项字节、MSP430 WDT/FRAM 等待周期 |

## 命令 / 代码片段

```bash
# 跨平台检查片段：跨平台错误码对照
# 先确认平台 A 与平台 B 的引脚/电平/工具链版本，再按本表对照
# 备注：PWM 无输出/频率错误（跨平台）
printf '%s\n' "对照本表逐项验证：引脚复用 -> 电平/上拉 -> 时钟 -> 外设寄存器 -> 工具链命令" 
```

## 使用与核验建议

在 ESP32 / STM32 / RP2040 / nRF52 / AVR / 8051 / MSP430 / Linux SBC 上落实「PWM 无输出/频率错误（跨平台）」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易误判：8051/AVR 软件 PWM/定时器冲突、ESP32 LEDC 通道/分辨率限制、STM32 高级定时器、RP2040 PWM slice 共享 wrap、nRF PWM 实例、Linux PWM overlay。
- 边界条件：先用最小示例/扫描确认射频与驱动；查看错误码/日志；确认天线连接与供电去耦；检查协议/安全配置；缩短距离/换信道测试；检查防火墙/路由。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以跨平台错误码对照对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 MSP430G2 LaunchPad 迁到 STM32L0 时：先核对目标平台 Pin Definitions/设备树中与「PWM 无输出/频率错误（跨平台）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「PWM 无输出/频率错误（跨平台）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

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
- [相关速查表：错误码 / r01-cross-error-error-006](./r01-cross-error-error-006.md)

---

**上一篇**：[跨平台错误码对照错误码速查表：HardFault/崩溃/跑飞（跨平台）（ESP32 / STM](./r01-cross-error-error-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台错误码对照错误码速查表：无线认证/射频/天线问题（ESP32 / STM32 / RP2](./r01-cross-error-error-008.md)
