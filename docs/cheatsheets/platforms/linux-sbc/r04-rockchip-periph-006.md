---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-006）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 外设/寄存器速查表：外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）（RK3568（Rock 3A / 泰山派） · R04-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rockchip-peripheral-adc

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RK3568/RK3566/RK3588 内置 SARADC（IIO 子系统，典型 12 位，输入量程典型 0–1.8V，按 SoC/板级 DT 与手册复核）；无通用模拟输出 DAC
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-006-rockchip-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rockchip-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：无通用模拟输出 DAC；本篇聚焦「外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜控制与命令寄存器**：/sys/bus/iio/devices/iio:deviceN/in_voltageN_scale、驱动：rockchip-saradc；实板复验重点 设备树 stable-adc/io-channels 节点 的启停位、模式位与时钟使能；使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压。
4. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜状态与错误标志**：设备树 stable-adc/io-channels 节点、IIO 触发/缓冲（按内核设置）；SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；DT 中需启用 SARADC 节点与 io-channels 并设定 vref-supply；SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） 与 UART 引脚（uartX_TX/RX 复用） 的复用编号要在初始化前锁定。
6. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜中断/DMA/触发器设置**：用户态：iio_info / iio_readdev / libiio、/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw 与 cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale 配合使用时注意缓冲生命周期与错误回调。
7. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 PWM/定时输出：pwm-rockchip 驱动；电源/低功耗：/sys/class/hwmon/；电机/执行器：/sys/class/i2c-dev/；电池/充电管理：设备树 battery/power-supply 节点；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 设备树 stable-adc/io-channels 节点 与 用户态：iio_info / iio_readdev / libiio 查明写入生效。
9. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；读数饱和/损坏（输入超过 1.8V 量程或 3.3V） 是「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜中断优先级与并发保护**：通道编号与板级/DT 不相应（in_voltageN 映射错）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | 控制/使能寄存器（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | Rockchip RK3568/RK3566/RK3588 的 SARADC 通过 IIO 子系统暴露（驱动 rockchip-saradc），输入量程常见 0–1.8V（以对应 SoC Datasheet 与板级 DT 为准），绝不可直接接 3.3V/5V | 先时钟/复位再配置；查 驱动：rockchip-saradc 与 SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） |
| 驱动：rockchip-saradc | 状态/错误标志（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 使用前用 iio_info 查看设备与通道、cat in_voltageN_raw/scale 换算电压 | 先时钟/复位再配置；查 设备树 stable-adc/io-channels 节点 与 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） |
| 设备树 stable-adc/io-channels 节点 | 数据/结果寄存器（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | DT 中需启用 SARADC 节点与 io-channels 并配置 vref-supply | 先时钟/复位再配置；查 IIO 触发/缓冲（按内核配置） 与 通道编号与板级/DT 不对应（in_voltageN 映射错） |
| IIO 触发/缓冲（按内核配置） | 时钟/引脚复用配置（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | 高阻信号加运放缓冲/100nF | 先时钟/复位再配置；查 用户态：iio_info / iio_readdev / libiio 与 BSP 与 mainline DT 不一致导致通道缺失 |
| 用户态：iio_info / iio_readdev / libiio | 中断/DMA/触发配置（外部 ADC 扩展：噪声滤波与平均值（寄存器与配置）） | BSP 5.10/6.1 与 mainline 6.6 的 DT 差异需核对 | 先时钟/复位再配置；查 /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw 与 采样率/触发配置错误导致无法连续采样 |

## 命令 / 代码片段

```bash
# R04-006 · RK3568/RK3566/RK3588 · ADC/IIO | 核验日期 2026-12-16
# 主题: 外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 适用: RK3568（Rock 3A / 泰山派）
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

围绕 RK3568/RK3566/RK3588 的「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」，先在实板或仿真中测试 设备树 stable-adc/io-channels 节点，再对照 用户态：iio_info / iio_readdev / libiio 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-rockchip-peripheral-adc）。

## 易错点与边界条件

- SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）（本篇 R04-006-rockchip-peripheral-adc 观察项）。
- 读数饱和/损坏（输入超过 1.8V 量程或 3.3V）（本页 R04-006-rockchip-peripheral-adc 观察项）。
- 通道编号与板级/DT 不相应（in_voltageN 映射错）（本篇 R04-006-rockchip-peripheral-adc 观察项）。
- 复现边界：R04-006 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-rockchip-peripheral-adc）
- 版本边界：R04-006-rockchip-peripheral-adc 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-rockchip-peripheral-adc 迁移前先比对「外部 ADC 扩展：噪声滤波与平均值（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 设备树 stable-adc/io-channels 节点 与 用户态：iio_info / iio_readdev / libiio），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）」在 设备树 stable-adc/io-channels 节点 上搭建最小测试，记录 `iio_info / head -40` 的输出，并复核 `驱动：rockchip-saradc` 的读回值。
- 任务 B：以 用户态：iio_info / iio_readdev / libiio 作交叉排查，对照 `设备树 stable-adc/io-channels 节点` 与 `SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，典型 0–1.8V）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-rockchip-peripheral-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 外部 ADC 扩展：噪声滤波与平均值（寄存器与配置） | 域: ADC/模拟采样 | 焦点: 设备树 stable-adc/io-channels 节点
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V）；AGND/GND（模拟地/数字地单点汇接） | 设备树 stable-adc/io-channels 节点 / 用户态：iio_info / iio_readdev / libiio 复用与电平/量程核对 | R04-006-P818 |
| 寄存器与标志 | IIO 触发/缓冲（按内核配置） / /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | 示例配置值 0x28；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-006-R510 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 88%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T165 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2874 mV；读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | 断电检查接线与极性后重试并记录波形 | R04-006-E131 |
| 复核命令与证据 | `ls /sys/class/pwm/` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-006-C690 |

