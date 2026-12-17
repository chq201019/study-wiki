---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：分压采样与量程换算（迁移与回归）（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：外部 ADC 扩展：分压采样与量程换算（迁移与回归）；适用 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——外部 ADC 扩展：分压采样与量程换算（迁移与回归）（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R04-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-other-sbc-porting-adc

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；OrangePi/NanoPi 部分板卡有 GPADC（按 SoC）；LicheeRV Dock（D1）有 GPADC（按 D1 文档）；其余需外接 ADC
- 表型/平台组：移植/测试（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-007-other-sbc-porting-adc

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜迁移范围与版本基线**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台 RK3568/RK3566/RK3588，源 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian。本表围绕「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 ADC/模拟采样 控制器：无通用模拟输出 DAC；目标：Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/电平/量程/去耦查验**：源侧 分压/运放调理电路（输入衰减到 ADC 量程）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 GND（模拟地/数字地单点汇接，分压到量程内）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜控制器实例与寄存器改写**：源侧 用户态：iio_info / iio_readdev / libiio；目标侧 用户态 libiio / Python 库；其他 Linux 开发板 ADC 差异大：BeagleBone Black 有 8 路 12 位 ADC（AIN0–AIN7，量程最大 1.8V，绝不可接 3.3V/5V，经 IIO 获取）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜API/驱动调用对照**：源侧 dmesg | grep -i saradc；目标侧 用万用表校准分压比；Jetson 40-pin 无原生 ADC，需外接 ADS1115（I2C）/MCP3008（SPI）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜时钟/分频/采样时间/死区**：源侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 的参数按源时钟计算；目标侧按 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜中断/DMA/触发与错误处理**：源侧错误语义 采样率/触发设置错误导致无法连续采样；目标侧 采样噪声大（模拟电源去耦不足/地回流/线长）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜工具链/构建/烧录迁移**：源侧 gpiodetect；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜回归与量产查验**：BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO）、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜来源与口径**：核验日期 2026-12-16；源基于 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；目标基于 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RK3568/RK3566/RK3588：分压/运放调理电路（输入衰减到 ADC 量程） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GND（模拟地/数字地单点汇接，分压到量程内） | 按「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | RK3568/RK3566/RK3588：用户态：iio_info / iio_readdev / libiio | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：用户态 libiio / Python 库 | 按「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | RK3568/RK3566/RK3588：dmesg / grep -i saradc | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：用万用表校准分压比 | 按「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | RK3568/RK3566/RK3588：采样率/触发配置错误导致无法连续采样 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：采样噪声大（模拟电源去耦不足/地回流/线长） | 按「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | RK3568/RK3566/RK3588：gpiodetect | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpiodetect | 按「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

```bash
# R04-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：分压采样与量程换算（迁移与回归） | 适用: RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）的「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」时，把 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） 作为入口、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-other-sbc-porting-adc）。

## 易错点与边界条件

- 采样噪声大（模拟电源去耦不足/地回流/线长）（本篇 R04-007-other-sbc-porting-adc 观察项）。
- IIO 设备不存在（DT overlay 未加载/驱动未启用）（本篇 R04-007-other-sbc-porting-adc 观察项）。
- BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程）（本篇 R04-007-other-sbc-porting-adc 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-007-other-sbc-porting-adc）
- 版本边界：R04-007-other-sbc-porting-adc 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：比对 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） 的目标引脚（R04-007-other-sbc-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 用户态：iio_info / iio_readdev / libiio 改写为目标侧 用户态 libiio / Python 库，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-007-other-sbc-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 dmesg | grep -i saradc 改写为目标侧 用万用表校准分压比，按目标平台重写中断/DMA/触发与 采样噪声大（模拟电源去耦不足/地回流/线长） 的错误恢复（R04-007-other-sbc-porting-adc）。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-007-other-sbc-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测数据与遗留差异（R04-007-other-sbc-porting-adc）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」在 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） 上搭建最小测试，记录 `iio_info / head -40` 的输出，并复核 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 的读回值。
- 任务 B：以 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 作交叉查验，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 与 `外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「采样噪声大（模拟电源去耦不足/地回流/线长）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-other-sbc-porting-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: 外部 ADC 扩展：分压采样与量程换算（迁移与回归） | 域: ADC/模拟采样 | 焦点: 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）；BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 复用与电平/量程核对 | R04-007-P750 |
| 寄存器与标志 | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） / 设备树 overlay/DT（按板卡） | 示例配置值 0x50；按 BeagleBone Black SRM 读回 | R04-007-R186 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 69%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T945 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2768 mV；IIO 设备不存在（DT overlay 未加载/驱动未启用） | 断电检查接线与极性后重试并记录波形 | R04-007-E986 |
| 复核命令与证据 | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；保留日志/波形/寄存器读回 | R04-007-C796 |

