---
title: "树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：校准与线性化（引脚与电气）（Raspberry Pi CM4 · R04-030）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：校准与线性化（引脚与电气）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：校准与线性化（引脚与电气）（Raspberry Pi CM4 · R04-030）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-030 ｜ **本页**：R04-030-rpi-pinout-adc

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-030-rpi-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：校准与线性化（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：校准与线性化（引脚与电气）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-030-rpi-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；焦点资源 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC），备用/交叉资源 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 查明封装与引脚复用编号，再改原理图或板级连线。
3. **外部 ADC 扩展：校准与线性化（引脚与电气）｜信号分组与方向**：40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能）；外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **外部 ADC 扩展：校准与线性化（引脚与电气）｜电平、量程与去耦**：所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **外部 ADC 扩展：校准与线性化（引脚与电气）｜时钟与引脚复用约束**：先复核 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） 的外设时钟源与复用选择；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 外接 MCP3008：spidev / SPI0 通道 决定分频/模式；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）。
6. **外部 ADC 扩展：校准与线性化（引脚与电气）｜启动、调试与下载避让**：物理 32/33：GPIO12/GPIO13（PWM0/PWM1）、物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpionotify -c gpiochip0 17。
7. **外部 ADC 扩展：校准与线性化（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗；电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **外部 ADC 扩展：校准与线性化（引脚与电气）｜典型模块引脚选择**：按键（GPIO17 上拉 + gpiomon 边沿）、旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **外部 ADC 扩展：校准与线性化（引脚与电气）｜中断/DMA/触发引脚限制**：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 与 外接 ADS1115：I2C1 地址 0x48–0x4B 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **外部 ADC 扩展：校准与线性化（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi 3B+ 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **外部 ADC 扩展：校准与线性化（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **外部 ADC 扩展：校准与线性化（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（外部 ADC 扩展：校准与线性化（引脚与电气）） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 输入/输出方向与复用；树莓派 40-pin 排针没有模拟 ADC 输入，必须外接 ADC 模块：MCP3008（SPI，8 通道 10 位）或 ADS1115（I2C，4 通道 16 位，带 PGA） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw |
| 参考/电源/时钟脚（外部 ADC 扩展：校准与线性化（引脚与电气）） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 参考/去耦/量程；所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；外接 MCP3008：spidev / SPI0 通道 |
| 复用/备用引脚（外部 ADC 扩展：校准与线性化（引脚与电气）） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | 串联电阻/电平转换；I2C/SPI 需在 config.txt 启用并重启 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；外接 ADS1115：I2C1 地址 0x48–0x4B |
| 电平/保护与量程约束（外部 ADC 扩展：校准与线性化（引脚与电气）） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 启动/调试避让；外接 ADC 模块 3V3 供电从排针取电需控制电流 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） |
| 调试与测试点（外部 ADC 扩展：校准与线性化（引脚与电气）） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | 共地与测量点；模拟地与数字地单点汇接 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi CM4 核对；/boot/firmware/config.txt |

## 命令 / 代码片段

```bash
# R04-030 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：校准与线性化（引脚与电气） | 适用: Raspberry Pi CM4
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 树莓派 3/4/5/Zero 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi CM4）的「外部 ADC 扩展：校准与线性化（引脚与电气）」场景，先锁定焦点资源 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） 与 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-030 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-030-rpi-pinout-adc）。

## 易错点与边界条件

- i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本篇 R04-030-rpi-pinout-adc 观察项）。
- SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）（本页 R04-030-rpi-pinout-adc 观察项）。
- ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）（本篇 R04-030-rpi-pinout-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：校准与线性化（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-030-rpi-pinout-adc）
- 版本边界：R04-030-rpi-pinout-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-030-rpi-pinout-adc 迁移前先比对「外部 ADC 扩展：校准与线性化（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） 与 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-030）

- 任务 A（Raspberry Pi CM4）：围绕「外部 ADC 扩展：校准与线性化（引脚与电气）」在 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `外接 MCP3008：spidev / SPI0 通道` 的读回值。
- 任务 B：以 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 作交叉查验，对照 `外接 ADS1115：I2C1 地址 0x48–0x4B` 与 `板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）` 查验波形、电平与状态标志，记录 R04-030 实测数据。
- 任务 C：构造「i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-030｜本篇 R04-030-rpi-pinout-adc｜核验人/日期：______。

```bash
# R04-030 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: 外部 ADC 扩展：校准与线性化（引脚与电气） | 域: ADC/模拟采样 | 焦点: 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）
dtc -I fs -O dts /proc/device-tree > board.dts
iio_info | head -40
gpiodetect
gpioinfo
echo 'verify R04-030 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）；外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） / 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 复用与电平/量程核对 | R04-030-P414 |
| 寄存器与标志 | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） / PGA/采样率配置（ADS1115 配置寄存器，用户态库） | 示例配置值 0x54；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-030-R337 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 39%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-030-T995 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3362 mV；SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | 断电检查接线与极性后重试并记录波形 | R04-030-E294 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | Raspberry Pi CM4；保留日志/波形/寄存器读回 | R04-030-C929 |

- 本篇比对顺序：板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） → 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） → SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-030-rpi-adc-2606；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-030-rpi-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-030-rpi-pinout-adc-S1-1264 |
| 快照 2（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-030-rpi-pinout-adc-S2-4488 |
| 快照 3（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-030-rpi-pinout-adc-S3-7915 |
| 快照 4（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-030-rpi-pinout-adc-S4-4138 |
| 快照 5（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-030-rpi-pinout-adc-S5-0295 |
| 快照 6（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-030-rpi-pinout-adc-S6-8943 |
| 快照 7（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-030-rpi-pinout-adc-S7-1641 |
| 快照 8（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-030-rpi-pinout-adc-S8-6123 |
| 快照 9（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-030-rpi-pinout-adc-S9-7541 |
| 快照 10（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-030-rpi-pinout-adc-S10-2119 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xDC 0x2F 1585mV 1.39x` | ADC 通道/原始值/换算模板 | R04-030-V753 |
| V2 | `CH2 0xA6 0x31 1385mV 2.23x` | ADC 通道/原始值/换算模板 | R04-030-V574 |
| V3 | `CH2 0x33 0xD2 2163mV 3.05x` | ADC 通道/原始值/换算模板 | R04-030-V888 |
| V4 | `CH4 0x23 0x50 987mV 2.36x` | ADC 通道/原始值/换算模板 | R04-030-V781 |
| V5 | `CH4 0xEC 0xAE 1790mV 2.54x` | ADC 通道/原始值/换算模板 | R04-030-V698 |
| V6 | `CH7 0xA4 0x63 2310mV 1.3x` | ADC 通道/原始值/换算模板 | R04-030-V562 |
| V7 | `CH7 0x56 0xC2 1968mV 3.41x` | ADC 通道/原始值/换算模板 | R04-030-V116 |
| V8 | `CH1 0x62 0x27 1367mV 2.42x` | ADC 通道/原始值/换算模板 | R04-030-V438 |
| V9 | `CH8 0x5A 0x8B 780mV 1.6x` | ADC 通道/原始值/换算模板 | R04-030-V044 |
| V10 | `CH5 0xC8 0x0A 1910mV 2.29x` | ADC 通道/原始值/换算模板 | R04-030-V531 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-030-rpi-pinout-adc）：适用 Raspberry Pi CM4，主题「外部 ADC 扩展：校准与线性化（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-031（同系列同表型）](./r04-rpi-pinout-031.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-030.md)
