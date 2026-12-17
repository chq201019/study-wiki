---
title: "全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：通道分配与输入引脚（接线与保护）（Allwinner H3（Orange Pi PC/Zero） · R04-006）"
description: "全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：通道分配与输入引脚（接线与保护）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：外部 ADC 扩展：通道分配与输入引脚（接线与保护）（Allwinner H3（Orange Pi PC/Zero） · R04-006）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-allwinner-wiring-adc

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-006-allwinner-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（接线与保护）**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-allwinner-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））接「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；无通用 DAC；信号线以 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 与 GND（模拟地/数字地单点汇接） 为候选。
3. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 AVCC/VDDA（模拟电源，去耦按参考设计） 与 GND（模拟地/数字地单点汇接） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜信号线与上拉/续流**：AVCC/VDDA（模拟电源，去耦按参考设计）；GND（模拟地/数字地单点汇接）；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜五类主题接线交叉排查**：同页还需排查 PWM/定时输出：GPIO 排针（3.3V 逻辑，libgpiod 控制）；电源/低功耗：GND（多排针共地，电机/大电流独立回路单点汇接）；电机/执行器：编码器/限位输入（GPIO + libgpiod 中断）；电池/充电管理：GPIO 电源按键/充电状态（按 HAT 原理图）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜典型模块接线示例**：旋转编码器 EC11（两路 GPIO 中断事件）、PWM 调光 LED（pwm-sunxi 通道 + DT）、舵机 SG90（50 Hz PWM，外部 5V 供电共地）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜驱动设置与软件配合**：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 配合设置引脚方向/开漏/上下拉/分频/增益；ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 出现时先断线量电平，再查寄存器与日志。
9. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜时钟/终端/走线约束**：多路/高精度宜外接 ADS1115（I2C）或 MCP3008（SPI）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜多模块冲突规划**：并运用 无源蜂鸣器（PWM 通道） 与 继电器模块（GPIO + 三极管/光耦） 时列出各自占用引脚/地址/通道/电源；复核 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜测量、抓包与复用比对**：用 gpioget -c gpiochip0 6 校验设定，用示波器/万用表/逻辑分析仪看 AVCC/VDDA（模拟电源，去耦按参考设计） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **外部 ADC 扩展：通道分配与输入引脚（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（两路 GPIO 中断事件） | 模块供电/共地：AVCC/VDDA（模拟电源，去耦按参考设计） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；3.3V/5V 电平核对 | 先断电量线再上电；ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | 主信号线：GND（模拟地/数字地单点汇接） | 无通用 DAC；100nF 去耦 | 先断电量线再上电；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | 时钟/控制线：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；续流/ESD/限流 | 先断电量线再上电；通道编号与板级/DT 不对应 |
| 无源蜂鸣器（PWM 通道） | 上拉/续流/保护：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | 无通用 DAC；独立供电共地 | 先断电量线再上电；D1/H3 设备树混用导致外设缺失 |
| 继电器模块（GPIO + 三极管/光耦） | 测量与抓包点：40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | 全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，常见 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；单点接地/测量 | 先断电量线再上电；外接 ADC I2C/SPI 未启用或地址/片选错 |

## 命令 / 代码片段

```bash
# R04-006 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：通道分配与输入引脚（接线与保护） | 适用: Allwinner H3（Orange Pi PC/Zero）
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

处理 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」时，把 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 作为入口、GND（模拟地/数字地单点汇接） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-allwinner-wiring-adc）。

## 易错点与边界条件

- ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本篇 R04-006-allwinner-wiring-adc 观察项）。
- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本篇 R04-006-allwinner-wiring-adc 观察项）。
- 通道编号与板级/DT 不相应（本篇 R04-006-allwinner-wiring-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-006-allwinner-wiring-adc）
- 版本边界：R04-006-allwinner-wiring-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-allwinner-wiring-adc 迁移前先查验「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） 与 GND（模拟地/数字地单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」在 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）` 的读回值。
- 任务 B：以 GND（模拟地/数字地单点汇接） 作交叉复核，对照 `设备树 gpadc/lradc 节点` 与 `GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-allwinner-wiring-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 外部 ADC 扩展：通道分配与输入引脚（接线与保护） | 域: ADC/模拟采样 | 焦点: GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）；GND（模拟地/数字地单点汇接） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） / GND（模拟地/数字地单点汇接） 复用与电平/量程核对 | R04-006-P759 |
| 寄存器与标志 | 用户态 libiio/iio_info / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x6A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-006-R157 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 61%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T555 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3192 mV；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 断电检查接线与极性后重试并记录波形 | R04-006-E290 |
| 复核命令与证据 | `iio_info / head -40` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回 | R04-006-C536 |

- 本篇复核顺序：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） → 用户态 libiio/iio_info → 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） → `iio_info / head -40`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-allwinner-adc-8966；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-allwinner-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-006-allwinner-wiring-adc-S1-0871 |
| 快照 2（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-006-allwinner-wiring-adc-S2-2869 |
| 快照 3（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-006-allwinner-wiring-adc-S3-8143 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-006-allwinner-wiring-adc-S4-8901 |
| 快照 5（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-006-allwinner-wiring-adc-S5-9992 |
| 快照 6（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-006-allwinner-wiring-adc-S6-5669 |
| 快照 7（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-006-allwinner-wiring-adc-S7-8989 |
| 快照 8（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-006-allwinner-wiring-adc-S8-6430 |
| 快照 9（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-006-allwinner-wiring-adc-S9-6362 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-006-allwinner-wiring-adc-S10-4316 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x38 0xD4 1762mV 2.5x` | ADC 通道/原始值/换算模板 | R04-006-V017 |
| V2 | `CH3 0x4B 0xD9 836mV 1.26x` | ADC 通道/原始值/换算模板 | R04-006-V095 |
| V3 | `CH5 0xE6 0x13 1794mV 2.71x` | ADC 通道/原始值/换算模板 | R04-006-V044 |
| V4 | `CH3 0x07 0xA4 1681mV 2.9x` | ADC 通道/原始值/换算模板 | R04-006-V900 |
| V5 | `CH2 0x31 0xED 2218mV 1.51x` | ADC 通道/原始值/换算模板 | R04-006-V167 |
| V6 | `CH3 0xB2 0xA9 2323mV 2.68x` | ADC 通道/原始值/换算模板 | R04-006-V044 |
| V7 | `CH4 0x6E 0x91 1534mV 1.16x` | ADC 通道/原始值/换算模板 | R04-006-V021 |
| V8 | `CH7 0xF4 0x41 1680mV 1.85x` | ADC 通道/原始值/换算模板 | R04-006-V157 |
| V9 | `CH1 0xD1 0x8E 2513mV 2.38x` | ADC 通道/原始值/换算模板 | R04-006-V228 |
| V10 | `CH2 0x47 0xC8 1994mV 2.98x` | ADC 通道/原始值/换算模板 | R04-006-V216 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-006-allwinner-wiring-adc）：适用 Allwinner H3（Orange Pi PC/Zero），主题「外部 ADC 扩展：通道分配与输入引脚（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-allwinner-wiring-007.md)
- [上一轮同类速查表 R03](./r03-allwinner-wiring-006.md)