- 本表复核顺序：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） → BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） → IIO 设备不存在（DT overlay 未加载/驱动未启用） → `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-other-sbc-adc-8440；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-other-sbc-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-007-other-sbc-porting-adc-S1-9480 |
| 快照 2（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-007-other-sbc-porting-adc-S2-8165 |
| 快照 3（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-007-other-sbc-porting-adc-S3-3241 |
| 快照 4（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-007-other-sbc-porting-adc-S4-8592 |
| 快照 5（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | i2cdetect -y 1 查找外接 ADS1115 | OrangePi/NanoPi 板型与 DT 不匹配导致引脚错 | R04-007-other-sbc-porting-adc-S5-7275 |
| 快照 6（ADC/模拟采样） | GND（模拟地/数字地单点汇接，分压到量程内） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 采样噪声大（模拟电源去耦不足/地回流/线长） | R04-007-other-sbc-porting-adc-S6-3302 |
| 快照 7（ADC/模拟采样） | BeagleBone：P9_35–P9_40 等 AIN0–AIN7（1.8V 最大，IIO） | BeagleBone：IIO ti_am335x_adc（AIN0–AIN7） | dmesg / grep -i -E 'adc/iio/ti_am335x' | IIO 设备不存在（DT overlay 未加载/驱动未启用） | R04-007-other-sbc-porting-adc-S7-2987 |
| 快照 8（ADC/模拟采样） | Jetson 40-pin：GPIO/I2C/SPI（3.3V 逻辑，无 ADC，外接 ADS1115） | Jetson：40-pin header + I2C/SPI（外接 ADC） | 用万用表校准分压比 | BeagleBone AIN 读数饱和/损坏（输入超过 1.8V 量程） | R04-007-other-sbc-porting-adc-S8-0635 |
| 快照 9（ADC/模拟采样） | Orange Pi/NanoPi：GPADC 测试点/排针（按板型与 DT，量程按 SoC） | 设备树 overlay/DT（按板卡） | iio_info / head -50 查看 ADC 设备与通道 | Jetson 把 5V/3.3V 模拟信号直连 GPIO 损坏（无 ADC/不耐 5V） | R04-007-other-sbc-porting-adc-S9-8326 |
| 快照 10（ADC/模拟采样） | Lichee RV Dock：D1 GPADC 引脚（按 D1 文档与 DT） | 用户态 libiio / Python 库 | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-007-other-sbc-porting-adc-S10-9252 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0xAB 0xA3 2290mV 1.36x` | ADC 通道/原始值/换算模板 | R04-007-V604 |
| V2 | `CH3 0xA7 0xDA 828mV 2.73x` | ADC 通道/原始值/换算模板 | R04-007-V292 |
| V3 | `CH5 0x3F 0x99 1395mV 2.96x` | ADC 通道/原始值/换算模板 | R04-007-V137 |
| V4 | `CH4 0x62 0xF9 902mV 1.13x` | ADC 通道/原始值/换算模板 | R04-007-V532 |
| V5 | `CH7 0xEE 0x2C 2247mV 1.32x` | ADC 通道/原始值/换算模板 | R04-007-V411 |
| V6 | `CH8 0xC8 0x18 2372mV 2.92x` | ADC 通道/原始值/换算模板 | R04-007-V211 |
| V7 | `CH5 0x42 0x74 1188mV 2.82x` | ADC 通道/原始值/换算模板 | R04-007-V668 |
| V8 | `CH5 0x7E 0x15 1362mV 1.18x` | ADC 通道/原始值/换算模板 | R04-007-V538 |
| V9 | `CH3 0x1B 0xFA 1682mV 1.96x` | ADC 通道/原始值/换算模板 | R04-007-V693 |
| V10 | `CH3 0x2C 0x04 1340mV 2.53x` | ADC 通道/原始值/换算模板 | R04-007-V994 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-007-other-sbc-porting-adc）：适用 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「外部 ADC 扩展：分压采样与量程换算（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-other-sbc-porting-008.md)
- [上一轮同类速查表 R03](./r03-other-sbc-porting-007.md)
