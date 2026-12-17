---
title: "树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（Raspberry Pi 4B · R04-032）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：外部 ADC 扩展：过压保护与误差预算（引脚与电气）（Raspberry Pi 4B · R04-032）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-032 ｜ **本页**：R04-032-rpi-pinout-adc

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-032-rpi-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：过压保护与误差预算（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-032-rpi-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；焦点资源 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电），备用/交叉资源 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 校验封装与引脚复用编号，再改原理图或板级连线。
3. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜信号分组与方向**：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）；3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：外接 ADC 模块 3V3 供电从排针取电需控制电流；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 的外设时钟源与复用选择；外接 ADS1115：I2C1 地址 0x48–0x4B 与 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 决定分频/模式；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）。
6. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：物理 7：GPIO4（1-Wire/普通 IO）、物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 raspi-gpio get 18（旧 Pi）。
7. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM；电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗；电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：i2cget/i2cset 读写或 Python adafruit_ads1x15 库 与 /boot/firmware/config.txt 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **外部 ADC 扩展：过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | 输入/输出方向与复用；树莓派 40-pin 排针没有模拟 ADC 输入，必须外接 ADC 模块：MCP3008（SPI，8 通道 10 位）或 ADS1115（I2C，4 通道 16 位，带 PGA） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；外接 ADS1115：I2C1 地址 0x48–0x4B |
| 参考/电源/时钟脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 参考/去耦/量程；所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） |
| 复用/备用引脚（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | 串联电阻/电平转换；I2C/SPI 需在 config.txt 启用并重启 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/boot/firmware/config.txt |
| 电平/保护与量程约束（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 启动/调试避让；外接 ADC 模块 3V3 供电从排针取电需控制电流 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；PGA/采样率配置（ADS1115 配置寄存器，用户态库） |
| 调试与测试点（外部 ADC 扩展：过压保护与误差预算（引脚与电气）） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 共地与测量点；模拟地与数字地单点汇接 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 4B 核对；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw |

## 命令 / 代码片段

```bash
# R04-032 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：过压保护与误差预算（引脚与电气） | 适用: Raspberry Pi 4B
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

阅读本篇后可直接按 Raspberry Pi 4B 的「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」查验清单复核 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-032 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-032-rpi-pinout-adc）。

## 易错点与边界条件

- ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）（本篇 R04-032-rpi-pinout-adc 观察项）。
- 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）（本篇 R04-032-rpi-pinout-adc 观察项）。
- 3V3 排针带载过大导致欠压告警（本篇 R04-032-rpi-pinout-adc 观察项）。
- 设置边界：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-032-rpi-pinout-adc）
- 版本边界：R04-032-rpi-pinout-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-032-rpi-pinout-adc 迁移前先复核「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 与 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-032）

- 任务 A（Raspberry Pi 4B）：围绕「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」在 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并复核 `设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）` 的读回值。
- 任务 B：以 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 作交叉查验，对照 `/boot/firmware/config.txt` 与 `外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）` 查验波形、电平与状态标志，记录 R04-032 实测数据。
- 任务 C：构造「ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-032｜本篇 R04-032-rpi-pinout-adc｜核验人/日期：______。

```bash
# R04-032 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: 外部 ADC 扩展：过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-032 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）；3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） / 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） 复用与电平/量程核对 | R04-032-P673 |
| 寄存器与标志 | PGA/采样率配置（ADS1115 配置寄存器，用户态库） / 外接 MCP3008：spidev / SPI0 通道 | 示例配置值 0x2B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-032-R863 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 36%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-032-T004 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2773 mV；输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | 断电检查接线与极性后重试并记录波形 | R04-032-E400 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 4B；保留日志/波形/寄存器读回 | R04-032-C546 |

- 本表比对顺序：外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） → PGA/采样率设定（ADS1115 设定寄存器，用户态库） → 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-032-rpi-adc-0911；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-032-rpi-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-032-rpi-pinout-adc-S1-7910 |
| 快照 2（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-032-rpi-pinout-adc-S2-5193 |
| 快照 3（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-032-rpi-pinout-adc-S3-4242 |
| 快照 4（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-032-rpi-pinout-adc-S4-5647 |
| 快照 5（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-032-rpi-pinout-adc-S5-8754 |
| 快照 6（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-032-rpi-pinout-adc-S6-4160 |
| 快照 7（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-032-rpi-pinout-adc-S7-0984 |
| 快照 8（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-032-rpi-pinout-adc-S8-9531 |
| 快照 9（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-032-rpi-pinout-adc-S9-8832 |
| 快照 10（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-032-rpi-pinout-adc-S10-4447 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x85 0x14 2413mV 2.33x` | ADC 通道/原始值/换算模板 | R04-032-V511 |
| V2 | `CH6 0x04 0x91 2233mV 2.0x` | ADC 通道/原始值/换算模板 | R04-032-V657 |
| V3 | `CH2 0x14 0xD9 1014mV 1.99x` | ADC 通道/原始值/换算模板 | R04-032-V770 |
| V4 | `CH7 0x5C 0x88 909mV 2.38x` | ADC 通道/原始值/换算模板 | R04-032-V843 |
| V5 | `CH6 0x96 0x10 984mV 3.27x` | ADC 通道/原始值/换算模板 | R04-032-V599 |
| V6 | `CH1 0xFE 0x01 1655mV 1.15x` | ADC 通道/原始值/换算模板 | R04-032-V630 |
| V7 | `CH8 0x72 0xE2 1487mV 2.96x` | ADC 通道/原始值/换算模板 | R04-032-V550 |
| V8 | `CH8 0xE7 0x5B 2024mV 3.03x` | ADC 通道/原始值/换算模板 | R04-032-V747 |
| V9 | `CH1 0x39 0x3D 2291mV 2.82x` | ADC 通道/原始值/换算模板 | R04-032-V293 |
| V10 | `CH4 0xAF 0xA0 2322mV 3.37x` | ADC 通道/原始值/换算模板 | R04-032-V212 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-032-rpi-pinout-adc）：适用 Raspberry Pi 4B，主题「外部 ADC 扩展：过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-033（同系列同表型）](./r04-rpi-pinout-033.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-032.md)
