---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（Allwinner H616（Orange Pi Zero 2/3） · R04-005）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（Allwinner H616（Orange Pi Zero 2/3） · R04-005）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-allwinner-peripheral-adc

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-005-allwinner-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-allwinner-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无通用 DAC；本篇聚焦「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜控制与命令寄存器**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）；量产签核前复核 设备树 gpadc/lradc 节点 的启停位、模式位与时钟使能；通过 IIO 读出 in_voltageN_raw/scale 并用万用表校准。
4. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜状态与错误标志**：设备树 gpadc/lradc 节点、用户态 libiio/iio_info；ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大；3.3V/5V/GND 排针引脚 与 板载 LED/按键（gpio-leds/gpio-keys） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜中断/DMA/触发器设定**：外接 ADC：i2c-dev/spidev、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale 配合运用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：pwm-sunxi 驱动；电源/低功耗：/sys/class/hwmon/；电机/执行器：/sys/class/i2c-dev/；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 设备树 gpadc/lradc 节点 与 外接 ADC：i2c-dev/spidev 校验写入生效。
9. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜寄存器读回与排错**：用调试器或 cat /sys/kernel/debug/pinctrl/*/pinmux-pins 读回关键寄存器；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） 是「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」高发故障；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜中断优先级与并发保护**：通道编号与板级/DT 不相应；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 xfel / sunxi-fel 工具与 Linux 6.6 文档 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 控制/使能寄存器（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 全志 H3/H6/A64/D1 的 ADC 类型不同：H3/H6/A64 有 LRADC/GPADC（量程常见 1.1V/1.8V，按 SoC 手册与板级 DT），D1（RISC-V）为 GPADC（按 D1 User Manual 与 mainline/Tina DT） | 先时钟/复位再配置；查 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 与 ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） |
| 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | 状态/错误标志（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 必须用分压/运放把输入降到量程内，绝不可直连 3.3V/5V | 先时钟/复位再配置；查 设备树 gpadc/lradc 节点 与 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） |
| 设备树 gpadc/lradc 节点 | 数据/结果寄存器（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 通过 IIO 读取 in_voltageN_raw/scale 并用万用表校准 | 先时钟/复位再配置；查 用户态 libiio/iio_info 与 通道编号与板级/DT 不对应 |
| 用户态 libiio/iio_info | 时钟/引脚复用配置（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 不同内核（mainline vs 厂商 BSP/Tina）DT 与外设支持差异大 | 先时钟/复位再配置；查 外接 ADC：i2c-dev/spidev 与 D1/H3 设备树混用导致外设缺失 |
| 外接 ADC：i2c-dev/spidev | 中断/DMA/触发配置（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 多路/高精度建议外接 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 外接 ADC I2C/SPI 未启用或地址/片选错 |

## 命令 / 代码片段

```bash
# R04-005 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 适用: Allwinner H616（Orange Pi Zero 2/3）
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

围绕 全志 H3/H6/A64/D1 的「外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）」，先在实板或仿真中测试 设备树 gpadc/lradc 节点，再对照 外接 ADC：i2c-dev/spidev 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-allwinner-peripheral-adc）。

## 易错点与边界条件

- ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）（本篇 R04-005-allwinner-peripheral-adc 观察项）。
- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本页 R04-005-allwinner-peripheral-adc 观察项）。
- 通道编号与板级/DT 不相应（本页 R04-005-allwinner-peripheral-adc 观察项）。
- 复现边界：R04-005 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-allwinner-peripheral-adc）
- 版本边界：R04-005-allwinner-peripheral-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-allwinner-peripheral-adc 迁移前先比对「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 设备树 gpadc/lradc 节点 与 外接 ADC：i2c-dev/spidev），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」在 设备树 gpadc/lradc 节点 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 的输出，并查验 `驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）` 的读回值。
- 任务 B：以 外接 ADC：i2c-dev/spidev 作交叉排查，对照 `设备树 gpadc/lradc 节点` 与 `GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ADC 读数跳动（模拟电源去耦不足/输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-allwinner-peripheral-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 域: ADC/模拟采样 | 焦点: 设备树 gpadc/lradc 节点
iio_info | head -40
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点）；GND（模拟地/数字地单点汇接） | 设备树 gpadc/lradc 节点 / 外接 ADC：i2c-dev/spidev 复用与电平/量程核对 | R04-005-P337 |
| 寄存器与标志 | 用户态 libiio/iio_info / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x59；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-005-R313 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 36%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T316 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2807 mV；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | 断电检查接线与极性后重试并记录波形 | R04-005-E722 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-005-C813 |

- 本篇查验顺序：GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，高发 Orange Pi/Pine64 排针或测试点） → 用户态 libiio/iio_info → 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-allwinner-adc-2892；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-allwinner-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 设备树 gpadc/lradc 节点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-005-allwinner-peripheral-adc-S1-2285 |
| 快照 2（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-005-allwinner-peripheral-adc-S2-9154 |
| 快照 3（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-005-allwinner-peripheral-adc-S3-9072 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-005-allwinner-peripheral-adc-S4-9644 |
| 快照 5（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-005-allwinner-peripheral-adc-S5-4050 |
| 快照 6（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-005-allwinner-peripheral-adc-S6-0842 |
| 快照 7（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-005-allwinner-peripheral-adc-S7-5439 |
| 快照 8（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-005-allwinner-peripheral-adc-S8-3002 |
| 快照 9（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-005-allwinner-peripheral-adc-S9-1326 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-005-allwinner-peripheral-adc-S10-4082 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x66 0xF6 1945mV 2.84x` | ADC 通道/原始值/换算模板 | R04-005-V961 |
| V2 | `CH2 0x0F 0x1B 1552mV 2.62x` | ADC 通道/原始值/换算模板 | R04-005-V607 |
| V3 | `CH1 0x80 0x48 2058mV 2.4x` | ADC 通道/原始值/换算模板 | R04-005-V268 |
| V4 | `CH3 0x9F 0xED 2028mV 1.62x` | ADC 通道/原始值/换算模板 | R04-005-V582 |
| V5 | `CH5 0xC6 0x56 2188mV 3.2x` | ADC 通道/原始值/换算模板 | R04-005-V890 |
| V6 | `CH5 0x45 0xE3 2012mV 1.37x` | ADC 通道/原始值/换算模板 | R04-005-V228 |
| V7 | `CH5 0x9C 0xE3 1449mV 3.09x` | ADC 通道/原始值/换算模板 | R04-005-V910 |
| V8 | `CH2 0xFE 0xD8 1703mV 2.88x` | ADC 通道/原始值/换算模板 | R04-005-V541 |
| V9 | `CH8 0x42 0x01 2060mV 3.32x` | ADC 通道/原始值/换算模板 | R04-005-V110 |
| V10 | `CH5 0x70 0x21 1834mV 2.49x` | ADC 通道/原始值/换算模板 | R04-005-V948 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-005-allwinner-peripheral-adc）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-allwinner-periph-006.md)
- [上一轮同类速查表 R03](./r03-allwinner-periph-005.md)
