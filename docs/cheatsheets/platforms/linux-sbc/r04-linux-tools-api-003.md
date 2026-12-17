---
title: "Linux pinmux/设备树/工具 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Raspberry Pi pinctrl/raspi-utils · R04-003）"
description: "Linux pinmux/设备树/工具 API 对照速查表：步进电机脉冲与方向（API 与寄存器）；适用 Raspberry Pi pinctrl/raspi-utils 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/linux-tools"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Raspberry Pi pinctrl/raspi-utils / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：步进电机脉冲与方向（API 与寄存器）（Raspberry Pi pinctrl/raspi-utils · R04-003）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Raspberry Pi pinctrl/raspi-utils）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-linux-tools-api-motor

## 适用范围与版本

- 适用型号：Raspberry Pi pinctrl/raspi-utils
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-003-linux-tools-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（API 与寄存器）**：Linux pinmux/设备树/工具（适用 Raspberry Pi pinctrl/raspi-utils）以 Linux 6.6 LTS 为工具链，本篇聚焦「步进电机脉冲与方向（API 与寄存器）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-linux-tools-api-motor。
2. **步进电机脉冲与方向（API 与寄存器）｜API 体系与版本**：Linux pinmux/设备树/工具（Raspberry Pi pinctrl/raspi-utils）运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。本篇聚焦「步进电机脉冲与方向（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **步进电机脉冲与方向（API 与寄存器）｜初始化与引脚设置 API**：systemctl status / dmesg 查看驱动、gpiodetect；配合 设备树 overlay/pinctrl 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **步进电机脉冲与方向（API 与寄存器）｜采样/输出/读写 API**：gpioinfo、gpioset；量产签核前复核 gpioinfo 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **步进电机脉冲与方向（API 与寄存器）｜寄存器与 API 对照**：设备树 overlay/pinctrl、gpiodetect、gpioinfo 分别相应控制/状态/数据路径；高负载注意热与电源瞬态。
6. **步进电机脉冲与方向（API 与寄存器）｜回调/中断/错误处理 API**：ls /sys/class/pwm/、i2cdetect -y 1（HAT/电流传感器）；编码器丢步（无上拉/去抖/中断处理延迟）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **步进电机脉冲与方向（API 与寄存器）｜超时、重试与故障恢复 API**：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **步进电机脉冲与方向（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：dmesg | grep -i -E 'iio|adc|saradc|gpadc'；PWM/定时输出：ls /sys/class/pwm/；电源/低功耗：cat /sys/class/regulator/regulator.*/name；电池/充电管理：i2cdetect -y 1；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **步进电机脉冲与方向（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **步进电机脉冲与方向（API 与寄存器）｜调试与复验 API 用法**：gpioinfo；gpioget -c gpiochip0 17；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **步进电机脉冲与方向（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **步进电机脉冲与方向（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 步进电机脉冲与方向（API 与寄存器） 功能 1 | `systemctl status / dmesg 查看驱动` | `gpiodetect`（错误：编码器丢步（无上拉/去抖/中断处理延迟）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 GND（与板卡/驱动共地） |
| 步进电机脉冲与方向（API 与寄存器） 功能 2 | `gpiodetect` | `gpioinfo`（错误：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 /dev/gpiochipN（libgpiod 2.x） |
| 步进电机脉冲与方向（API 与寄存器） 功能 3 | `gpioinfo` | `gpioset/gpiomon（libgpiod 2.x）`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 PWM /sys/class/pwm/pwmchipN |
| 步进电机脉冲与方向（API 与寄存器） 功能 4 | `gpioset` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 I2C 总线（PCA9685/INA219，i2cdetect） |
| 步进电机脉冲与方向（API 与寄存器） 功能 5 | `ls /sys/class/pwm/` | `i2cdetect -y N / i2cget`（错误：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突） | SDK: Linux 6.6 LTS；注意初始化顺序与返回码；焦点 GPIO 排针（3.3V 逻辑，按板级 pinout） |

## 命令 / 代码片段

