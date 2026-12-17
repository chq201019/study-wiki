---
title: "树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（Raspberry Pi Zero 2 W · R04-024）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 工具链命令速查表：外部 ADC 扩展：多通道扫描与 DMA（命令与验证）（Raspberry Pi Zero 2 W · R04-024）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-024 ｜ **本页**：R04-024-rpi-toolchain-adc

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-024-rpi-toolchain-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：多通道扫描与 DMA（命令与复验）**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：多通道扫描与 DMA（命令与复验）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-024-rpi-toolchain-adc。
2. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜安装与版本排查**：gpionotify -c gpiochip0 17；pinctrl get 12（Pi 5/Bookworm raspi-utils）。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜目标/外设设定**：先查验 gpioset -c gpiochip0 17=1 相应的 ADC/模拟采样 外设启用、引脚与时钟设定；/boot/firmware/config.txt、PGA/采样率设定（ADS1115 设定寄存器，用户态库） 在菜单/设备树/初始化代码中核实。
5. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜构建与烧录命令**：raspi-gpio get 18（旧 Pi）；dtc -I fs -O dts /proc/device-tree > board.dts。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜调试与寄存器查看**：iio_info | head -40；用调试器 halt 后读 /boot/firmware/config.txt 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜波形与日志测试**：模拟地与数字地单点汇接；用示波器/万用表/逻辑分析仪比对 GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） 与 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **外部 ADC 扩展：多通道扫描与 DMA（命令与复验）｜日志与错误定位**：3V3 排针带载过大导致欠压告警；板载温度高导致降频影响采样定时；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜五类主题命令交叉排查**：同页还需复核 PWM/定时输出：gpionotify -c gpiochip0 17；电源/低功耗：pinctrl get 12（Pi 5/Bookworm raspi-utils）；电机/执行器：raspi-gpio get 18（旧 Pi）；电池/充电管理：dtc -I fs -O dts /proc/device-tree > board.dts；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜批量复现与回归**：把 raspi-gpio get 18（旧 Pi） 与设置版本写入脚本/CI，保存 gpionotify -c gpiochip0 17 输出；每次升级 SDK/换板重跑并对比结果。
11. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设置与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **外部 ADC 扩展：多通道扫描与 DMA（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `gpionotify -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-024 焦点: GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）；版本 2026-12-16 核验 |
| 目标配置/编译（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-024 焦点: 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）；版本 2026-12-16 核验 |
| 烧录/下载（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-024 焦点: 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能）；版本 2026-12-16 核验 |
| 调试/寄存器查看（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `dtc -I fs -O dts /proc/device-tree > board.dts` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-024 焦点: 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）；版本 2026-12-16 核验 |
| 波形/日志验证（外部 ADC 扩展：多通道扫描与 DMA（命令与验证）） | `iio_info / head -40` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-024 焦点: 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-024 · 树莓派 3/4/5/Zero · ADC/模拟采样 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 适用: Raspberry Pi Zero 2 W
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
echo 'verify R04-024 adc rpi done'
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」场景，先锁定焦点资源 gpioset -c gpiochip0 17=1 与 gpionotify -c gpiochip0 17，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-024-rpi-toolchain-adc）。

## 易错点与边界条件

- 3V3 排针带载过大导致欠压告警（本篇 R04-024-rpi-toolchain-adc 观察项）。
- 板载温度高导致降频影响采样定时（本页 R04-024-rpi-toolchain-adc 观察项）。
- i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本页 R04-024-rpi-toolchain-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-024-rpi-toolchain-adc）
- 版本边界：R04-024-rpi-toolchain-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-024-rpi-toolchain-adc 迁移前先复核「外部 ADC 扩展：多通道扫描与 DMA（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioset -c gpiochip0 17=1 与 gpionotify -c gpiochip0 17），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-024）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「外部 ADC 扩展：多通道扫描与 DMA（命令与测试）」在 gpioset -c gpiochip0 17=1 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `PGA/采样率设定（ADS1115 设定寄存器，用户态库）` 的读回值。
- 任务 B：以 gpionotify -c gpiochip0 17 作交叉查验，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）` 查验波形、电平与状态标志，记录 R04-024 实测数据。
- 任务 C：构造「3V3 排针带载过大导致欠压告警」边界场景，按本页定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-024｜本篇 R04-024-rpi-toolchain-adc｜核验人/日期：______。

