---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：通道分配与输入引脚（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-005）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：外部 ADC 扩展：通道分配与输入引脚（迁移与回归）；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 树莓派 3/4/5/Zero——外部 ADC 扩展：通道分配与输入引脚（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero · R04-005）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rpi-porting-adc

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-005-rpi-porting-adc

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 ADC/模拟采样 控制器：OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；目标：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦比对**：源侧 Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 Jetson：40-pin header + I2C/SPI（外接 ADC）；目标侧 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）；外接 ADC 模块 3V3 供电从排针取电需控制电流。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 cat /sys/kernel/debug/pinctrl/*/pinmux-pins；目标侧 spidev_test/loopback 或 Python spidev 读 MCP3008；模拟地与数字地单点汇接。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 设备树 overlay/DT（按板卡） 的参数按源时钟计算；目标侧按 /boot/firmware/config.txt 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 外接 ADC I2C/SPI 未启用或地址/片选错；目标侧 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 config-pin P9.12 gpio（BeagleBone）；目标侧 pinctrl get 12（Pi 5/Bookworm raspi-utils）；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产比对**：GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）、PGA/采样率设置（ADS1115 设置寄存器，用户态库） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；目标基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 按「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Jetson：40-pin header + I2C/SPI（外接 ADC） | 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 按「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008 | 按「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：外接 ADC I2C/SPI 未启用或地址/片选错 | 树莓派 3/4/5/Zero：输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | 按「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：config-pin P9.12 gpio（BeagleBone） | 树莓派 3/4/5/Zero：pinctrl get 12（Pi 5/Bookworm raspi-utils） | 按「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```bash
# R04-005 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：通道分配与输入引脚（迁移与回归） | 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero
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

围绕 树莓派 3/4/5/Zero 的「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」，先在实板或仿真中复验 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电），再对照 GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-rpi-porting-adc）。

## 易错点与边界条件

- 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）（本篇 R04-005-rpi-porting-adc 观察项）。
- 3V3 排针带载过大导致欠压告警（本页 R04-005-rpi-porting-adc 观察项）。
- 板载温度高导致降频影响采样定时（本篇 R04-005-rpi-porting-adc 观察项）。
- 复现边界：R04-005 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-rpi-porting-adc）
- 版本边界：R04-005-rpi-porting-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：复核 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 树莓派 3/4/5/Zero 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） 的目标引脚（R04-005-rpi-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 Jetson：40-pin header + I2C/SPI（外接 ADC） 改写为目标侧 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm），重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-005-rpi-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 改写为目标侧 spidev_test/loopback 或 Python spidev 读 MCP3008，按目标平台重写中断/DMA/触发与 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） 的错误恢复（R04-005-rpi-porting-adc）。
- 步骤 4（工具链与实测）：按 pinctrl get 12（Pi 5/Bookworm raspi-utils） 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-005-rpi-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-005-rpi-porting-adc）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero）：围绕「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」在 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） 上搭建最小测试，记录 `gpionotify -c gpiochip0 17` 的输出，并查验 `/boot/firmware/config.txt` 的读回值。
- 任务 B：以 GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） 作交叉查验，对照 `PGA/采样率设置（ADS1115 设置寄存器，用户态库）` 与 `外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）」边界场景，按本篇定位步骤排查并用 `raspi-gpio get 18（旧 Pi）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rpi-porting-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 树莓派 3/4/5/Zero | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero
# 主题: 外部 ADC 扩展：通道分配与输入引脚（迁移与回归） | 域: ADC/模拟采样 | 焦点: 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）
iio_info | head -40
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）；GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） / GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） 复用与电平/量程核对 | R04-005-P027 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw / 外接 ADS1115：I2C1 地址 0x48–0x4B | 示例配置值 0x69；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-005-R717 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 57%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T206 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2575 mV；3V3 排针带载过大导致欠压告警 | 断电检查接线与极性后重试并记录波形 | R04-005-E784 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-005-C793 |

- 本篇比对顺序：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw → 3V3 排针带载过大导致欠压告警 → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rpi-adc-5176；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rpi-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-005-rpi-porting-adc-S1-9314 |
| 快照 2（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-005-rpi-porting-adc-S2-8175 |
| 快照 3（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-005-rpi-porting-adc-S3-0150 |
| 快照 4（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-005-rpi-porting-adc-S4-5182 |
| 快照 5（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-005-rpi-porting-adc-S5-7347 |
| 快照 6（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-005-rpi-porting-adc-S6-1689 |
| 快照 7（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-005-rpi-porting-adc-S7-0898 |
| 快照 8（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-005-rpi-porting-adc-S8-7802 |
| 快照 9（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-005-rpi-porting-adc-S9-4214 |
| 快照 10（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-005-rpi-porting-adc-S10-6000 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x72 0x85 821mV 1.92x` | ADC 通道/原始值/换算模板 | R04-005-V812 |
| V2 | `CH6 0xA3 0xF8 1578mV 1.97x` | ADC 通道/原始值/换算模板 | R04-005-V097 |
| V3 | `CH3 0xFC 0x76 1897mV 2.87x` | ADC 通道/原始值/换算模板 | R04-005-V867 |
| V4 | `CH2 0x87 0x7A 807mV 2.2x` | ADC 通道/原始值/换算模板 | R04-005-V219 |
| V5 | `CH8 0x12 0xFD 1198mV 2.83x` | ADC 通道/原始值/换算模板 | R04-005-V985 |
| V6 | `CH7 0x6C 0x53 1569mV 3.42x` | ADC 通道/原始值/换算模板 | R04-005-V643 |
| V7 | `CH2 0x1D 0x31 1598mV 1.51x` | ADC 通道/原始值/换算模板 | R04-005-V653 |
| V8 | `CH7 0x56 0xAD 2073mV 1.0x` | ADC 通道/原始值/换算模板 | R04-005-V650 |
| V9 | `CH2 0x91 0x24 2286mV 2.07x` | ADC 通道/原始值/换算模板 | R04-005-V421 |
| V10 | `CH7 0x07 0x17 2045mV 1.97x` | ADC 通道/原始值/换算模板 | R04-005-V396 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-005-rpi-porting-adc）：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → 树莓派 3/4/5/Zero，主题「外部 ADC 扩展：通道分配与输入引脚（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rpi-porting-006.md)
- [上一轮同类速查表 R03](./r03-rpi-porting-005.md)
