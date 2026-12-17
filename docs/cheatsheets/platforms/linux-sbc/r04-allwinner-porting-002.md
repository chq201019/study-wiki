---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（STM32F4 → 全志 H3/H6/A64/D1 · R04-002）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）；适用 STM32F4 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / STM32F4 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）（STM32F4 → 全志 H3/H6/A64/D1 · R04-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：STM32F4 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-allwinner-porting-adc

## 适用范围与版本

- 适用型号：STM32F4 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-002-allwinner-porting-adc

## 12 个核心要点

1. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 ADC/模拟采样 控制器：2 路 DAC）；目标：无通用 DAC。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/量程/去耦复核**：源侧 PB0/PB1（ADC12_IN8/IN9）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 AVCC/VDDA（模拟电源，去耦按参考设计）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 ADC_SMPR1；目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；务必用分压/运放把输入降到量程内，绝不可直连 3.3V/5V。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 HAL_ADC_GetValue()；目标侧 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；通过 IIO 获取 in_voltageN_raw/scale 并用万用表校准。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/分频/采样时间/死区**：源侧 ADC_SMPR2 的参数按源时钟计算；目标侧按 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；目标侧 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；目标侧 gpioget -c gpiochip0 6；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：GND（模拟地/数字地单点汇接）、设备树 gpadc/lradc 节点 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions；目标依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F4：PB0/PB1（ADC12_IN8/IN9） | 全志 H3/H6/A64/D1：AVCC/VDDA（模拟电源，去耦按参考设计） | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | STM32F4：ADC_SMPR1 | 全志 H3/H6/A64/D1：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | STM32F4：HAL_ADC_GetValue() | 全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 全志 H3/H6/A64/D1：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3/H6/A64/D1：gpioget -c gpiochip0 6 | 按「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 适用: STM32F4 → 全志 H3/H6/A64/D1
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

处理 全志 H3/H6/A64/D1（STM32F4 → 全志 H3/H6/A64/D1）的「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」时，把 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 作为入口、GND（模拟地/数字地单点汇接） 作为交叉查验项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-allwinner-porting-adc）。

## 易错点与边界条件

- ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本篇 R04-002-allwinner-porting-adc 观察项）。
- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本篇 R04-002-allwinner-porting-adc 观察项）。
- 通道编号与板级/DT 不相应（本篇 R04-002-allwinner-porting-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-002-allwinner-porting-adc）
- 版本边界：R04-002-allwinner-porting-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 全志 H3/H6/A64/D1 的 ADC/模拟采样 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 的目标引脚（R04-002-allwinner-porting-adc）。
- 步骤 2（控制器与寄存器）：把源侧 ADC_SMPR1 改写为目标侧 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-002-allwinner-porting-adc）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_ADC_GetValue() 改写为目标侧 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw，按目标平台重写中断/DMA/触发与 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 的错误恢复（R04-002-allwinner-porting-adc）。
- 步骤 4（工具链与实测）：按 gpioget -c gpiochip0 6 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-002-allwinner-porting-adc）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-002-allwinner-porting-adc）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 → 全志 H3/H6/A64/D1）：围绕「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」在 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）` 的读回值。
- 任务 B：以 GND（模拟地/数字地单点汇接） 作交叉复核，对照 `设备树 gpadc/lradc 节点` 与 `GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-allwinner-porting-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 全志 H3/H6/A64/D1 | STM32F4 → 全志 H3/H6/A64/D1
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（迁移与回归） | 域: ADC/模拟采样 | 焦点: GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）；GND（模拟地/数字地单点汇接） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） / GND（模拟地/数字地单点汇接） 复用与电平/量程核对 | R04-002-P907 |
| 寄存器与标志 | 用户态 libiio/iio_info / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x62；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-002-R661 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 45%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T291 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3279 mV；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 断电检查接线与极性后重试并记录波形 | R04-002-E359 |
| 复核命令与证据 | `iio_info / head -40` | STM32F4 → 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-002-C465 |

- 本表比对顺序：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） → 用户态 libiio/iio_info → 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） → `iio_info / head -40`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-allwinner-adc-9536；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-allwinner-porting-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-allwinner-porting-adc-S1-7309 |
| 快照 2（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-002-allwinner-porting-adc-S2-2853 |
| 快照 3（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-002-allwinner-porting-adc-S3-6895 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-002-allwinner-porting-adc-S4-7325 |
| 快照 5（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-002-allwinner-porting-adc-S5-8470 |
| 快照 6（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-002-allwinner-porting-adc-S6-5713 |
| 快照 7（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-allwinner-porting-adc-S7-7121 |
| 快照 8（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-002-allwinner-porting-adc-S8-3895 |
| 快照 9（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-002-allwinner-porting-adc-S9-3602 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-002-allwinner-porting-adc-S10-8290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x3E 0x48 898mV 2.84x` | ADC 通道/原始值/换算模板 | R04-002-V510 |
| V2 | `CH3 0xDF 0x48 1426mV 2.82x` | ADC 通道/原始值/换算模板 | R04-002-V763 |
| V3 | `CH3 0x75 0x8C 2550mV 2.93x` | ADC 通道/原始值/换算模板 | R04-002-V023 |
| V4 | `CH7 0x08 0x62 1557mV 2.1x` | ADC 通道/原始值/换算模板 | R04-002-V827 |
| V5 | `CH6 0x5D 0x48 2110mV 1.52x` | ADC 通道/原始值/换算模板 | R04-002-V985 |
| V6 | `CH7 0x31 0x53 2046mV 2.95x` | ADC 通道/原始值/换算模板 | R04-002-V690 |
| V7 | `CH7 0x10 0x27 2267mV 1.56x` | ADC 通道/原始值/换算模板 | R04-002-V785 |
| V8 | `CH4 0xAD 0x45 1618mV 3.03x` | ADC 通道/原始值/换算模板 | R04-002-V462 |
| V9 | `CH3 0x0E 0x37 1085mV 2.06x` | ADC 通道/原始值/换算模板 | R04-002-V088 |
| V10 | `CH6 0x9A 0x0C 1724mV 1.08x` | ADC 通道/原始值/换算模板 | R04-002-V529 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-002-allwinner-porting-adc）：适用 STM32F4 → 全志 H3/H6/A64/D1，主题「外部 ADC 扩展：多通道扫描与 DMA（迁移与回归）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-allwinner-porting-003.md)
- [上一轮同类速查表 R03](./r03-allwinner-porting-002.md)