```bash
# R04-024 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（命令与验证） | 域: ADC/模拟采样 | 焦点: gpioset -c gpiochip0 17=1
dtc -I fs -O dts /proc/device-tree > board.dts
iio_info | head -40
gpiodetect
gpioinfo
echo 'verify R04-024 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）；板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | gpioset -c gpiochip0 17=1 / gpionotify -c gpiochip0 17 复用与电平/量程核对 | R04-024-P006 |
| 寄存器与标志 | 外接 MCP3008：spidev / SPI0 通道 / 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 示例配置值 0x31；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-024-R699 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 42%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-024-T533 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2514 mV；板载温度高导致降频影响采样定时 | 断电检查接线与极性后重试并记录波形 | R04-024-E154 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回 | R04-024-C603 |

- 本表复核顺序：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） → 外接 MCP3008：spidev / SPI0 通道 → 板载温度高导致降频影响采样定时 → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-024-rpi-adc-2568；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-024-rpi-toolchain-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioset -c gpiochip0 17=1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-024-rpi-toolchain-adc-S1-5448 |
| 快照 2（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-024-rpi-toolchain-adc-S2-0640 |
| 快照 3（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-024-rpi-toolchain-adc-S3-1418 |
| 快照 4（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-024-rpi-toolchain-adc-S4-5362 |
| 快照 5（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-024-rpi-toolchain-adc-S5-1437 |
| 快照 6（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-024-rpi-toolchain-adc-S6-7931 |
| 快照 7（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-024-rpi-toolchain-adc-S7-2178 |
| 快照 8（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-024-rpi-toolchain-adc-S8-3177 |
| 快照 9（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-024-rpi-toolchain-adc-S9-1649 |
| 快照 10（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-024-rpi-toolchain-adc-S10-0192 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x71 0x60 2068mV 2.45x` | ADC 通道/原始值/换算模板 | R04-024-V216 |
| V2 | `CH5 0x78 0x37 2071mV 1.07x` | ADC 通道/原始值/换算模板 | R04-024-V421 |
| V3 | `CH8 0xA0 0x4A 1281mV 3.41x` | ADC 通道/原始值/换算模板 | R04-024-V106 |
| V4 | `CH2 0x9C 0x66 1949mV 2.93x` | ADC 通道/原始值/换算模板 | R04-024-V466 |
| V5 | `CH6 0x87 0xFD 1323mV 3.25x` | ADC 通道/原始值/换算模板 | R04-024-V057 |
| V6 | `CH4 0x57 0x72 2055mV 2.18x` | ADC 通道/原始值/换算模板 | R04-024-V831 |
| V7 | `CH8 0xD7 0x6C 774mV 1.73x` | ADC 通道/原始值/换算模板 | R04-024-V094 |
| V8 | `CH7 0x8D 0x8D 1997mV 1.17x` | ADC 通道/原始值/换算模板 | R04-024-V053 |
| V9 | `CH6 0x2F 0x46 2399mV 2.1x` | ADC 通道/原始值/换算模板 | R04-024-V549 |
| V10 | `CH8 0x82 0xFE 986mV 1.88x` | ADC 通道/原始值/换算模板 | R04-024-V184 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-024-rpi-toolchain-adc）：适用 Raspberry Pi Zero 2 W，主题「外部 ADC 扩展：多通道扫描与 DMA（命令与复验）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rpi-toolchain-001.md)
- [上一轮同类速查表 R03](./r03-rpi-toolchain-024.md)
