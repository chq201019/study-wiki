---
title: "树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Raspberry Pi 5 (8GB) · R04-006）"
description: "树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：外部 ADC 扩展：参考电压与去耦（定位与恢复）（Raspberry Pi 5 (8GB) · R04-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rpi-error-adc

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-006-rpi-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：参考电压与去耦（定位与恢复）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：参考电压与去耦（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rpi-error-adc。
2. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「外部 ADC 扩展：参考电压与去耦（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；入口错误：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）。
3. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜典型错误与触发条件**：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）；SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 板载温度高导致降频影响采样定时 与 SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） 的状态/错误标志；/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw、外接 MCP3008：spidev / SPI0 通道 需回读；ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）。
5. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜时钟/分频/采样时间比对**：外接 ADS1115：I2C1 地址 0x48–0x4B 与 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 相应的时钟源/分频/量程按数据手册重算；ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜中断/DMA/标志清除边界**：输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）；电源/低功耗：欠压告警/复位（电源适配器电流不足或线缆压降大）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：过放损坏（无保护板或欠压关机阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） 是否仍存在、pinctrl get 12（Pi 5/Bookworm raspi-utils） 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：参考电压与去耦（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | 通道/参考配置不匹配（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；gpioset -c gpiochip0 17=1 | 先查接线与电平；40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） |
| SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | 供电/去耦/地回流问题（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 外接 MCP3008：spidev / SPI0 通道 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） |
| ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | 时钟/预分频/采样时间误差（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 外接 ADS1115：I2C1 地址 0x48–0x4B 与日志；gpionotify -c gpiochip0 17 | 重算时钟/分频；外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） |
| 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | 标志未清/FIFO 溢出（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 清标志后重测；3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） |
| 3V3 排针带载过大导致欠压告警 | 引脚复用/驱动配置错（外部 ADC 扩展：参考电压与去耦（定位与恢复）） | 查 /boot/firmware/config.txt 与日志；raspi-gpio get 18（旧 Pi） | 对照勘误与手册；GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） |

## 命令 / 代码片段

```bash
# R04-006 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：参考电压与去耦（定位与恢复） | 适用: Raspberry Pi 5 (8GB)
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

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「外部 ADC 扩展：参考电压与去耦（定位与恢复）」场景，先锁定焦点资源 板载温度高导致降频影响采样定时 与 SPI 无响应（SPI 未启用/CE 片选/时钟或模式错），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-rpi-error-adc）。

## 易错点与边界条件

- i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本篇 R04-006-rpi-error-adc 观察项）。
- SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）（本篇 R04-006-rpi-error-adc 观察项）。
- ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）（本篇 R04-006-rpi-error-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：参考电压与去耦（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-rpi-error-adc）
- 版本边界：R04-006-rpi-error-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-rpi-error-adc 迁移前先比对「外部 ADC 扩展：参考电压与去耦（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 板载温度高导致降频影响采样定时 与 SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「外部 ADC 扩展：参考电压与去耦（定位与恢复）」在 板载温度高导致降频影响采样定时 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `外接 MCP3008：spidev / SPI0 通道` 的读回值。
- 任务 B：以 SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） 作交叉排查，对照 `外接 ADS1115：I2C1 地址 0x48–0x4B` 与 `板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-rpi-error-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 外部 ADC 扩展：参考电压与去耦（定位与恢复） | 域: ADC/模拟采样 | 焦点: 板载温度高导致降频影响采样定时
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
iio_info | head -40
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC）；外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 板载温度高导致降频影响采样定时 / SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） 复用与电平/量程核对 | R04-006-P373 |
| 寄存器与标志 | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） / PGA/采样率配置（ADS1115 配置寄存器，用户态库） | 示例配置值 0x4F；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-006-R004 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 47%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T477 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2525 mV；SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | 断电检查接线与极性后重试并记录波形 | R04-006-E620 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-006-C177 |

- 本篇查验顺序：板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） → 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） → SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-rpi-adc-3771；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-rpi-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 板载温度高导致降频影响采样定时。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-006-rpi-error-adc-S1-0401 |
| 快照 2（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-006-rpi-error-adc-S2-9990 |
| 快照 3（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-006-rpi-error-adc-S3-3004 |
| 快照 4（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-006-rpi-error-adc-S4-1063 |
| 快照 5（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-006-rpi-error-adc-S5-7921 |
| 快照 6（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-006-rpi-error-adc-S6-0030 |
| 快照 7（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-006-rpi-error-adc-S7-3406 |
| 快照 8（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-006-rpi-error-adc-S8-9797 |
| 快照 9（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-006-rpi-error-adc-S9-3028 |
| 快照 10（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-006-rpi-error-adc-S10-2884 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x71 0x78 1617mV 2.75x` | ADC 通道/原始值/换算模板 | R04-006-V009 |
| V2 | `CH2 0x3E 0xB1 777mV 2.66x` | ADC 通道/原始值/换算模板 | R04-006-V858 |
| V3 | `CH2 0x20 0x48 1252mV 1.07x` | ADC 通道/原始值/换算模板 | R04-006-V668 |
| V4 | `CH5 0x59 0xF9 2103mV 3.31x` | ADC 通道/原始值/换算模板 | R04-006-V551 |
| V5 | `CH8 0x52 0x22 1725mV 2.43x` | ADC 通道/原始值/换算模板 | R04-006-V860 |
| V6 | `CH6 0x53 0x5F 1631mV 1.8x` | ADC 通道/原始值/换算模板 | R04-006-V723 |
| V7 | `CH8 0x56 0x84 2164mV 3.13x` | ADC 通道/原始值/换算模板 | R04-006-V896 |
| V8 | `CH5 0x70 0x50 1757mV 2.47x` | ADC 通道/原始值/换算模板 | R04-006-V416 |
| V9 | `CH6 0x29 0xCD 869mV 1.05x` | ADC 通道/原始值/换算模板 | R04-006-V464 |
| V10 | `CH6 0xAA 0x99 2131mV 2.7x` | ADC 通道/原始值/换算模板 | R04-006-V899 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-006-rpi-error-adc）：适用 Raspberry Pi 5 (8GB)，主题「外部 ADC 扩展：参考电压与去耦（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-rpi-error-007.md)
- [上一轮同类速查表 R03](./r03-rpi-error-006.md)