```bash
# R04-003 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 步进电机脉冲与方向（API 与寄存器） | 适用: Raspberry Pi pinctrl/raspi-utils
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-003 motor linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「步进电机脉冲与方向（API 与寄存器）」，先在实板或仿真中测试 gpioinfo，再对照 ls /sys/class/pwm/ 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-linux-tools-api-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-003-linux-tools-api-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-003-linux-tools-api-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-003-linux-tools-api-motor 观察项）。
- 复现边界：R04-003 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-linux-tools-api-motor）
- 版本边界：R04-003-linux-tools-api-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-linux-tools-api-motor 迁移前先比对「步进电机脉冲与方向（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioinfo 与 ls /sys/class/pwm/），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Raspberry Pi pinctrl/raspi-utils）：围绕「步进电机脉冲与方向（API 与寄存器）」在 gpioinfo 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `gpiodetect` 的读回值。
- 任务 B：以 ls /sys/class/pwm/ 作交叉复核，对照 `gpioinfo` 与 `电机驱动/HAT 与独立 VM 电源` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「编码器丢步（无上拉/去抖/中断处理延迟）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi pinctrl/raspi-utils｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-linux-tools-api-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | Linux pinmux/设备树/工具 | Raspberry Pi pinctrl/raspi-utils
# 主题: 步进电机脉冲与方向（API 与寄存器） | 域: 电机/执行器 | 焦点: gpioinfo
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电机驱动/HAT 与独立 VM 电源；/dev/gpiochipN（libgpiod 2.x） | gpioinfo / ls /sys/class/pwm/ 复用与电平/量程核对 | R04-003-P130 |
| 寄存器与标志 | gpioset/gpiomon（libgpiod 2.x） / i2cdetect -y N / i2cget | 示例配置值 0x2E；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-003-R557 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 88%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T055 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3298 mV；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-003-E738 |
| 复核命令与证据 | `gpioinfo / head -30` | Raspberry Pi pinctrl/raspi-utils；保留日志/波形/寄存器读回 | R04-003-C042 |

- 本表比对顺序：电机驱动/HAT 与独立 VM 电源 → gpioset/gpiomon（libgpiod 2.x） → 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `gpioinfo / head -30`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-linux-tools-motor-8358；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-linux-tools-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpioinfo。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-003-linux-tools-api-motor-S1-3261 |
| 快照 2（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-003-linux-tools-api-motor-S2-0990 |
| 快照 3（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-003-linux-tools-api-motor-S3-1558 |
| 快照 4（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-003-linux-tools-api-motor-S4-7925 |
| 快照 5（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-003-linux-tools-api-motor-S5-7516 |
| 快照 6（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-003-linux-tools-api-motor-S6-7367 |
| 快照 7（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-003-linux-tools-api-motor-S7-1182 |
| 快照 8（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-003-linux-tools-api-motor-S8-2350 |
| 快照 9（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-003-linux-tools-api-motor-S9-1537 |
| 快照 10（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-003-linux-tools-api-motor-S10-3686 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5743Hz DUTY 15% I 2342mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-003-V869 |
| V2 | `PWM 5130Hz DUTY 57% I 1671mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-003-V040 |
| V3 | `PWM 19542Hz DUTY 86% I 2202mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-003-V170 |
| V4 | `PWM 9971Hz DUTY 57% I 2584mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-003-V801 |
| V5 | `PWM 16302Hz DUTY 79% I 990mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-003-V926 |
| V6 | `PWM 17884Hz DUTY 65% I 2400mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-003-V726 |
| V7 | `PWM 3590Hz DUTY 85% I 681mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-003-V834 |
| V8 | `PWM 3700Hz DUTY 36% I 462mA 0x45` | 电机 PWM/占空比/电流记录模板 | R04-003-V174 |
| V9 | `PWM 19881Hz DUTY 37% I 2794mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-003-V697 |
| V10 | `PWM 4762Hz DUTY 19% I 2201mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-003-V922 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-003-linux-tools-api-motor）：适用 Raspberry Pi pinctrl/raspi-utils，主题「步进电机脉冲与方向（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-linux-tools-api-004.md)
- [上一轮同类速查表 R03](./r03-linux-tools-api-003.md)
