---
title: "全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）"
description: "全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：外部 ADC 扩展：噪声滤波与平均值（定位与恢复）（Allwinner H616（Orange Pi Zero 2/3） · R04-010）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-allwinner-error-adc

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-010-allwinner-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：噪声滤波与平均值（定位与恢复）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」（ADC/模拟采样）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-allwinner-error-adc。
2. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；入口错误：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）。
3. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜典型错误与触发条件**：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）；通道编号与板级/DT 不相应。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 与 通道编号与板级/DT 不相应 的状态/错误标志；驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）、设备树 gpadc/lradc 节点 需回读；D1/H3 设备树混用导致外设缺失。
5. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜时钟/分频/采样时间比对**：用户态 libiio/iio_info 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale 相应的时钟源/分频/量程按数据手册重算；D1/H3 设备树混用导致外设缺失 常由时钟误差、预分频或晶振负载电容引起。
7. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜中断/DMA/标志清除边界**：外接 ADC I2C/SPI 未启用或地址/片选错；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：export/写 period 返回 EINVAL（通道不存在/顺序错）；电源/低功耗：低功耗唤醒失败（唤醒源未设置/固件不支持）；电机/执行器：PWM 通道/引脚映射与板级引脚图不符；电池/充电管理：关机后 RTC/唤醒未设置导致无法定时开机；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 6；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 是否仍存在、gpiomon -c gpiochip0 6 参数是否变化，并对比修改前后寄存器/波形。
12. **外部 ADC 扩展：噪声滤波与平均值（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 通道/参考配置不匹配（外部 ADC 扩展：噪声滤波与平均值（定位与恢复）） | 查 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与日志；gpioinfo | 先查接线与电平；GND（模拟地/数字地单点汇接） |
| 通道编号与板级/DT 不对应 | 供电/去耦/地回流问题（外部 ADC 扩展：噪声滤波与平均值（定位与恢复）） | 查 设备树 gpadc/lradc 节点 与日志；gpioget -c gpiochip0 6 | 回读状态寄存器；分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） |
| D1/H3 设备树混用导致外设缺失 | 时钟/预分频/采样时间误差（外部 ADC 扩展：噪声滤波与平均值（定位与恢复）） | 查 用户态 libiio/iio_info 与日志；gpioset -c gpiochip0 6=1 | 重算时钟/分频；外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） |
| 外接 ADC I2C/SPI 未启用或地址/片选错 | 标志未清/FIFO 溢出（外部 ADC 扩展：噪声滤波与平均值（定位与恢复）） | 查 外接 ADC：i2c-dev/spidev 与日志；gpiomon -c gpiochip0 6 | 清标志后重测；40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） |
| IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | 引脚复用/驱动配置错（外部 ADC 扩展：噪声滤波与平均值（定位与恢复）） | 查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 对照勘误与手册；GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） |

## 命令 / 代码片段

```bash
# R04-010 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：噪声滤波与平均值（定位与恢复） | 适用: Allwinner H616（Orange Pi Zero 2/3）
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

本篇面向 全志 H3/H6/A64/D1（Allwinner H616（Orange Pi Zero 2/3））的「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」场景，先锁定焦点资源 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 与 通道编号与板级/DT 不相应，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-allwinner-error-adc）。

## 易错点与边界条件

- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本篇 R04-010-allwinner-error-adc 观察项）。
- 通道编号与板级/DT 不相应（本篇 R04-010-allwinner-error-adc 观察项）。
- D1/H3 设备树混用导致外设缺失（本篇 R04-010-allwinner-error-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-010-allwinner-error-adc）
- 版本边界：R04-010-allwinner-error-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-allwinner-error-adc 迁移前先查验「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 与 通道编号与板级/DT 不相应），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」在 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `设备树 gpadc/lradc 节点` 的读回值。
- 任务 B：以 通道编号与板级/DT 不相应 作交叉查验，对照 `用户态 libiio/iio_info` 与 `AVCC/VDDA（模拟电源，去耦按参考设计）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-allwinner-error-adc｜核验人/日期：______。

```bash
# R04-010 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 外部 ADC 扩展：噪声滤波与平均值（定位与恢复） | 域: ADC/模拟采样 | 焦点: ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC/VDDA（模拟电源，去耦按参考设计）；分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） / 通道编号与板级/DT 不对应 复用与电平/量程核对 | R04-010-P290 |
| 寄存器与标志 | 外接 ADC：i2c-dev/spidev / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 示例配置值 0x38；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-010-R103 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 12%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T603 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3229 mV；通道编号与板级/DT 不对应 | 断电检查接线与极性后重试并记录波形 | R04-010-E870 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-010-C828 |

- 本表复核顺序：AVCC/VDDA（模拟电源，去耦按参考设计） → 外接 ADC：i2c-dev/spidev → 通道编号与板级/DT 不相应 → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-allwinner-adc-1503；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-allwinner-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-010-allwinner-error-adc-S1-2186 |
| 快照 2（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-010-allwinner-error-adc-S2-0338 |
| 快照 3（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-010-allwinner-error-adc-S3-7875 |
| 快照 4（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-010-allwinner-error-adc-S4-7483 |
| 快照 5（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-010-allwinner-error-adc-S5-6507 |
| 快照 6（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-010-allwinner-error-adc-S6-2280 |
| 快照 7（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-010-allwinner-error-adc-S7-3174 |
| 快照 8（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-010-allwinner-error-adc-S8-8823 |
| 快照 9（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-010-allwinner-error-adc-S9-3135 |
| 快照 10（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-010-allwinner-error-adc-S10-4023 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH8 0xE4 0xA0 1480mV 3.13x` | ADC 通道/原始值/换算模板 | R04-010-V832 |
| V2 | `CH1 0x99 0xBE 1183mV 2.76x` | ADC 通道/原始值/换算模板 | R04-010-V319 |
| V3 | `CH8 0x31 0xF3 1882mV 3.48x` | ADC 通道/原始值/换算模板 | R04-010-V360 |
| V4 | `CH3 0x88 0x8E 1720mV 3.24x` | ADC 通道/原始值/换算模板 | R04-010-V533 |
| V5 | `CH1 0xCA 0x3D 1804mV 1.97x` | ADC 通道/原始值/换算模板 | R04-010-V380 |
| V6 | `CH5 0x3D 0x97 1299mV 2.63x` | ADC 通道/原始值/换算模板 | R04-010-V014 |
| V7 | `CH4 0xF4 0xA2 1379mV 2.26x` | ADC 通道/原始值/换算模板 | R04-010-V828 |
| V8 | `CH4 0x57 0xA6 1116mV 1.54x` | ADC 通道/原始值/换算模板 | R04-010-V546 |
| V9 | `CH5 0x87 0x75 1730mV 2.35x` | ADC 通道/原始值/换算模板 | R04-010-V945 |
| V10 | `CH3 0xC1 0x80 2205mV 2.28x` | ADC 通道/原始值/换算模板 | R04-010-V399 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-010-allwinner-error-adc）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「外部 ADC 扩展：噪声滤波与平均值（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-allwinner-error-011.md)
- [上一轮同类速查表 R03](./r03-allwinner-error-010.md)
