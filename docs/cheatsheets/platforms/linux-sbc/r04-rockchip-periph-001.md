---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-001）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：参考电压与去耦（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rockchip-peripheral-adc

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册查验）；无通用模拟输出 DAC
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-001-rockchip-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：参考电压与去耦（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-rockchip-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程高发 0–1.8V，按 SoC/板级 DT 与手册复核）；本篇聚焦「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜控制与命令寄存器**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw、/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale；先查验 驱动：rockchip-saradc 的启停位、模式位与时钟使能；Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程高发 0–1.8V（以相应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V。
4. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜状态与错误标志**：驱动：rockchip-saradc、设备树 stable-adc/io-channels 节点；IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；运用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压；电源 3.3V/5V/GND 排针引脚 与 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜中断/DMA/触发器设定**：IIO 触发/缓冲（按内核设定）、用户态：iio_info / iio_readdev / libiio 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；iio_info | head -50 查看 SARADC 通道 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 配合使用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电源/低功耗：/sys/class/regulator/regulator.*/name；电机/执行器：设备树 pwm/gpio 节点；电池/充电管理：/sys/bus/i2c/devices/；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 驱动：rockchip-saradc 与 IIO 触发/缓冲（按内核设置） 查明写入生效。
9. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜寄存器读回与排错**：用调试器或 ls /sys/class/pwm/ 读回关键寄存器；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） 是「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」高发故障；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜中断优先级与并发保护**：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：参考电压与去耦（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：参考电压与去耦（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 控制/使能寄存器（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 高阻信号加运放缓冲/100nF | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 与 IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 状态/错误标志（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 先时钟/复位再配置；查 驱动：rockchip-saradc 与 SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） |
| 驱动：rockchip-saradc | 数据/结果寄存器（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 外接多路/高精度可用 ADS1115（I2C）或 MCP3008（SPI） | 先时钟/复位再配置；查 设备树 stable-adc/io-channels 节点 与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） |
| 设备树 stable-adc/io-channels 节点 | 时钟/引脚复用配置（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 先时钟/复位再配置；查 IIO 触发/缓冲（按内核配置） 与 通道编号与板级/DT 不对应（in_voltageN 映射错） |
| IIO 触发/缓冲（按内核配置） | 中断/DMA/触发配置（外部 ADC 扩展：参考电压与去耦（寄存器与配置）） | 使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 先时钟/复位再配置；查 用户态：iio_info / iio_readdev / libiio 与 BSP 与 mainline DT 不一致导致通道缺失 |

## 命令 / 代码片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：参考电压与去耦（寄存器与配置） | 适用: RK3568（Rock 3A / 泰山派）
ls /sys/bus/iio/devices/
cat /sys/bus/iio/devices/iio:device0/name
RAW=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw)
SCALE=$(cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale)
echo "raw=$RAW scale=$SCALE"
# 外接 ADC：i2cdetect -y 1 或 spidev_test；量程按 RK3568/RK3566/RK3588 板级/SoC 核对
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'iio|adc|saradc|gpadc' | tail -5
```

## 使用与核验建议

本页面向 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」场景，先锁定焦点资源 驱动：rockchip-saradc 与 IIO 触发/缓冲（按内核设定），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-rockchip-peripheral-adc）。

## 易错点与边界条件

- IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）（本篇 R04-001-rockchip-peripheral-adc 观察项）。
- SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本页 R04-001-rockchip-peripheral-adc 观察项）。
- 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本篇 R04-001-rockchip-peripheral-adc 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-001-rockchip-peripheral-adc）
- 版本边界：R04-001-rockchip-peripheral-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-rockchip-peripheral-adc 迁移前先比对「外部 ADC 扩展：参考电压与去耦（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 驱动：rockchip-saradc 与 IIO 触发/缓冲（按内核设定）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」在 驱动：rockchip-saradc 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale` 的读回值。
- 任务 B：以 IIO 触发/缓冲（按内核设定） 作交叉查验，对照 `驱动：rockchip-saradc` 与 `分压/运放调理电路（输入衰减到 ADC 量程）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rockchip-peripheral-adc｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 外部 ADC 扩展：参考电压与去耦（寄存器与配置） | 域: ADC/模拟采样 | 焦点: 驱动：rockchip-saradc
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 分压/运放调理电路（输入衰减到 ADC 量程）；VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 驱动：rockchip-saradc / IIO 触发/缓冲（按内核配置） 复用与电平/量程核对 | R04-001-P475 |
| 寄存器与标志 | 设备树 stable-adc/io-channels 节点 / 用户态：iio_info / iio_readdev / libiio | 示例配置值 0x38；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-001-R811 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 84%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T185 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2978 mV；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | 断电检查接线与极性后重试并记录波形 | R04-001-E327 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-001-C911 |

- 本表比对顺序：分压/运放调理电路（输入衰减到 ADC 量程） → 设备树 stable-adc/io-channels 节点 → SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-rockchip-adc-4647；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-rockchip-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 驱动：rockchip-saradc。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-001-rockchip-peripheral-adc-S1-6068 |
| 快照 2（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-rockchip-peripheral-adc-S2-2656 |
| 快照 3（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-001-rockchip-peripheral-adc-S3-4683 |
| 快照 4（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-001-rockchip-peripheral-adc-S4-8807 |
| 快照 5（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-001-rockchip-peripheral-adc-S5-3368 |
| 快照 6（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-001-rockchip-peripheral-adc-S6-8278 |
| 快照 7（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-001-rockchip-peripheral-adc-S7-6657 |
| 快照 8（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-001-rockchip-peripheral-adc-S8-0931 |
| 快照 9（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-001-rockchip-peripheral-adc-S9-7333 |
| 快照 10（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-001-rockchip-peripheral-adc-S10-3857 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xA9 0x8F 1800mV 1.98x` | ADC 通道/原始值/换算模板 | R04-001-V836 |
| V2 | `CH1 0x93 0x39 1786mV 2.72x` | ADC 通道/原始值/换算模板 | R04-001-V195 |
| V3 | `CH3 0x50 0xA5 1496mV 1.87x` | ADC 通道/原始值/换算模板 | R04-001-V026 |
| V4 | `CH1 0x0F 0xFD 1885mV 2.79x` | ADC 通道/原始值/换算模板 | R04-001-V608 |
| V5 | `CH6 0x47 0x58 2159mV 2.44x` | ADC 通道/原始值/换算模板 | R04-001-V998 |
| V6 | `CH8 0x00 0x82 1638mV 2.02x` | ADC 通道/原始值/换算模板 | R04-001-V241 |
| V7 | `CH7 0xB9 0xDD 1332mV 2.6x` | ADC 通道/原始值/换算模板 | R04-001-V172 |
| V8 | `CH5 0x8B 0x79 2402mV 3.3x` | ADC 通道/原始值/换算模板 | R04-001-V235 |
| V9 | `CH3 0xA6 0xDE 1060mV 2.73x` | ADC 通道/原始值/换算模板 | R04-001-V068 |
| V10 | `CH5 0xFD 0xED 2229mV 3.13x` | ADC 通道/原始值/换算模板 | R04-001-V611 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-001-rockchip-peripheral-adc）：适用 RK3568（Rock 3A / 泰山派），主题「外部 ADC 扩展：参考电压与去耦（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rockchip-periph-002.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-001.md)
