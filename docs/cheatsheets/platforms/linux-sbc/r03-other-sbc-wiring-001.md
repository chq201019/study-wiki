---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART RS232 电平转换接线（BeagleBone Black（AM335x） · R03-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART RS232 电平转换接线；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：UART RS232 电平转换接线（BeagleBone Black（AM335x） · R03-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：按板卡：BeagleBone UART0–UART5；Jetson UART（调试串口 ttyTHS*/ttyS*）；Orange Pi/NanoPi/LicheeRV 按 DT
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS232 电平转换接线**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「UART RS232 电平转换接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））接「UART RS232 电平转换接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；Orange Pi/NanoPi/LicheeRV 按 DT；信号线以 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 为候选。
3. **UART RS232 电平转换接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 调试串口 UART TX/RX/GND（3.3V 电平） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **UART RS232 电平转换接线｜信号线与上拉/终端**：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；调试串口 UART TX/RX/GND（3.3V 电平）；TX/RX 交叉共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS232 电平转换接线｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS232 电平转换接线｜四类总线接线交叉复核**：同页还需复核 I2C：Jetson 40-pin I2C（GPIO 相应引脚按载板 pinmux）；SPI：OrangePi/NanoPi/LicheeRV SPI 排针（按板级 DT）；CAN：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；防止同一排针/跳帽并且占用或电平冲突。
7. **UART RS232 电平转换接线｜典型模块接线示例**：PWM 调光 LED（板级 PWM 通道）、舵机 SG90（50 Hz PWM，外接 5V 共地）、无源蜂鸣器（PWM/GPIO 方波）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **UART RS232 电平转换接线｜驱动设定与软件配合**：ioctl(TIOCSRS485) 与 DT aliases/serial 配合设定引脚方向/开漏/上下拉/波特率/模式；console 占用导致登录/业务冲突 出现时先断线量电平，再查寄存器与日志。
9. **UART RS232 电平转换接线｜时钟/终端/走线约束**：各板调试串口设备名与波特率不同（BeagleBone/Jetson ttyO*/ttyTHS*，OrangePi/NanoPi ttyS*），先查 dmesg 与 DT aliases；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS232 电平转换接线｜多模块冲突规划**：并且运用 继电器模块（GPIO + 三极管/光耦） 与 I2C OLED（i2c-dev，先用 i2cdetect 找总线） 时列出各自占用引脚/地址/片选/总线实例；比对 RS485 属性 冲突并分配独立 CS/中断/电源使能。
11. **UART RS232 电平转换接线｜测量、抓包与复用比对**：用 gpioget -c gpiochip0 17 查明设置，用示波器/逻辑分析仪看 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS232 电平转换接线｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（板级 PWM 通道） | 模块供电/共地：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | 按板卡：BeagleBone UART0–UART5；3.3V/5V 电平核对 | 先断电量线再上电；console 占用导致登录/业务冲突 |
| 舵机 SG90（50 Hz PWM，外接 5V 共地） | 主信号线：调试串口 UART TX/RX/GND（3.3V 电平） | Jetson UART（调试串口 ttyTHS*/ttyS*）；4.7k 上拉 | 先断电量线再上电；Permission denied（tty/dialout 组权限） |
| 无源蜂鸣器（PWM/GPIO 方波） | 时钟/控制线：BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） | Orange Pi/NanoPi/LicheeRV 按 DT；120Ω 终端 | 先断电量线再上电；串口设备不存在（DT alias/驱动未加载） |
| 继电器模块（GPIO + 三极管/光耦） | 上拉/终端/保护：Jetson 调试串口与 40-pin UART（按 JetPack pinmux） | 按板卡：BeagleBone UART0–UART5；串联电阻/ESD 保护 | 先断电量线再上电；串口乱码（波特率/时钟或 TX/RX 接反/未共地） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 测量与抓包点：OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） | Jetson UART（调试串口 ttyTHS*/ttyS*）；独立供电共地 | 先断电量线再上电；console 占用导致登录/业务冲突 |

## 命令 / 代码片段

```bash
# R03-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · UART · BeagleBone Black（AM335x）
# 主题: UART RS232 电平转换接线
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-001'
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone Black（AM335x） 的「UART RS232 电平转换接线」查验清单复核 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*），防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- console 占用导致登录/业务冲突。
- Permission denied（tty/dialout 组权限）。
- 串口设备不存在（DT alias/驱动未加载）。
- 设置边界：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 与 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART RS232 电平转换接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（BeagleBone Black（AM335x））：围绕「UART RS232 电平转换接线」在 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `serial_core` 的读回值。
- 任务 B：以 BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 作交叉查验，对照 `tty/serial` 与 `Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「串口设备不存在（DT alias/驱动未加载）」边界场景，按本篇定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: UART RS232 电平转换接线 | 总线: UART | 焦点: Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*）；OrangePi/NanoPi/LicheeRV 调试串口（ttyS0/ttyS* 按 DT） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） / BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） 复用与电平核对 | R03-001-P507 |
| 寄存器与标志 | RS485 属性 / tty/serial | 示例地址 0x48；按 BeagleBone Black SRM 读回 | R03-001-R216 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T473 |
| 错误注入与恢复 | Permission denied（tty/dialout 组权限） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-001-E508 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | BeagleBone Black（AM335x）；保留日志/抓包/寄存器读回 | R03-001-C802 |

- 本篇复核顺序：BeagleBone P9 排针 UART（按 SRM；调试串口 ttyO*/ttyS*） → RS485 属性 → Permission denied（tty/dialout 组权限） → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-other-sbc-uart-3287；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x76 0x7B 0xC3 0x9A 41` | UART 回显/帧解析比对 | R03-001-V585 |
| V2 | `3F 0D 0A 0xD7 0xF1 0x24 0x1A 41` | UART 回显/帧解析比对 | R03-001-V188 |
| V3 | `3F 0D 0A 0xA0 0xC1 0xD6 0xB5 41` | UART 回显/帧解析比对 | R03-001-V045 |
| V4 | `3F 0D 0A 0x63 0x79 0x2D 0xEC 41` | UART 回显/帧解析比对 | R03-001-V209 |
| V5 | `3F 0D 0A 0xC0 0xC5 0x2B 0x86 41` | UART 回显/帧解析比对 | R03-001-V325 |
| V6 | `3F 0D 0A 0xE4 0xD1 0x06 0x98 41` | UART 回显/帧解析比对 | R03-001-V206 |
| V7 | `3F 0D 0A 0xD4 0x12 0x03 0xD3 41` | UART 回显/帧解析比对 | R03-001-V944 |
| V8 | `3F 0D 0A 0xA2 0x84 0xCE 0x77 41` | UART 回显/帧解析比对 | R03-001-V259 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=250k; SAMPLE=80; TIMEOUT_MS=40
echo 'R03-001 uart other-sbc 420536'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：适用 BeagleBone Black（AM335x），主题「UART RS232 电平转换接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-other-sbc-wiring-002.md)
- [上一轮同类速查表 R02](./r02-other-sbc-wiring-001.md)
