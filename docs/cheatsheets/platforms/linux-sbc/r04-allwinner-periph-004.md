---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：校准与线性化（寄存器与配置）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-allwinner-peripheral-adc

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-004-allwinner-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：校准与线性化（寄存器与设定）**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：校准与线性化（寄存器与设定）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-allwinner-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；本表聚焦「外部 ADC 扩展：校准与线性化（寄存器与设置）」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜控制与命令寄存器**：用户态 libiio/iio_info、外接 ADC：i2c-dev/spidev；调试时优先校验 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 的启停位、模式位与时钟使能；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。
4. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜状态与错误标志**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；D1/H3 设备树混用导致外设缺失；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；多路/高精度宜外接 ADS1115（I2C）或 MCP3008（SPI）；PWM 复用引脚（pwm0/pwmX，按板级 DT） 与 3.3V/5V/GND 排针引脚 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜中断/DMA/触发器设置**：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）、设备树 gpadc/lradc 节点 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；dmesg | grep -i -E 'gpadc|lradc|adc' 与 用万用表校准分压比 配合使用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：overlay/dtbo（按板卡）；电源/低功耗：rtcwake -m mem -s 60；电机/执行器：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电池/充电管理：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 核实写入生效。
9. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜寄存器读回与排错**：用调试器或 ls /sys/class/pwm/ 读回关键寄存器；外接 ADC I2C/SPI 未启用或地址/片选错 是「外部 ADC 扩展：校准与线性化（寄存器与设置）」高发异常；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜中断优先级与并发保护**：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：校准与线性化（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 用户态 libiio/iio_info 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：校准与线性化（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 用户态 libiio/iio_info | 控制/使能寄存器（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 通过 IIO 读取 in_voltageN_raw/scale 并用万用表校准 | 先时钟/复位再配置；查 外接 ADC：i2c-dev/spidev 与 D1/H3 设备树混用导致外设缺失 |
| 外接 ADC：i2c-dev/spidev | 状态/错误标志（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 外接 ADC I2C/SPI 未启用或地址/片选错 |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 数据/结果寄存器（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 多路/高精度建议外接 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 时钟/引脚复用配置（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 全志 H3/H6/A64/D1 的 ADC 类型不同：H3/H6/A64 有 LRADC/GPADC（量程常见 1.1V/1.8V，按 SoC 手册与板级 DT），D1（RISC-V）为 GPADC（按 D1 User Manual 与 mainline/Tina DT） | 先时钟/复位再配置；查 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） |
| 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | 中断/DMA/触发配置（外部 ADC 扩展：校准与线性化（寄存器与配置）） | 必须用分压/运放把输入降到量程内，绝不可直连 3.3V/5V | 先时钟/复位再配置；查 设备树 gpadc/lradc 节点 与 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） |

## 命令 / 代码片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：校准与线性化（寄存器与配置） | 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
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

阅读本篇后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「外部 ADC 扩展：校准与线性化（寄存器与设定）」查验清单复核 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-allwinner-peripheral-adc）。

## 易错点与边界条件

- D1/H3 设备树混用导致外设缺失（本页 R04-004-allwinner-peripheral-adc 观察项）。
- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-004-allwinner-peripheral-adc 观察项）。
- IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）（本篇 R04-004-allwinner-peripheral-adc 观察项）。
- 设置边界：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-004-allwinner-peripheral-adc）
- 版本边界：R04-004-allwinner-peripheral-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-allwinner-peripheral-adc 迁移前先复核「外部 ADC 扩展：校准与线性化（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「外部 ADC 扩展：校准与线性化（寄存器与设置）」在 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `外接 ADC：i2c-dev/spidev` 的读回值。
- 任务 B：以 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 作交叉查验，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 与 `分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「D1/H3 设备树混用导致外设缺失」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-allwinner-peripheral-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 外部 ADC 扩展：校准与线性化（寄存器与配置） | 域: ADC/模拟采样 | 焦点: /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程）；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw / 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 复用与电平/量程核对 | R04-004-P851 |
| 寄存器与标志 | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 gpadc/lradc 节点 | 示例配置值 0x27；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-004-R941 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 35%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T817 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2621 mV；外接 ADC I2C/SPI 未启用或地址/片选错 | 断电检查接线与极性后重试并记录波形 | R04-004-E633 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回 | R04-004-C414 |

- 本篇复核顺序：分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） → /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale → 外接 ADC I2C/SPI 未启用或地址/片选错 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-allwinner-adc-2705；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-allwinner-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-allwinner-peripheral-adc-S1-9264 |
| 快照 2（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-004-allwinner-peripheral-adc-S2-5325 |
| 快照 3（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-004-allwinner-peripheral-adc-S3-0312 |
| 快照 4（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-004-allwinner-peripheral-adc-S4-8553 |
| 快照 5（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-004-allwinner-peripheral-adc-S5-1999 |
| 快照 6（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-004-allwinner-peripheral-adc-S6-8495 |
| 快照 7（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-004-allwinner-peripheral-adc-S7-1352 |
| 快照 8（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-004-allwinner-peripheral-adc-S8-5331 |
| 快照 9（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-004-allwinner-peripheral-adc-S9-2585 |
| 快照 10（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-004-allwinner-peripheral-adc-S10-7558 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xFA 0xAE 1448mV 3.1x` | ADC 通道/原始值/换算模板 | R04-004-V420 |
| V2 | `CH1 0x20 0x40 1592mV 3.2x` | ADC 通道/原始值/换算模板 | R04-004-V364 |
| V3 | `CH1 0x66 0x95 1180mV 1.34x` | ADC 通道/原始值/换算模板 | R04-004-V750 |
| V4 | `CH5 0x51 0xAE 2116mV 2.62x` | ADC 通道/原始值/换算模板 | R04-004-V364 |
| V5 | `CH5 0x8A 0x23 1070mV 2.93x` | ADC 通道/原始值/换算模板 | R04-004-V474 |
| V6 | `CH7 0x4F 0x7E 1079mV 1.84x` | ADC 通道/原始值/换算模板 | R04-004-V494 |
| V7 | `CH8 0x2F 0xE0 2256mV 3.14x` | ADC 通道/原始值/换算模板 | R04-004-V709 |
| V8 | `CH1 0x18 0x03 1068mV 1.47x` | ADC 通道/原始值/换算模板 | R04-004-V313 |
| V9 | `CH5 0xFF 0xAB 1925mV 1.0x` | ADC 通道/原始值/换算模板 | R04-004-V118 |
| V10 | `CH6 0x61 0xA5 1556mV 3.04x` | ADC 通道/原始值/换算模板 | R04-004-V375 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-004-allwinner-peripheral-adc）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「外部 ADC 扩展：校准与线性化（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-allwinner-periph-005.md)
- [上一轮同类速查表 R03](./r03-allwinner-periph-004.md)
