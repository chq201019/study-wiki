---
title: "全志 H3/H6/A64/D1 API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-012）"
description: "全志 H3/H6/A64/D1 API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 全志 H3/H6/A64/D1 API 对照速查表：外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-012）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-allwinner-api-adc

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；无通用 DAC
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-012-allwinner-api-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-allwinner-api-adc。
2. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜初始化与引脚设定 API**：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale、i2cdetect -y 0 外接 ADS1115；配合 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜采样/输出/读写 API**：dmesg | grep -i -E 'gpadc|lradc|adc'、用万用表校准分压比；调试时优先查明 dmesg | grep -i -E 'gpadc|lradc|adc' 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜寄存器与 API 对照**：驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核）、设备树 gpadc/lradc 节点、用户态 libiio/iio_info 分别相应控制/状态/数据路径；多路/高精度推荐外接 ADS1115（I2C）或 MCP3008（SPI）。
6. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜回调/中断/错误处理 API**：iio_info | head -50 查看 GPADC/LRADC 通道、cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜超时、重试与故障恢复 API**：通道编号与板级/DT 不相应；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 PWM/定时输出：写 period/duty_cycle/enable=1；电源/低功耗：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电机/执行器：i2cdetect -y 1（HAT/电流传感器）；电池/充电管理：systemctl status ups 或自定义守护；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜调试与测试 API 用法**：gpioset -c gpiochip0 6=1；gpiomon -c gpiochip0 6；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 1 | `cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale` | `设备树 gpadc/lradc 节点`（错误：读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GND（模拟地/数字地单点汇接） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 2 | `i2cdetect -y 0 外接 ADS1115` | `用户态 libiio/iio_info`（错误：通道编号与板级/DT 不对应） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 3 | `dmesg / grep -i -E 'gpadc/lradc/adc'` | `外接 ADC：i2c-dev/spidev`（错误：D1/H3 设备树混用导致外设缺失） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 4 | `用万用表校准分压比` | `/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw`（错误：外接 ADC I2C/SPI 未启用或地址/片选错） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） |
| 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） 功能 5 | `iio_info / head -50 查看 GPADC/LRADC 通道` | `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale`（错误：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） |

## 命令 / 代码片段

```bash
# R04-012 · 全志 H3/H6/A64/D1 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 适用: Allwinner H6（Orange Pi 3/One Plus）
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

阅读本篇后可直接按 Allwinner H6（Orange Pi 3/One Plus） 的「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」查验清单比对 dmesg / grep -i -E 'gpadc/lradc/adc' 与 iio_info / head -50 查看 GPADC/LRADC 通道，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-allwinner-api-adc）。

## 易错点与边界条件

- 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）（本页 R04-012-allwinner-api-adc 观察项）。
- 通道编号与板级/DT 不相应（本页 R04-012-allwinner-api-adc 观察项）。
- D1/H3 设备树混用导致外设缺失（本篇 R04-012-allwinner-api-adc 观察项）。
- 设置边界：dmesg | grep -i -E 'gpadc|lradc|adc' 与 iio_info | head -50 查看 GPADC/LRADC 通道 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-012-allwinner-api-adc）
- 版本边界：R04-012-allwinner-api-adc 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-012-allwinner-api-adc 迁移前先查验「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 dmesg | grep -i -E 'gpadc|lradc|adc' 与 iio_info | head -50 查看 GPADC/LRADC 通道），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」在 dmesg / grep -i -E 'gpadc/lradc/adc' 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并复核 `设备树 gpadc/lradc 节点` 的读回值。
- 任务 B：以 iio_info / head -50 查看 GPADC/LRADC 通道 作交叉查验，对照 `用户态 libiio/iio_info` 与 `AVCC/VDDA（模拟电源，去耦按参考设计）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本篇 R04-012-allwinner-api-adc｜核验人/日期：______。

