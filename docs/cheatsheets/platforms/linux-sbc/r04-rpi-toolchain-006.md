---
title: "树莓派 3/4/5/Zero 工具链命令速查表：步进电机脉冲与方向（命令与验证）（Raspberry Pi 5 (8GB) · R04-006）"
description: "树莓派 3/4/5/Zero 工具链命令速查表：步进电机脉冲与方向（命令与验证）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/rpi"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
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

# 树莓派 3/4/5/Zero 工具链命令速查表：步进电机脉冲与方向（命令与验证）（Raspberry Pi 5 (8GB) · R04-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rpi-toolchain-motor

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：工具链命令（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-006-rpi-toolchain-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（命令与测试）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「步进电机脉冲与方向（命令与测试）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rpi-toolchain-motor。
2. **步进电机脉冲与方向（命令与复验）｜工具链与版本基线**：树莓派 3/4/5/Zero 运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53），Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **步进电机脉冲与方向（命令与测试）｜安装与版本排查**：raspi-gpio get 18（旧 Pi）；dtc -I fs -O dts /proc/device-tree > board.dts。先查明编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **步进电机脉冲与方向（命令与复验）｜目标/外设设置**：调试时优先核实 gpionotify -c gpiochip0 17 相应的 电机/执行器 外设启用、引脚与时钟设置；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod） 在菜单/设备树/初始化代码中核实。
5. **步进电机脉冲与方向（命令与复验）｜构建与烧录命令**：gpioinfo | head -30；gpiodetect。构建目录保持独立，修改设置后重新生成；烧录前查明供电、复位/BOOT 与探针接线。
6. **步进电机脉冲与方向（命令与测试）｜调试与寄存器查看**：gpioinfo；用调试器 halt 后读 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **步进电机脉冲与方向（命令与测试）｜波形与日志测试**：树莓派（3/4/5/Zero）驱动电机/舵机：用 GPIO18/19 硬件 PWM 或 PCA9685 I2C 扩展，经 TB6612/L298N/DRV8833 等 H 桥驱动电机；用示波器/万用表/逻辑分析仪复核 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 与 PWM 通道输出（经 HAT/驱动板到 H 桥） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **步进电机脉冲与方向（命令与测试）｜日志与错误定位**：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **步进电机脉冲与方向（命令与复验）｜五类主题命令交叉排查**：同页还需查验 ADC/模拟采样：raspi-gpio get 18（旧 Pi）；PWM/定时输出：dtc -I fs -O dts /proc/device-tree > board.dts；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电池/充电管理：gpiodetect；切换外设时查明引脚复用、时钟与电源域无冲突。
10. **步进电机脉冲与方向（命令与复验）｜批量复现与回归**：把 gpioinfo | head -30 与设定版本写入脚本/CI，保存 raspi-gpio get 18（旧 Pi） 输出；每次升级 SDK/换板重跑并对比结果。
11. **步进电机脉冲与方向（命令与复验）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **步进电机脉冲与方向（命令与测试）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（步进电机脉冲与方向（命令与验证）） | `raspi-gpio get 18（旧 Pi）` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-006 焦点: 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；版本 2026-12-16 核验 |
| 目标配置/编译（步进电机脉冲与方向（命令与验证）） | `dtc -I fs -O dts /proc/device-tree > board.dts` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-006 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）；版本 2026-12-16 核验 |
| 烧录/下载（步进电机脉冲与方向（命令与验证）） | `gpioinfo / head -30` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-006 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；版本 2026-12-16 核验 |
| 调试/寄存器查看（步进电机脉冲与方向（命令与验证）） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-006 焦点: 编码器/限位输入（GPIO + libgpiod 中断）；版本 2026-12-16 核验 |
| 波形/日志验证（步进电机脉冲与方向（命令与验证）） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R04-006 焦点: 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-006 · 树莓派 3/4/5/Zero · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 步进电机脉冲与方向（命令与验证） | 适用: Raspberry Pi 5 (8GB)
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-006 motor rpi done'
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi 5 (8GB) 的「步进电机脉冲与方向（命令与复验）」复核清单复核 gpionotify -c gpiochip0 17 与 raspi-gpio get 18（旧 Pi），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-rpi-toolchain-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-006-rpi-toolchain-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-006-rpi-toolchain-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-006-rpi-toolchain-motor 观察项）。
- 设定边界：gpionotify -c gpiochip0 17 与 raspi-gpio get 18（旧 Pi） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-006-rpi-toolchain-motor）
- 版本边界：R04-006-rpi-toolchain-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-rpi-toolchain-motor 迁移前先比对「步进电机脉冲与方向（命令与测试）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpionotify -c gpiochip0 17 与 raspi-gpio get 18（旧 Pi）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「步进电机脉冲与方向（命令与测试）」在 gpionotify -c gpiochip0 17 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并复核 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 raspi-gpio get 18（旧 Pi） 作交叉查验，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-rpi-toolchain-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 步进电机脉冲与方向（命令与验证） | 域: 电机/执行器 | 焦点: gpionotify -c gpiochip0 17
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | gpionotify -c gpiochip0 17 / raspi-gpio get 18（旧 Pi） 复用与电平/量程核对 | R04-006-P472 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x50；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-006-R948 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 12%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T312 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3060 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-006-E494 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-006-C457 |

- 本表查验顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-rpi-motor-7850；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-rpi-toolchain-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 gpionotify -c gpiochip0 17。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-rpi-toolchain-motor-S1-0939 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-rpi-toolchain-motor-S2-1053 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-rpi-toolchain-motor-S3-1160 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-rpi-toolchain-motor-S4-7554 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-006-rpi-toolchain-motor-S5-9970 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-rpi-toolchain-motor-S6-2998 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-rpi-toolchain-motor-S7-3955 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-rpi-toolchain-motor-S8-4535 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-rpi-toolchain-motor-S9-8321 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-rpi-toolchain-motor-S10-6903 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12434Hz DUTY 46% I 1075mA 0xF4` | 电机 PWM/占空比/电流记录模板 | R04-006-V823 |
| V2 | `PWM 4741Hz DUTY 20% I 2309mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-006-V792 |
| V3 | `PWM 17675Hz DUTY 44% I 2223mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-006-V317 |
| V4 | `PWM 14009Hz DUTY 18% I 1818mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-006-V180 |
| V5 | `PWM 9423Hz DUTY 23% I 2437mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-006-V861 |
| V6 | `PWM 7418Hz DUTY 92% I 1668mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-006-V715 |
| V7 | `PWM 12137Hz DUTY 73% I 459mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-006-V374 |
| V8 | `PWM 14368Hz DUTY 24% I 2651mA 0xE3` | 电机 PWM/占空比/电流记录模板 | R04-006-V478 |
| V9 | `PWM 15459Hz DUTY 26% I 304mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-006-V300 |
| V10 | `PWM 2051Hz DUTY 9% I 471mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-006-V873 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-006-rpi-toolchain-motor）：适用 Raspberry Pi 5 (8GB)，主题「步进电机脉冲与方向（命令与测试）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-rpi-toolchain-007.md)
- [上一轮同类速查表 R03](./r03-rpi-toolchain-006.md)
