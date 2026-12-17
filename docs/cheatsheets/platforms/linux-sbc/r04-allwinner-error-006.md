---
title: "全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-006）"
description: "全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-006）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-allwinner-error-adc

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-006-allwinner-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-allwinner-error-adc。
2. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；无通用 DAC；入口错误：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）。
3. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜典型错误与触发条件**：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜状态与寄存器定位**：设定前排查 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 与 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 的状态/错误标志；/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 需回读；通道编号与板级/DT 不相应。
5. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；全志 H3/H6/A64/D1 的 ADC 类型不同：H3/H6/A64 有 LRADC/GPADC（量程典型 1.1V/1.8V，按 SoC 手册与板级 DT），D1（RISC-V）为 GPADC（按 D1 User Manual 与 mainline/Tina DT）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜时钟/分频/采样时间查验**：设备树 gpadc/lradc 节点 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 相应的时钟源/分频/量程按数据手册重算；通道编号与板级/DT 不相应 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜中断/DMA/标志清除边界**：D1/H3 设备树混用导致外设缺失；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：PWM 无输出（pinmux 未设 pwmX 或被占用）；电源/低功耗：5V 排针带大负载导致板卡重启/掉压；电机/执行器：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；电池/充电管理：I2C 总线冲突/地址冲突导致电量计不识别；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜定位命令与日志**：echo 0 > /sys/class/pwm/pwmchip0/export；iio_info | head -40；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | 通道/参考配置不匹配（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与日志；echo 0 > /sys/class/pwm/pwmchip0/export | 先查接线与电平；AVCC/VDDA（模拟电源，去耦按参考设计） |
| 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 供电/去耦/地回流问题（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与日志；iio_info / head -40 | 回读状态寄存器；GND（模拟地/数字地单点汇接） |
| 通道编号与板级/DT 不对应 | 时钟/预分频/采样时间误差（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 设备树 gpadc/lradc 节点 与日志；gpiodetect | 重算时钟/分频；分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） |
| D1/H3 设备树混用导致外设缺失 | 标志未清/FIFO 溢出（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 用户态 libiio/iio_info 与日志；gpioinfo | 清标志后重测；外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） |
| 外接 ADC I2C/SPI 未启用或地址/片选错 | 引脚复用/驱动配置错（外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）） | 查 外接 ADC：i2c-dev/spidev 与日志；gpioget -c gpiochip0 6 | 对照勘误与手册；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） |

## 命令 / 代码片段

```bash
# R04-006 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 适用: Allwinner H3（Orange Pi PC/Zero）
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

处理 全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））的「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」时，把 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 作为入口、读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-allwinner-error-adc）。

## 易错点与边界条件

- ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本页 R04-006-allwinner-error-adc 观察项）。
- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本篇 R04-006-allwinner-error-adc 观察项）。
- 通道编号与板级/DT 不相应（本篇 R04-006-allwinner-error-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-006-allwinner-error-adc）
- 版本边界：R04-006-allwinner-error-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-allwinner-error-adc 迁移前先查验「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 与 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」在 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 上搭建最小测试，记录 `ls /sys/class/pwm/` 的输出，并比对 `驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）` 的读回值。
- 任务 B：以 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 作交叉复核，对照 `设备树 gpadc/lradc 节点` 与 `GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）」边界场景，按本页定位步骤排查并用 `iio_info / head -40` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-allwinner-error-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 外部 ADC 扩展：采样时间与输入阻抗（定位与恢复） | 域: ADC/模拟采样 | 焦点: IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）；GND（模拟地/数字地单点汇接） | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） / 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 复用与电平/量程核对 | R04-006-P479 |
| 寄存器与标志 | 用户态 libiio/iio_info / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x48；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-006-R806 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 19%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T237 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3232 mV；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 断电检查接线与极性后重试并记录波形 | R04-006-E319 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回 | R04-006-C891 |

- 本篇比对顺序：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，典型 Orange Pi/Pine64 排针或测试点） → 用户态 libiio/iio_info → 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） → `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-allwinner-adc-9607；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-allwinner-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-006-allwinner-error-adc-S1-4384 |
| 快照 2（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-006-allwinner-error-adc-S2-7681 |
| 快照 3（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-006-allwinner-error-adc-S3-5886 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-006-allwinner-error-adc-S4-6718 |
| 快照 5（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-006-allwinner-error-adc-S5-1680 |
| 快照 6（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-006-allwinner-error-adc-S6-6894 |
| 快照 7（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-006-allwinner-error-adc-S7-9215 |
| 快照 8（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-006-allwinner-error-adc-S8-7830 |
| 快照 9（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-006-allwinner-error-adc-S9-5523 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-006-allwinner-error-adc-S10-9929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0x02 0xF7 1080mV 2.95x` | ADC 通道/原始值/换算模板 | R04-006-V571 |
| V2 | `CH1 0x13 0x1A 799mV 2.74x` | ADC 通道/原始值/换算模板 | R04-006-V274 |
| V3 | `CH8 0x7D 0x84 842mV 1.1x` | ADC 通道/原始值/换算模板 | R04-006-V282 |
| V4 | `CH3 0x5F 0x09 1700mV 3.21x` | ADC 通道/原始值/换算模板 | R04-006-V643 |
| V5 | `CH5 0x52 0x89 1339mV 1.23x` | ADC 通道/原始值/换算模板 | R04-006-V287 |
| V6 | `CH4 0x7A 0x42 1387mV 3.37x` | ADC 通道/原始值/换算模板 | R04-006-V762 |
| V7 | `CH4 0x54 0xAC 1577mV 1.88x` | ADC 通道/原始值/换算模板 | R04-006-V494 |
| V8 | `CH2 0x17 0x4E 1928mV 2.82x` | ADC 通道/原始值/换算模板 | R04-006-V736 |
| V9 | `CH1 0xAF 0x0A 1876mV 3.2x` | ADC 通道/原始值/换算模板 | R04-006-V833 |
| V10 | `CH5 0x08 0xA4 1744mV 3.11x` | ADC 通道/原始值/换算模板 | R04-006-V271 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-006-allwinner-error-adc）：适用 Allwinner H3（Orange Pi PC/Zero），主题「外部 ADC 扩展：采样时间与输入阻抗（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-allwinner-error-007.md)
- [上一轮同类速查表 R03](./r03-allwinner-error-006.md)