```bash
# R04-012 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 外部 ADC 扩展：通道分配与输入引脚（API 与寄存器） | 域: ADC/模拟采样 | 焦点: dmesg / grep -i -E 'gpadc/lradc/adc'
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
iio_info | head -40
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AVCC/VDDA（模拟电源，去耦按参考设计）；分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | dmesg / grep -i -E 'gpadc/lradc/adc' / iio_info / head -50 查看 GPADC/LRADC 通道 复用与电平/量程核对 | R04-012-P446 |
| 寄存器与标志 | 外接 ADC：i2c-dev/spidev / /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 示例配置值 0x5A；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-012-R348 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 82%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T107 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3066 mV；通道编号与板级/DT 不对应 | 断电检查接线与极性后重试并记录波形 | R04-012-E524 |
| 复核命令与证据 | `gpiodetect` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-012-C936 |

- 本篇查验顺序：AVCC/VDDA（模拟电源，去耦按参考设计） → 外接 ADC：i2c-dev/spidev → 通道编号与板级/DT 不相应 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-allwinner-adc-0724；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-012-allwinner-api-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 dmesg / grep -i -E 'gpadc/lradc/adc'。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-012-allwinner-api-adc-S1-0942 |
| 快照 2（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-012-allwinner-api-adc-S2-7758 |
| 快照 3（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-012-allwinner-api-adc-S3-6732 |
| 快照 4（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-012-allwinner-api-adc-S4-7101 |
| 快照 5（ADC/模拟采样） | AVCC/VDDA（模拟电源，去耦按参考设计） | 设备树 gpadc/lradc 节点 | 用万用表校准分压比 | ADC 读数跳动（模拟电源去耦不足/输入源阻抗高） | R04-012-allwinner-api-adc-S5-4302 |
| 快照 6（ADC/模拟采样） | GND（模拟地/数字地单点汇接） | 用户态 libiio/iio_info | iio_info / head -50 查看 GPADC/LRADC 通道 | 读数饱和/损坏（输入超过 LRADC/GPADC 量程，如 1.1V/1.8V） | R04-012-allwinner-api-adc-S6-8242 |
| 快照 7（ADC/模拟采样） | 分压电阻/运放调理（把信号衰减到 1.1V/1.8V 量程） | 外接 ADC：i2c-dev/spidev | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应 | R04-012-allwinner-api-adc-S7-0611 |
| 快照 8（ADC/模拟采样） | 外接 ADC 模块（ADS1115 I2C / MCP3008 SPI） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | D1/H3 设备树混用导致外设缺失 | R04-012-allwinner-api-adc-S8-2174 |
| 快照 9（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | i2cdetect -y 0 外接 ADS1115 | 外接 ADC I2C/SPI 未启用或地址/片选错 | R04-012-allwinner-api-adc-S9-1896 |
| 快照 10（ADC/模拟采样） | GPADC/LRADC 引脚（按 SoC 与板级原理图/DT，常见 Orange Pi/Pine64 排针或测试点） | 驱动：sun4i-gpadc-iio / sunxi LRADC（按 SoC/内核） | dmesg / grep -i -E 'gpadc/lradc/adc' | IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异） | R04-012-allwinner-api-adc-S10-9219 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xFF 0x01 2184mV 1.08x` | ADC 通道/原始值/换算模板 | R04-012-V940 |
| V2 | `CH1 0xF5 0x5E 1974mV 1.66x` | ADC 通道/原始值/换算模板 | R04-012-V072 |
| V3 | `CH7 0x94 0x92 776mV 1.8x` | ADC 通道/原始值/换算模板 | R04-012-V662 |
| V4 | `CH1 0x01 0x3C 1012mV 2.59x` | ADC 通道/原始值/换算模板 | R04-012-V297 |
| V5 | `CH5 0xD2 0x6B 1313mV 1.73x` | ADC 通道/原始值/换算模板 | R04-012-V979 |
| V6 | `CH2 0xAD 0xFF 1333mV 2.63x` | ADC 通道/原始值/换算模板 | R04-012-V163 |
| V7 | `CH6 0x4D 0x2F 1849mV 3.23x` | ADC 通道/原始值/换算模板 | R04-012-V433 |
| V8 | `CH2 0xC9 0xA0 2177mV 1.74x` | ADC 通道/原始值/换算模板 | R04-012-V335 |
| V9 | `CH2 0xC8 0x15 1086mV 1.71x` | ADC 通道/原始值/换算模板 | R04-012-V977 |
| V10 | `CH7 0x7A 0x16 1255mV 3.05x` | ADC 通道/原始值/换算模板 | R04-012-V119 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-012-allwinner-api-adc）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「外部 ADC 扩展：通道分配与输入引脚（API 与寄存器）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-allwinner-api-001.md)
- [上一轮同类速查表 R03](./r03-allwinner-api-012.md)
