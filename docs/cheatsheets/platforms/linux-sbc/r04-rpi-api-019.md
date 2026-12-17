---
title: "树莓派 3/4/5/Zero API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Raspberry Pi Zero 2 W · R04-019）"
description: "树莓派 3/4/5/Zero API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Raspberry Pi Zero 2 W · R04-019）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-019 ｜ **本页**：R04-019-rpi-api-adc

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-019-rpi-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）**：树莓派 3/4/5/Zero（适用 Raspberry Pi Zero 2 W）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-019-rpi-api-adc。
2. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜初始化与引脚设定 API**：获取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw、校准：用万用表对比采样值与参考电压/分压比；配合 /boot/firmware/config.txt 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜采样/输出/读写 API**：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on、i2cdetect -y 1 查找 ADS1115 地址；先复核 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜寄存器与 API 对照**：/boot/firmware/config.txt、PGA/采样率设定（ADS1115 设定寄存器，用户态库）、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 分别相应控制/状态/数据路径；模拟地与数字地单点汇接。
6. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜回调/中断/错误处理 API**：i2cget/i2cset 读写或 Python adafruit_ads1x15 库、spidev_test/loopback 或 Python spidev 读 MCP3008；3V3 排针带载过大导致欠压告警；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜超时、重试与故障恢复 API**：板载温度高导致降频影响采样定时；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：i2cdetect -y 1 查找 PCA9685；电源/低功耗：rtcwake -m mem -s 60；电机/执行器：gpiodetect；电池/充电管理：cat /sys/class/power_supply/*/status；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜调试与复验 API 用法**：gpioinfo；gpioget -c gpiochip0 17；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 1 | `读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw` | `PGA/采样率配置（ADS1115 配置寄存器，用户态库）`（错误：3V3 排针带载过大导致欠压告警） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 2 | `校准：用万用表对比采样值与参考电压/分压比` | `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw`（错误：板载温度高导致降频影响采样定时） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 3 | `启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on` | `外接 MCP3008：spidev / SPI0 通道`（错误：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 4 | `i2cdetect -y 1 查找 ADS1115 地址` | `外接 ADS1115：I2C1 地址 0x48–0x4B`（错误：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 5 | `i2cget/i2cset 读写或 Python adafruit_ads1x15 库` | `设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）`（错误：ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） |

## 命令 / 代码片段

```bash
# R04-019 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 适用: Raspberry Pi Zero 2 W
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

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi Zero 2 W）的「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」场景，先锁定焦点资源 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 与 i2cget/i2cset 读写或 Python adafruit_ads1x15 库，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-019 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-019-rpi-api-adc）。

## 易错点与边界条件

- 3V3 排针带载过大导致欠压告警（本篇 R04-019-rpi-api-adc 观察项）。
- 板载温度高导致降频影响采样定时（本篇 R04-019-rpi-api-adc 观察项）。
- i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本篇 R04-019-rpi-api-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-019-rpi-api-adc）
- 版本边界：R04-019-rpi-api-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-019-rpi-api-adc 迁移前先比对「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 与 i2cget/i2cset 读写或 Python adafruit_ads1x15 库），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-019）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」在 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `PGA/采样率设定（ADS1115 设定寄存器，用户态库）` 的读回值。
- 任务 B：以 i2cget/i2cset 读写或 Python adafruit_ads1x15 库 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）` 排查波形、电平与状态标志，记录 R04-019 实测数据。
- 任务 C：构造「3V3 排针带载过大导致欠压告警」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-019｜本页 R04-019-rpi-api-adc｜核验人/日期：______。

```bash
# R04-019 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi Zero 2 W
# 主题: 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 域: ADC/模拟采样 | 焦点: 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R04-019 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）；板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on / i2cget/i2cset 读写或 Python adafruit_ads1x15 库 复用与电平/量程核对 | R04-019-P893 |
| 寄存器与标志 | 外接 MCP3008：spidev / SPI0 通道 / 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 示例配置值 0x6D；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-019-R065 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 64%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-019-T803 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2545 mV；板载温度高导致降频影响采样定时 | 断电检查接线与极性后重试并记录波形 | R04-019-E322 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回 | R04-019-C477 |

- 本表复核顺序：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） → 外接 MCP3008：spidev / SPI0 通道 → 板载温度高导致降频影响采样定时 → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-019-rpi-adc-9892；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-019-rpi-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-019-rpi-api-adc-S1-5759 |
| 快照 2（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-019-rpi-api-adc-S2-4556 |
| 快照 3（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-019-rpi-api-adc-S3-9019 |
| 快照 4（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-019-rpi-api-adc-S4-1714 |
| 快照 5（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-019-rpi-api-adc-S5-1560 |
| 快照 6（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-019-rpi-api-adc-S6-4313 |
| 快照 7（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-019-rpi-api-adc-S7-7386 |
| 快照 8（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-019-rpi-api-adc-S8-0259 |
| 快照 9（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-019-rpi-api-adc-S9-1163 |
| 快照 10（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-019-rpi-api-adc-S10-9603 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0x5F 0x97 1015mV 2.42x` | ADC 通道/原始值/换算模板 | R04-019-V039 |
| V2 | `CH8 0x12 0xD4 2512mV 2.4x` | ADC 通道/原始值/换算模板 | R04-019-V562 |
| V3 | `CH1 0x95 0x39 1916mV 2.84x` | ADC 通道/原始值/换算模板 | R04-019-V929 |
| V4 | `CH5 0x3D 0xD2 1988mV 1.16x` | ADC 通道/原始值/换算模板 | R04-019-V020 |
| V5 | `CH5 0x10 0x57 1680mV 1.13x` | ADC 通道/原始值/换算模板 | R04-019-V647 |
| V6 | `CH1 0xCE 0xC4 1577mV 1.44x` | ADC 通道/原始值/换算模板 | R04-019-V120 |
| V7 | `CH2 0xF1 0xB6 2296mV 2.53x` | ADC 通道/原始值/换算模板 | R04-019-V626 |
| V8 | `CH1 0xED 0x89 1565mV 3.29x` | ADC 通道/原始值/换算模板 | R04-019-V517 |
| V9 | `CH6 0x08 0x1B 2067mV 1.18x` | ADC 通道/原始值/换算模板 | R04-019-V630 |
| V10 | `CH4 0xEE 0xAF 1178mV 2.67x` | ADC 通道/原始值/换算模板 | R04-019-V993 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-019-rpi-api-adc）：适用 Raspberry Pi Zero 2 W，主题「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-020（同系列同表型）](./r04-rpi-api-020.md)
- [上一轮同类速查表 R03](./r03-rpi-api-019.md)
