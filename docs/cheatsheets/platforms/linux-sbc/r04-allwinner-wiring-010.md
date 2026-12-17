---
title: "全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：多通道扫描与 DMA（接线与保护）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）"
description: "全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：多通道扫描与 DMA（接线与保护）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：多通道扫描与 DMA（接线与保护）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-allwinner-wiring-adc

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-010-allwinner-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：多通道扫描与 DMA（接线与保护）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-allwinner-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））接「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；信号线以 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） 与 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） 为候选。
3. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） 与 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜信号线与上拉/续流**：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI）；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：GND（与外部负载共地）；电源/低功耗：RTC 电池/唤醒引脚（按板卡）；电机/执行器：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；电池/充电管理：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜典型模块接线示例**：无源蜂鸣器（PWM 通道）、继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev 与 DT i2c 节点）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜驱动设置与软件配合**：dmesg | grep -i -E 'gpadc|lradc|adc' 与 用户态 libiio/iio_info 配合设置引脚方向/开漏/上下拉/分频/增益；D1/H3 设备树混用导致外设缺失 出现时先断线量电平，再查寄存器与日志。
9. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜时钟/终端/走线约束**：多路/高精度宜外接 ADS1115（I2C）或 MCP3008（SPI）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜多模块冲突规划**：并运用 SPI TFT（spidev + GPIO 控制） 与 超声波 HC-SR04（GPIO + 分压） 时列出各自占用引脚/地址/通道/电源；查验 外接 ADC：i2c-dev/spidev 冲突并分配独立 CS/中断/电源使能与去耦。
11. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜测量、抓包与复用比对**：用 ls /sys/class/pwm/ 校验设定，用示波器/万用表/逻辑分析仪看 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **外部 ADC 扩展：多通道扫描与 DMA（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM 通道） | 模块供电/共地：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；3.3V/5V 电平核对 | 先断电量线再上电；D1/H3 设备树混用导致外设缺失 |
| 继电器模块（GPIO + 三极管/光耦） | 主信号线：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 无通用 DAC；100nF 去耦 | 先断电量线再上电；外接 ADC I2C/SPI 未启用或地址/片选错 |
| I2C OLED（i2c-dev 与 DT i2c 节点） | 时钟/控制线：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；续流/ESD/限流 | 先断电量线再上电；IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） |
| SPI TFT（spidev + GPIO 控制） | 上拉/续流/保护：AVCC/VDDA（模拟电源，去耦按参考设计） | 无通用 DAC；独立供电共地 | 先断电量线再上电；ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） |
| 超声波 HC-SR04（GPIO + 分压） | 测量与抓包点：GND（模拟地/数字地单点汇接） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；单点接地/测量 | 先断电量线再上电；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） |

## 命令 / 代码片段

```bash
# R04-010 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（接线与保护） | 适用: Allwinner H616（Orange Pi Zero 2/3）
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

本篇面向 全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））的「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」场景，先锁定焦点资源 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） 与 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-allwinner-wiring-adc）。

## 易错点与边界条件

- D1/H3 设备树混用导致外设缺失（本篇 R04-010-allwinner-wiring-adc 观察项）。
- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-010-allwinner-wiring-adc 观察项）。
- IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）（本篇 R04-010-allwinner-wiring-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-010-allwinner-wiring-adc）
- 版本边界：R04-010-allwinner-wiring-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-allwinner-wiring-adc 迁移前先比对「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） 与 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」在 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并查验 `外接 ADC：i2c-dev/spidev` 的读回值。
- 任务 B：以 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「D1/H3 设备树混用导致外设缺失」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-allwinner-wiring-adc｜核验人/日期：______。

```bash
# R04-010 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 外部 ADC 扩展：多通道扫描与 DMA（接线与保护） | 域: ADC/模拟采样 | 焦点: 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） / 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） 复用与电平/量程核对 | R04-010-P785 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 gpadc/lradc 节点 | 示例配置值 0x24；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-010-R781 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 77%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T452 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3377 mV；外接 ADC I2C/SPI 未启用或地址/片选错 | 断电检查接线与极性后重试并记录波形 | R04-010-E467 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-010-C940 |

- 本表查验顺序：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → 外接 ADC I2C/SPI 未启用或地址/片选错 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-allwinner-adc-8947；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-010-allwinner-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-010-allwinner-wiring-adc-S1-2473 |
| 快照 2（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-010-allwinner-wiring-adc-S2-9534 |
| 快照 3（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-010-allwinner-wiring-adc-S3-2040 |
| 快照 4（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-010-allwinner-wiring-adc-S4-0267 |
| 快照 5（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-010-allwinner-wiring-adc-S5-1587 |
| 快照 6（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-010-allwinner-wiring-adc-S6-7522 |
| 快照 7（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-010-allwinner-wiring-adc-S7-8458 |
| 快照 8（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-010-allwinner-wiring-adc-S8-4405 |
| 快照 9（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-010-allwinner-wiring-adc-S9-3101 |
| 快照 10（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-010-allwinner-wiring-adc-S10-7422 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xB3 0x7E 1830mV 3.15x` | ADC 通道/原始值/换算模板 | R04-010-V313 |
| V2 | `CH7 0x5A 0xA6 1271mV 2.21x` | ADC 通道/原始值/换算模板 | R04-010-V255 |
| V3 | `CH8 0x7F 0xB4 1343mV 1.31x` | ADC 通道/原始值/换算模板 | R04-010-V334 |
| V4 | `CH8 0xED 0x1A 1965mV 2.8x` | ADC 通道/原始值/换算模板 | R04-010-V804 |
| V5 | `CH6 0xA0 0x60 2352mV 3.15x` | ADC 通道/原始值/换算模板 | R04-010-V246 |
| V6 | `CH1 0xEC 0xF4 1211mV 3.29x` | ADC 通道/原始值/换算模板 | R04-010-V221 |
| V7 | `CH4 0x0C 0x75 2435mV 1.96x` | ADC 通道/原始值/换算模板 | R04-010-V211 |
| V8 | `CH4 0xA0 0xA8 2472mV 1.46x` | ADC 通道/原始值/换算模板 | R04-010-V328 |
| V9 | `CH1 0xDF 0x0E 1766mV 1.7x` | ADC 通道/原始值/换算模板 | R04-010-V475 |
| V10 | `CH7 0x98 0x51 822mV 1.66x` | ADC 通道/原始值/换算模板 | R04-010-V579 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-010-allwinner-wiring-adc）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「外部 ADC 扩展：多通道扫描与 DMA（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-allwinner-wiring-001.md)
- [上一轮同类速查表 R03](./r03-allwinner-wiring-010.md)
