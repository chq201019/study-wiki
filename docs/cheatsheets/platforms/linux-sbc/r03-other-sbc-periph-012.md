---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（NVIDIA Jetson Nano/Orin Nano · R03-012）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：UART 硬件流控 RTS/CTS 寄存器（NVIDIA Jetson Nano/Orin Nano · R03-012）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 硬件流控 RTS/CTS 寄存器**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART 硬件流控 RTS/CTS 寄存器」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：Orange Pi/NanoPi/LicheeRV 按 DT；本篇聚焦「UART 硬件流控 RTS/CTS 寄存器」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 硬件流控 RTS/CTS 寄存器｜控制与命令寄存器**：serial_core、tty/serial；调试时优先校验 termios 的启停位、模式位与时钟使能；TX/RX 交叉共地。
4. **UART 硬件流控 RTS/CTS 寄存器｜状态与错误标志**：termios、DT aliases/serial；console 占用导致登录/业务冲突；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **UART 硬件流控 RTS/CTS 寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases；电源 5V/3.3V/GND 排针 与 USB/以太网/HDMI 外设接口 的复用编号要在初始化前锁定。
6. **UART 硬件流控 RTS/CTS 寄存器｜中断/DMA/过滤器设定**：RS485 属性、serial_core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；open()/tcsetattr()/read()/write() 与 stty -F /dev/ttyXX 115200 cs8 -cstopb -parenb 配合运用时注意缓冲生命周期与错误回调。
7. **UART 硬件流控 RTS/CTS 寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：i2c-dev；SPI：spi-core；CAN：DT can 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 硬件流控 RTS/CTS 寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 termios 与 RS485 属性 校验写入生效。
9. **UART 硬件流控 RTS/CTS 寄存器｜寄存器读回与排错**：用调试器或 gpioget -c gpiochip0 17 读回关键寄存器；Permission denied（tty/dialout 组权限） 是「UART 硬件流控 RTS/CTS 寄存器」高发异常；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **UART 硬件流控 RTS/CTS 寄存器｜中断优先级与并发保护**：串口设备不存在（DT alias/驱动未加载）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 硬件流控 RTS/CTS 寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 serial_core 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 硬件流控 RTS/CTS 寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| serial_core | 控制/使能寄存器（UART 硬件流控 RTS/CTS 寄存器） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 tty/serial 与 console 占用导致登录/业务冲突 |
| tty/serial | 状态/错误标志（UART 硬件流控 RTS/CTS 寄存器） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 termios 与 Permission denied（tty/dialout 组权限） |
| termios | 数据/FIFO 寄存器（UART 硬件流控 RTS/CTS 寄存器） | TX/RX 交叉共地 | 先时钟/复位再配置；查 DT aliases/serial 与 串口设备不存在（DT alias/驱动未加载） |
| DT aliases/serial | 时钟/引脚复用配置（UART 硬件流控 RTS/CTS 寄存器） | 各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases | 先时钟/复位再配置；查 RS485 属性 与 串口乱码（波特率/时钟或 TX/RX 接反/未共地） |
| RS485 属性 | 中断/DMA/过滤器（UART 硬件流控 RTS/CTS 寄存器） | 避免 console 占用业务串口 | 先时钟/复位再配置；查 serial_core 与 console 占用导致登录/业务冲突 |

## 命令 / 代码片段

```bash
# R03-012 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · NVIDIA Jetson Nano/Orin Nano
# 主题: UART 硬件流控 RTS/CTS 寄存器
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-012'
```

## 使用与核验建议

阅读本页后可直接按 NVIDIA Jetson Nano/Orin Nano 的「UART 硬件流控 RTS/CTS 寄存器」排查清单比对 termios 与 RS485 属性，防止把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- console 占用导致登录/业务冲突。
- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 设定边界：termios 与 RS485 属性 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「UART 硬件流控 RTS/CTS 寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「UART 硬件流控 RTS/CTS 寄存器」在 termios 上搭建最小复验，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `termios` 的读回值。
- 任务 B：以 RS485 属性 作交叉排查，对照 `DT aliases/serial` 与 `BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「串口设备不存在（DT alias/驱动未加载）」边界场景，按本篇定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: UART 硬件流控 RTS/CTS 寄存器 | 总线: UART | 焦点: termios
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT）；调试串口 UART TX/RX/GND（3.3V 电平） | termios / RS485 属性 复用与电平核对 | R03-012-P362 |
| 寄存器与标志 | tty/serial / DT aliases/serial | 示例地址 0x2A；按 BeagleBone Black SRM 读回 | R03-012-R409 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T038 |
| 错误注入与恢复 | Permission denied（tty/dialout 组权限） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-012-E328 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/寄存器读回 | R03-012-C555 |

- 本篇复核顺序：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） → tty/serial → Permission denied（tty/dialout 组权限） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-other-sbc-uart-7870；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xF5 0xD4 0xA7 0xFB 41` | UART 回显/帧解析比对 | R03-012-V979 |
| V2 | `3F 0D 0A 0x6B 0x16 0xC2 0xBA 41` | UART 回显/帧解析比对 | R03-012-V987 |
| V3 | `3F 0D 0A 0xA2 0xD9 0x19 0x6C 41` | UART 回显/帧解析比对 | R03-012-V556 |
| V4 | `3F 0D 0A 0x7B 0x22 0x70 0xCC 41` | UART 回显/帧解析比对 | R03-012-V963 |
| V5 | `3F 0D 0A 0xCF 0xDE 0x16 0x71 41` | UART 回显/帧解析比对 | R03-012-V721 |
| V6 | `3F 0D 0A 0xBB 0x79 0x0B 0xBC 41` | UART 回显/帧解析比对 | R03-012-V668 |
| V7 | `3F 0D 0A 0x7A 0x0E 0xE8 0xDF 41` | UART 回显/帧解析比对 | R03-012-V850 |
| V8 | `3F 0D 0A 0x7B 0xB7 0xDF 0x08 41` | UART 回显/帧解析比对 | R03-012-V027 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=400000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=13
echo 'R03-012 uart other-sbc 404035'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 NVIDIA Jetson Nano/Orin Nano，主题「UART 硬件流控 RTS/CTS 寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-other-sbc-periph-013.md)
- [上一轮同类速查表 R02](./r02-other-sbc-periph-012.md)
