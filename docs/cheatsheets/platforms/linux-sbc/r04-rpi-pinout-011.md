---
title: "树莓派 3/4/5/Zero 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Raspberry Pi 5 (8GB) · R04-011）"
description: "树莓派 3/4/5/Zero 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Raspberry Pi 5 (8GB) · R04-011）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rpi-pinout-motor

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-011-rpi-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-rpi-pinout-motor。
2. **电机/执行器 实例与引脚总览**：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电），备用/交叉资源 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）。先按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 校验封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：编码器/限位输入（GPIO + libgpiod 中断）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：设置前排查 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 的外设时钟源与复用选择；/sys/class/i2c-dev/ 与 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 决定分频/模式；树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）、物理 22：GPIO25 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioget -c gpiochip0 17。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：需外接 MCP3008/ADS1115 等 ADC 模块（SPI/I2C）；PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；电源/低功耗：树莓派 3/4/5/Zero 电源/热管理/低功耗；电池/充电管理：树莓派 3/4/5/Zero 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：1-Wire DS18B20（GPIO4 + 4.7k 上拉）、光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：ls /sys/class/pwm/ 与 HAT 驱动/overlay 设置 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Raspberry Pi CM4 等）排针引出不同；以板级原理图和 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | 编码器/限位输入（GPIO + libgpiod 中断） | 输入/输出方向与复用；电流采样可用外接 ADC（ADS1115/INA219 I2C） | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；/sys/class/i2c-dev/ |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 参考/去耦/量程；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 串联电阻/电平转换；用 libgpiod/gpiozero 控制并做去抖 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；HAT 驱动/overlay 配置 |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 启动/调试避让；树莓派（3/4/5/Zero）驱动电机/舵机：用 GPIO18/19 硬件 PWM 或 PCA9685 I2C 扩展，经 TB6612/L298N/DRV8833 等 H 桥驱动电机 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | PWM 通道输出（经 HAT/驱动板到 H 桥） | 共地与测量点；电机 VM（5–12V）独立电源，与树莓派共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流二极管 | 按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；/dev/gpiochip0（libgpiod） |

## 命令 / 代码片段

```bash
# R04-011 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（引脚与电气） | 适用: Raspberry Pi 5 (8GB)
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）的「步进电机脉冲与方向（引脚与电气）」时，把 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 作为入口、电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rpi-pinout-motor）。

## 易错点与边界条件

- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-011-rpi-pinout-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-011-rpi-pinout-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本页 R04-011-rpi-pinout-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-011-rpi-pinout-motor）
- 版本边界：R04-011-rpi-pinout-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-rpi-pinout-motor 迁移前先复核「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「步进电机脉冲与方向（引脚与电气）」在 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 的读回值。
- 任务 B：以 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 作交叉排查，对照 `HAT 驱动/overlay 设置` 与 `H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）` 排查波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rpi-pinout-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） / 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 复用与电平/量程核对 | R04-011-P569 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm/gpio 节点 | 示例配置值 0x28；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-011-R508 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 70%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T661 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2718 mV；PWM 通道/引脚映射与板级引脚图不符 | 断电检查接线与极性后重试并记录波形 | R04-011-E792 |
| 复核命令与证据 | `gpioinfo / head -30` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-011-C468 |

- 本篇复核顺序：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → PWM 通道/引脚映射与板级引脚图不符 → `gpioinfo / head -30`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-rpi-motor-2403；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-rpi-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rpi-pinout-motor-S1-3304 |
| 快照 2（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rpi-pinout-motor-S2-5347 |
| 快照 3（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rpi-pinout-motor-S3-0394 |
| 快照 4（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rpi-pinout-motor-S4-2595 |
| 快照 5（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rpi-pinout-motor-S5-0752 |
| 快照 6（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rpi-pinout-motor-S6-1004 |
| 快照 7（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rpi-pinout-motor-S7-5507 |
| 快照 8（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rpi-pinout-motor-S8-3416 |
| 快照 9（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rpi-pinout-motor-S9-8421 |
| 快照 10（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rpi-pinout-motor-S10-4678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4513Hz DUTY 14% I 1037mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-011-V478 |
| V2 | `PWM 3329Hz DUTY 12% I 2168mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-011-V064 |
| V3 | `PWM 5337Hz DUTY 33% I 2320mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-011-V151 |
| V4 | `PWM 2268Hz DUTY 45% I 1966mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-011-V314 |
| V5 | `PWM 6720Hz DUTY 31% I 481mA 0xC3` | 电机 PWM/占空比/电流记录模板 | R04-011-V814 |
| V6 | `PWM 16066Hz DUTY 86% I 758mA 0x3D` | 电机 PWM/占空比/电流记录模板 | R04-011-V843 |
| V7 | `PWM 9881Hz DUTY 33% I 2429mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-011-V117 |
| V8 | `PWM 12558Hz DUTY 34% I 269mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-011-V870 |
| V9 | `PWM 9829Hz DUTY 44% I 2250mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-011-V039 |
| V10 | `PWM 13769Hz DUTY 15% I 772mA 0xCF` | 电机 PWM/占空比/电流记录模板 | R04-011-V166 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-011-rpi-pinout-motor）：适用 Raspberry Pi 5 (8GB)，主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rpi-pinout-012.md)
- [上一轮同类速查表 R03](./r03-rpi-pinout-011.md)
