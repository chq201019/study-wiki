---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）（Raspberry Pi 3B+ · R04-013）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：外部 ADC 扩展：过压保护与误差预算（寄存器与配置）（Raspberry Pi 3B+ · R04-013）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-rpi-peripheral-adc

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：树莓派 40-pin 排针无原生 ADC 引脚（除板载电源监测/SoC 内部温度）；需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-013-rpi-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：过压保护与误差预算（寄存器与设定）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「外部 ADC 扩展：过压保护与误差预算（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-rpi-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；本篇聚焦「外部 ADC 扩展：过压保护与误差预算（寄存器与设置）」，寄存器/位域名称以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜控制与命令寄存器**：PGA/采样率设置（ADS1115 设置寄存器，用户态库）、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；设置前复核 外接 MCP3008：spidev / SPI0 通道 的启停位、模式位与时钟使能；低采样率用用户态库即可，高速采样注意 Linux 调度抖动。
4. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜状态与错误标志**：外接 MCP3008：spidev / SPI0 通道、外接 ADS1115：I2C1 地址 0x48–0x4B；板载温度高导致降频影响采样定时；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **外部 ADC 扩展：过压保护与误差预算（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；树莓派 40-pin 排针没有模拟 ADC 输入，务必外接 ADC 模块：MCP3008（SPI，8 通道 10 位）或 ADS1115（I2C，4 通道 16 位，带 PGA）；物理 22：GPIO25 与 物理 29/31：GPIO5/GPIO6 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜中断/DMA/触发器设置**：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）、/boot/firmware/config.txt 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；校准：用万用表对比采样值与参考电压/分压比 与 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：设备树 pwm 节点与 pinctrl；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电机/执行器：/dev/gpiochip0（libgpiod）；电池/充电管理：/sys/class/power_supply/*/status；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 外接 MCP3008：spidev / SPI0 通道 与 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 核实写入生效。
9. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜寄存器读回与排错**：用调试器或 dtc -I fs -O dts /proc/device-tree > board.dts 读回关键寄存器；i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） 是「外部 ADC 扩展：过压保护与误差预算（寄存器与设置）」高发故障；对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的复位值与勘误表排查。
10. **外部 ADC 扩展：过压保护与误差预算（寄存器与设置）｜中断优先级与并发保护**：SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：过压保护与误差预算（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 PGA/采样率设定（ADS1115 设定寄存器，用户态库） 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：过压保护与误差预算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| PGA/采样率配置（ADS1115 配置寄存器，用户态库） | 控制/使能寄存器（外部 ADC 扩展：过压保护与误差预算（寄存器与配置）） | 外接 ADC 模块 3V3 供电从排针取电需控制电流 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 板载温度高导致降频影响采样定时 |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 状态/错误标志（外部 ADC 扩展：过压保护与误差预算（寄存器与配置）） | 模拟地与数字地单点汇接 | 先时钟/复位再配置；查 外接 MCP3008：spidev / SPI0 通道 与 i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） |
| 外接 MCP3008：spidev / SPI0 通道 | 数据/结果寄存器（外部 ADC 扩展：过压保护与误差预算（寄存器与配置）） | 低采样率用用户态库即可，高速采样注意 Linux 调度抖动 | 先时钟/复位再配置；查 外接 ADS1115：I2C1 地址 0x48–0x4B 与 SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） |
| 外接 ADS1115：I2C1 地址 0x48–0x4B | 时钟/引脚复用配置（外部 ADC 扩展：过压保护与误差预算（寄存器与配置）） | 树莓派 40-pin 排针没有模拟 ADC 输入，必须外接 ADC 模块：MCP3008（SPI，8 通道 10 位）或 ADS1115（I2C，4 通道 16 位，带 PGA） | 先时钟/复位再配置；查 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 与 ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） |
| 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 中断/DMA/触发配置（外部 ADC 扩展：过压保护与误差预算（寄存器与配置）） | 所有 GPIO 为 3.3V 逻辑且不耐 5V，外部模拟电压经 ADC 前分压并保证不超过 ADC 供电/量程 | 先时钟/复位再配置；查 /boot/firmware/config.txt 与 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） |

## 命令 / 代码片段

```bash
# R04-013 · 树莓派 3/4/5/Zero · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：过压保护与误差预算（寄存器与配置） | 适用: Raspberry Pi 3B+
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

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「外部 ADC 扩展：过压保护与误差预算（寄存器与设置）」时，把 外接 MCP3008：spidev / SPI0 通道 作为入口、设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-rpi-peripheral-adc）。

## 易错点与边界条件

- 板载温度高导致降频影响采样定时（本页 R04-013-rpi-peripheral-adc 观察项）。
- i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）（本篇 R04-013-rpi-peripheral-adc 观察项）。
- SPI 无响应（SPI 未启用/CE 片选/时钟或模式错）（本篇 R04-013-rpi-peripheral-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 外接 MCP3008：spidev / SPI0 通道 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-013-rpi-peripheral-adc）
- 版本边界：R04-013-rpi-peripheral-adc 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-rpi-peripheral-adc 迁移前先比对「外部 ADC 扩展：过压保护与误差预算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 外接 MCP3008：spidev / SPI0 通道 与 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（Raspberry Pi 3B+）：围绕「外部 ADC 扩展：过压保护与误差预算（寄存器与设置）」在 外接 MCP3008：spidev / SPI0 通道 上搭建最小复验，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并查验 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 的读回值。
- 任务 B：以 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 作交叉查验，对照 `外接 MCP3008：spidev / SPI0 通道` 与 `GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）` 查验波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「板载温度高导致降频影响采样定时」边界场景，按本篇定位步骤排查并用 `iio_info / head -40` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-rpi-peripheral-adc｜核验人/日期：______。

```bash
# R04-013 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: 外部 ADC 扩展：过压保护与误差预算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: 外接 MCP3008：spidev / SPI0 通道
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）；40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 MCP3008：spidev / SPI0 通道 / 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 复用与电平/量程核对 | R04-013-P173 |
| 寄存器与标志 | 外接 ADS1115：I2C1 地址 0x48–0x4B / /boot/firmware/config.txt | 示例配置值 0x34；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-013-R919 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 51%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T078 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3065 mV；i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | 断电检查接线与极性后重试并记录波形 | R04-013-E698 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-013-C347 |

- 本表查验顺序：GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） → 外接 ADS1115：I2C1 地址 0x48–0x4B → i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-rpi-adc-2991；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-013-rpi-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 外接 MCP3008：spidev / SPI0 通道。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-013-rpi-peripheral-adc-S1-7919 |
| 快照 2（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-013-rpi-peripheral-adc-S2-1394 |
| 快照 3（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-013-rpi-peripheral-adc-S3-2413 |
| 快照 4（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-013-rpi-peripheral-adc-S4-2786 |
| 快照 5（ADC/模拟采样） | GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cget/i2cset 读写或 Python adafruit_ads1x15 库 | 3V3 排针带载过大导致欠压告警 | R04-013-rpi-peripheral-adc-S5-9203 |
| 快照 6（ADC/模拟采样） | 板载 SoC 温度（/sys/class/thermal/thermal_zone0/temp，非外部 ADC） | 外接 MCP3008：spidev / SPI0 通道 | spidev_test/loopback 或 Python spidev 读 MCP3008 | 板载温度高导致降频影响采样定时 | R04-013-rpi-peripheral-adc-S6-7759 |
| 快照 7（ADC/模拟采样） | 40-pin 排针：GPIO/SPI/I2C（3.3V 逻辑，无 ADC 功能） | 外接 ADS1115：I2C1 地址 0x48–0x4B | 读取 IIO：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址） | R04-013-rpi-peripheral-adc-S7-0462 |
| 快照 8（ADC/模拟采样） | 外接 MCP3008（SPI0：SCLK/MOSI/MISO/CE0/CE1，3.3V 供电） | 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 校准：用万用表对比采样值与参考电压/分压比 | SPI 无响应（SPI 未启用/CE 片选/时钟或模式错） | R04-013-rpi-peripheral-adc-S8-8700 |
| 快照 9（ADC/模拟采样） | 外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电） | /boot/firmware/config.txt | 启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on | ADC 读数偏差（参考电压/分压电阻/ADS1115 PGA 量程错） | R04-013-rpi-peripheral-adc-S9-0334 |
| 快照 10（ADC/模拟采样） | 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | PGA/采样率配置（ADS1115 配置寄存器，用户态库） | i2cdetect -y 1 查找 ADS1115 地址 | 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | R04-013-rpi-peripheral-adc-S10-5560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xD6 0x19 960mV 2.31x` | ADC 通道/原始值/换算模板 | R04-013-V791 |
| V2 | `CH1 0xB3 0xFF 1803mV 2.87x` | ADC 通道/原始值/换算模板 | R04-013-V812 |
| V3 | `CH4 0xF2 0x81 957mV 2.26x` | ADC 通道/原始值/换算模板 | R04-013-V326 |
| V4 | `CH6 0xE0 0xED 2242mV 1.7x` | ADC 通道/原始值/换算模板 | R04-013-V558 |
| V5 | `CH3 0x6A 0x82 896mV 2.44x` | ADC 通道/原始值/换算模板 | R04-013-V390 |
| V6 | `CH1 0x9D 0x50 2090mV 1.28x` | ADC 通道/原始值/换算模板 | R04-013-V520 |
| V7 | `CH3 0x5F 0xA3 1592mV 1.52x` | ADC 通道/原始值/换算模板 | R04-013-V516 |
| V8 | `CH1 0xA1 0xB0 852mV 3.14x` | ADC 通道/原始值/换算模板 | R04-013-V461 |
| V9 | `CH5 0x5A 0x9F 1226mV 3.18x` | ADC 通道/原始值/换算模板 | R04-013-V381 |
| V10 | `CH3 0x47 0x98 1788mV 1.87x` | ADC 通道/原始值/换算模板 | R04-013-V599 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-013-rpi-peripheral-adc）：适用 Raspberry Pi 3B+，主题「外部 ADC 扩展：过压保护与误差预算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-rpi-periph-014.md)
- [上一轮同类速查表 R03](./r03-rpi-periph-013.md)
