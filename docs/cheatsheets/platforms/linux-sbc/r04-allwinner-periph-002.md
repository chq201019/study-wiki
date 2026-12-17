---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：分压采样与量程换算（寄存器与配置）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-allwinner-peripheral-adc

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-002-allwinner-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：分压采样与量程换算（寄存器与设定）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-allwinner-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无通用 DAC；本篇聚焦「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜控制与命令寄存器**：外接 ADC：i2c-dev/spidev、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；设置前复核 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 的启停位、模式位与时钟使能；通过 IIO 获取 in_voltageN_raw/scale 并用万用表校准。
4. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜状态与错误标志**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）；外接 ADC I2C/SPI 未启用或地址/片选错；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大；3.3V/5V/GND 排针引脚 与 板载 LED/按键（gpio-leds/gpio-keys） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜中断/DMA/触发器设定**：设备树 gpadc/lradc 节点、用户态 libiio/iio_info 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；用万用表校准分压比 与 iio_info | head -50 查看 GPADC/LRADC 通道 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：示波器/逻辑分析仪测输出；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电机/执行器：/dev/gpiochip0（libgpiod）；电池/充电管理：/sys/class/power_supply/*/status；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 设备树 gpadc/lradc 节点 校验写入生效。
9. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜寄存器读回与排错**：用调试器或 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 读回关键寄存器；IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） 是「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」高发异常；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：分压采样与量程换算（寄存器与设定）｜中断优先级与并发保护**：ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 外接 ADC：i2c-dev/spidev 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：分压采样与量程换算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 外接 ADC：i2c-dev/spidev | 控制/使能寄存器（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 必须用分压/运放把输入降到量程内，绝不可直连 3.3V/5V | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 外接 ADC I2C/SPI 未启用或地址/片选错 |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 状态/错误标志（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 通过 IIO 读取 in_voltageN_raw/scale 并用万用表校准 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 数据/结果寄存器（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大 | 先时钟/复位再配置；查 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） |
| 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | 时钟/引脚复用配置（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 多路/高精度建议外接 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 设备树 gpadc/lradc 节点 与 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） |
| 设备树 gpadc/lradc 节点 | 中断/DMA/触发配置（外部 ADC 扩展：分压采样与量程换算（寄存器与配置）） | 全志 H3/H6/A64/D1 的 ADC 类型不同：H3/H6/A64 有 LRADC/GPADC（量程常见 1.1V/1.8V，按 SoC 手册与板级 DT），D1（RISC-V）为 GPADC（按 D1 User Manual 与 mainline/Tina DT） | 先时钟/复位再配置；查 用户态 libiio/iio_info 与 通道编号与板级/DT 不对应 |

## 命令 / 代码片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 适用: Allwinner H6（Orange Pi 3/One Plus）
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

处理 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「外部 ADC 扩展：分压采样与量程换算（寄存器与设置）」时，把 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 作为入口、设备树 gpadc/lradc 节点 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-allwinner-peripheral-adc）。

## 易错点与边界条件

- 外接 ADC I2C/SPI 未启用或地址/片选错（本篇 R04-002-allwinner-peripheral-adc 观察项）。
- IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）（本篇 R04-002-allwinner-peripheral-adc 观察项）。
- ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本篇 R04-002-allwinner-peripheral-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-002-allwinner-peripheral-adc）
- 版本边界：R04-002-allwinner-peripheral-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-002-allwinner-peripheral-adc 迁移前先比对「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 设备树 gpadc/lradc 节点），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「外部 ADC 扩展：分压采样与量程换算（寄存器与设定）」在 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并比对 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw` 的读回值。
- 任务 B：以 设备树 gpadc/lradc 节点 作交叉排查，对照 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 与 `外接 ADC 模块（ADS1115 I2C / MCP3008 SPI）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「外接 ADC I2C/SPI 未启用或地址/片选错」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-allwinner-peripheral-adc｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 外部 ADC 扩展：分压采样与量程换算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale
iio_info | head -40
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI）；GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale / 设备树 gpadc/lradc 节点 复用与电平/量程核对 | R04-002-P533 |
| 寄存器与标志 | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） / 用户态 libiio/iio_info | 示例配置值 0x53；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-002-R897 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 45%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T719 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2630 mV；IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | 断电检查接线与极性后重试并记录波形 | R04-002-E168 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-002-C960 |

- 本表查验顺序：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） → 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） → IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-allwinner-adc-3912；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-allwinner-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-002-allwinner-peripheral-adc-S1-6196 |
| 快照 2（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-002-allwinner-peripheral-adc-S2-3919 |
| 快照 3（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-allwinner-peripheral-adc-S3-4777 |
| 快照 4（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-002-allwinner-peripheral-adc-S4-2805 |
| 快照 5（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-002-allwinner-peripheral-adc-S5-5464 |
| 快照 6（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-002-allwinner-peripheral-adc-S6-8910 |
| 快照 7（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-002-allwinner-peripheral-adc-S7-4714 |
| 快照 8（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-002-allwinner-peripheral-adc-S8-1635 |
| 快照 9（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-002-allwinner-peripheral-adc-S9-2813 |
| 快照 10（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-002-allwinner-peripheral-adc-S10-8066 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0x51 0xFF 1596mV 3.19x` | ADC 通道/原始值/换算模板 | R04-002-V881 |
| V2 | `CH5 0x97 0x5A 2001mV 2.46x` | ADC 通道/原始值/换算模板 | R04-002-V463 |
| V3 | `CH2 0xE2 0x39 1212mV 3.17x` | ADC 通道/原始值/换算模板 | R04-002-V247 |
| V4 | `CH5 0xFE 0x10 1287mV 2.9x` | ADC 通道/原始值/换算模板 | R04-002-V435 |
| V5 | `CH8 0x17 0xB6 1172mV 2.96x` | ADC 通道/原始值/换算模板 | R04-002-V493 |
| V6 | `CH5 0x9B 0x53 2098mV 3.22x` | ADC 通道/原始值/换算模板 | R04-002-V285 |
| V7 | `CH3 0x13 0xCC 1088mV 1.97x` | ADC 通道/原始值/换算模板 | R04-002-V190 |
| V8 | `CH1 0x7D 0x58 2125mV 1.66x` | ADC 通道/原始值/换算模板 | R04-002-V439 |
| V9 | `CH6 0xE7 0xC7 1602mV 1.09x` | ADC 通道/原始值/换算模板 | R04-002-V672 |
| V10 | `CH3 0x71 0x1B 931mV 2.44x` | ADC 通道/原始值/换算模板 | R04-002-V661 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-002-allwinner-peripheral-adc）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「外部 ADC 扩展：分压采样与量程换算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-allwinner-periph-003.md)
- [上一轮同类速查表 R03](./r03-allwinner-periph-002.md)
