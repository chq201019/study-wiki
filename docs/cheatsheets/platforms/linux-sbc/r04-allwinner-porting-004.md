---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：噪声滤波与平均值（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-004）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：外部 ADC 扩展：噪声滤波与平均值（迁移与回归）；适用 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：噪声滤波与平均值（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-allwinner-porting-adc

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-004-allwinner-porting-adc

## 12 个核心要点

1. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 树莓派 3/4/5/Zero，源 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04。本表围绕「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 ADC/模拟采样 控制器：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；目标：无通用 DAC。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/量程/去耦复核**：源侧 3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm）；目标侧 设备树 gpadc/lradc 节点；通过 IIO 获取 in_voltageN_raw/scale 并用万用表校准。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 spidev_test/loopback 或 Python spidev 读 MCP3008；目标侧 i2cdetect -y 0 外接 ADS1115；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/分频/采样时间/死区**：源侧 /boot/firmware/config.txt 的参数按源时钟计算；目标侧按 用户态 libiio/iio_info 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入）；目标侧 通道编号与板级/DT 不相应；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 gpiomon -c gpiochip0 17；目标侧 gpiomon -c gpiochip0 6；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产排查**：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI）、外接 ADC：i2c-dev/spidev 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；目标基于 xfel / sunxi-fel 工具与 Linux 6.6 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 树莓派 3/4/5/Zero：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流） | 全志 H3/H6/A64/D1：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 按「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | 树莓派 3/4/5/Zero：设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） | 全志 H3/H6/A64/D1：设备树 gpadc/lradc 节点 | 按「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | 树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008 | 全志 H3/H6/A64/D1：i2cdetect -y 0 外接 ADS1115 | 按「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | 树莓派 3/4/5/Zero：输入超过 3.3V 损坏树莓派 GPIO（无 5V 耐压/无模拟输入） | 全志 H3/H6/A64/D1：通道编号与板级/DT 不对应 | 按「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | 树莓派 3/4/5/Zero：gpiomon -c gpiochip0 17 | 全志 H3/H6/A64/D1：gpiomon -c gpiochip0 6 | 按「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：噪声滤波与平均值（迁移与回归） | 适用: 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 全志 H3/H6/A64/D1 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」，先在实板或仿真中测试 GND（模拟地/数字地单点汇接），再对照 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） 与下方表格完成设定复核。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-allwinner-porting-adc）。

## 易错点与边界条件

- 通道编号与板级/DT 不相应（本页 R04-004-allwinner-porting-adc 观察项）。
- D1/H3 设备树混用导致外设缺失（本篇 R04-004-allwinner-porting-adc 观察项）。
- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-004-allwinner-porting-adc 观察项）。
- 复现边界：R04-004 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-004-allwinner-porting-adc）
- 版本边界：R04-004-allwinner-porting-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：复核 树莓派 3/4/5/Zero 与 全志 H3/H6/A64/D1 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GND（模拟地/数字地单点汇接） 的目标引脚（R04-004-allwinner-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 设备树 overlay（dtoverlay=spi0-1cs / i2c_arm） 改写为目标侧 设备树 gpadc/lradc 节点，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-004-allwinner-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 spidev_test/loopback 或 Python spidev 读 MCP3008 改写为目标侧 i2cdetect -y 0 外接 ADS1115，按目标平台重写中断/DMA/触发与 通道编号与板级/DT 不相应 的错误恢复（R04-004-allwinner-porting-adc）。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 6 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-allwinner-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-004-allwinner-porting-adc）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1）：围绕「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」在 GND（模拟地/数字地单点汇接） 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并查验 `用户态 libiio/iio_info` 的读回值。
- 任务 B：以 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） 作交叉比对，对照 `外接 ADC：i2c-dev/spidev` 与 `GND（模拟地/数字地单点汇接）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「通道编号与板级/DT 不相应」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-allwinner-porting-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 全志 H3/H6/A64/D1 | 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
# 主题: 外部 ADC 扩展：噪声滤波与平均值（迁移与回归） | 域: ADC/模拟采样 | 焦点: GND（模拟地/数字地单点汇接）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
iio_info | head -40
gpiodetect
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（模拟地/数字地单点汇接）；外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | GND（模拟地/数字地单点汇接） / 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） 复用与电平/量程核对 | R04-004-P044 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw / 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | 示例配置值 0x4A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-004-R415 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 54%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T420 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2812 mV；D1/H3 设备树混用导致外设缺失 | 断电检查接线与极性后重试并记录波形 | R04-004-E496 |
| 复核命令与证据 | `gpioinfo` | 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-004-C587 |

- 本篇比对顺序：GND（模拟地/数字地单点汇接） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw → D1/H3 设备树混用导致外设缺失 → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-allwinner-adc-7570；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-allwinner-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GND（模拟地/数字地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-004-allwinner-porting-adc-S1-5225 |
| 快照 2（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-allwinner-porting-adc-S2-5715 |
| 快照 3（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-004-allwinner-porting-adc-S3-8666 |
| 快照 4（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-004-allwinner-porting-adc-S4-5103 |
| 快照 5（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-004-allwinner-porting-adc-S5-1681 |
| 快照 6（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-004-allwinner-porting-adc-S6-6338 |
| 快照 7（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-004-allwinner-porting-adc-S7-8738 |
| 快照 8（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-allwinner-porting-adc-S8-5395 |
| 快照 9（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-004-allwinner-porting-adc-S9-1489 |
| 快照 10（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-004-allwinner-porting-adc-S10-8129 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x17 0x12 1086mV 2.36x` | ADC 通道/原始值/换算模板 | R04-004-V632 |
| V2 | `CH7 0xCD 0xFC 2226mV 1.42x` | ADC 通道/原始值/换算模板 | R04-004-V924 |
| V3 | `CH3 0x62 0x33 1098mV 1.0x` | ADC 通道/原始值/换算模板 | R04-004-V899 |
| V4 | `CH3 0xAA 0x15 1102mV 2.24x` | ADC 通道/原始值/换算模板 | R04-004-V039 |
| V5 | `CH7 0xBD 0x4C 1954mV 1.46x` | ADC 通道/原始值/换算模板 | R04-004-V474 |
| V6 | `CH3 0x9B 0xF1 2320mV 1.64x` | ADC 通道/原始值/换算模板 | R04-004-V302 |
| V7 | `CH1 0xA5 0x50 1526mV 2.88x` | ADC 通道/原始值/换算模板 | R04-004-V725 |
| V8 | `CH7 0x37 0x92 1410mV 1.77x` | ADC 通道/原始值/换算模板 | R04-004-V382 |
| V9 | `CH3 0xF2 0x74 931mV 3.0x` | ADC 通道/原始值/换算模板 | R04-004-V180 |
| V10 | `CH4 0xB8 0xAE 772mV 2.84x` | ADC 通道/原始值/换算模板 | R04-004-V299 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-004-allwinner-porting-adc）：适用 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1，主题「外部 ADC 扩展：噪声滤波与平均值（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-allwinner-porting-005.md)
- [上一轮同类速查表 R03](./r03-allwinner-porting-004.md)