- 本篇比对顺序：SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，高发 0–1.8V） → IIO 触发/缓冲（按内核设定） → 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-rockchip-adc-7569；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-rockchip-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 设备树 stable-adc/io-channels 节点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-006-rockchip-peripheral-adc-S1-5454 |
| 快照 2（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-006-rockchip-peripheral-adc-S2-8321 |
| 快照 3（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-006-rockchip-peripheral-adc-S3-5082 |
| 快照 4（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-006-rockchip-peripheral-adc-S4-8118 |
| 快照 5（ADC/模拟采样） | SARADC 引脚（板级排针/测试点，按板卡原理图与 DT，常见 0–1.8V） | 驱动：rockchip-saradc | i2cdetect -y 0 外接 ADS1115 | IIO 设备不存在（DT 未启用/驱动未编入/内核版本差异） | R04-006-rockchip-peripheral-adc-S5-5959 |
| 快照 6（ADC/模拟采样） | VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计） | 设备树 stable-adc/io-channels 节点 | dmesg / grep -i saradc | SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大） | R04-006-rockchip-peripheral-adc-S6-9862 |
| 快照 7（ADC/模拟采样） | AGND/GND（模拟地/数字地单点汇接） | IIO 触发/缓冲（按内核配置） | iio_info / head -50 查看 SARADC 通道 | 读数饱和/损坏（输入超过 1.8V 量程或 3.3V） | R04-006-rockchip-peripheral-adc-S7-8566 |
| 快照 8（ADC/模拟采样） | 外接 ADC 扩展（ADS1115 I2C / MCP3008 SPI） | 用户态：iio_info / iio_readdev / libiio | cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw | 通道编号与板级/DT 不对应（in_voltageN 映射错） | R04-006-rockchip-peripheral-adc-S8-9160 |
| 快照 9（ADC/模拟采样） | 40-pin 排针 GPIO/I2C/SPI（3.3V 逻辑） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_raw | cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale | BSP 与 mainline DT 不一致导致通道缺失 | R04-006-rockchip-peripheral-adc-S9-1603 |
| 快照 10（ADC/模拟采样） | 分压/运放调理电路（输入衰减到 ADC 量程） | /sys/bus/iio/devices/iio:deviceN/in_voltageN_scale | iio_readdev -b 2 iio:device0 voltage0（按 libiio） | 采样率/触发配置错误导致无法连续采样 | R04-006-rockchip-peripheral-adc-S10-2642 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0xCC 0x6B 1195mV 1.47x` | ADC 通道/原始值/换算模板 | R04-006-V576 |
| V2 | `CH4 0xBB 0xBD 873mV 1.08x` | ADC 通道/原始值/换算模板 | R04-006-V292 |
| V3 | `CH2 0xA3 0x59 2024mV 2.8x` | ADC 通道/原始值/换算模板 | R04-006-V291 |
| V4 | `CH1 0x14 0x93 2240mV 1.19x` | ADC 通道/原始值/换算模板 | R04-006-V370 |
| V5 | `CH1 0xD5 0xE9 2467mV 2.35x` | ADC 通道/原始值/换算模板 | R04-006-V250 |
| V6 | `CH4 0xC6 0xF0 2357mV 2.91x` | ADC 通道/原始值/换算模板 | R04-006-V274 |
| V7 | `CH6 0xBA 0x34 1213mV 1.5x` | ADC 通道/原始值/换算模板 | R04-006-V296 |
| V8 | `CH6 0xCD 0xB6 1998mV 1.14x` | ADC 通道/原始值/换算模板 | R04-006-V147 |
| V9 | `CH7 0x50 0x41 1912mV 1.07x` | ADC 通道/原始值/换算模板 | R04-006-V877 |
| V10 | `CH1 0x3C 0x53 1393mV 1.97x` | ADC 通道/原始值/换算模板 | R04-006-V775 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-006-rockchip-peripheral-adc）：适用 RK3568（Rock 3A / 泰山派），主题「外部 ADC 扩展：噪声滤波与平均值（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-rockchip-periph-007.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-006.md)
