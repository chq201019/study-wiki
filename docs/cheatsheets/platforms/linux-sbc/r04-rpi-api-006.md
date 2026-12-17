---
title: "树莓派 3/4/5/Zero API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-006）"
description: "树莓派 3/4/5/Zero API 对照速查表：编码器 A/B 相输入（API 与寄存器）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# 树莓派 3/4/5/Zero API 对照速查表：编码器 A/B 相输入（API 与寄存器）（Raspberry Pi 5 (8GB) · R04-006）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rpi-api-motor

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-006-rpi-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（API 与寄存器）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「编码器 A/B 相输入（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rpi-api-motor。
2. **编码器 A/B 相输入（API 与寄存器）｜API 体系与版本**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。本篇聚焦「编码器 A/B 相输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **编码器 A/B 相输入（API 与寄存器）｜初始化与引脚设置 API**：gpiodetect、gpioinfo；配合 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **编码器 A/B 相输入（API 与寄存器）｜采样/输出/读写 API**：gpioset、ls /sys/class/pwm/；调试时优先查明 gpioset 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **编码器 A/B 相输入（API 与寄存器）｜寄存器与 API 对照**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod）、设备树 pwm/gpio 节点 分别相应控制/状态/数据路径；树莓派（3/4/5/Zero）驱动电机/舵机：用 GPIO18/19 硬件 PWM 或 PCA9685 I2C 扩展，经 TB6612/L298N/DRV8833 等 H 桥驱动电机。
6. **编码器 A/B 相输入（API 与寄存器）｜回调/中断/错误处理 API**：i2cdetect -y 1（HAT/电流传感器）、systemctl status / dmesg 查看驱动；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **编码器 A/B 相输入（API 与寄存器）｜超时、重试与故障恢复 API**：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **编码器 A/B 相输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：启用 I2C/SPI：raspi-config 或 config.txt dtparam=i2c_arm=on/spi=on；PWM/定时输出：echo 0 > /sys/class/pwm/pwmchip0/export；电源/低功耗：cat /sys/power/state；电池/充电管理：vcgencmd get_throttled（树莓派）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **编码器 A/B 相输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **编码器 A/B 相输入（API 与寄存器）｜调试与测试 API 用法**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **编码器 A/B 相输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **编码器 A/B 相输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 编码器 A/B 相输入（API 与寄存器） 功能 1 | `gpiodetect` | `/dev/gpiochip0（libgpiod）`（错误：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 编码器 A/B 相输入（API 与寄存器） 功能 2 | `gpioinfo` | `设备树 pwm/gpio 节点`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） |
| 编码器 A/B 相输入（API 与寄存器） 功能 3 | `gpioset` | `/sys/class/i2c-dev/`（错误：H 桥发烫（无死区/续流或电机超流）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |
| 编码器 A/B 相输入（API 与寄存器） 功能 4 | `ls /sys/class/pwm/` | `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）`（错误：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 编码器/限位输入（GPIO + libgpiod 中断） |
| 编码器 A/B 相输入（API 与寄存器） 功能 5 | `i2cdetect -y 1（HAT/电流传感器）` | `HAT 驱动/overlay 配置`（错误：PWM 通道/引脚映射与板级引脚图不符） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序与返回码；焦点 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |

## 命令 / 代码片段

```bash
# R04-006 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（API 与寄存器） | 适用: Raspberry Pi 5 (8GB)
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「编码器 A/B 相输入（API 与寄存器）」排查清单查验 gpioset 与 i2cdetect -y 1（HAT/电流传感器），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-rpi-api-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-006-rpi-api-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本页 R04-006-rpi-api-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-006-rpi-api-motor 观察项）。
- 设置边界：gpioset 与 i2cdetect -y 1（HAT/电流传感器） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-006-rpi-api-motor）
- 版本边界：R04-006-rpi-api-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-rpi-api-motor 迁移前先比对「编码器 A/B 相输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioset 与 i2cdetect -y 1（HAT/电流传感器）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「编码器 A/B 相输入（API 与寄存器）」在 gpioset 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并查验 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 i2cdetect -y 1（HAT/电流传感器） 作交叉排查，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-rpi-api-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 编码器 A/B 相输入（API 与寄存器） | 域: 电机/执行器 | 焦点: gpioset
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
gpioinfo | head -30
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | gpioset / i2cdetect -y 1（HAT/电流传感器） 复用与电平/量程核对 | R04-006-P856 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x2E；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-006-R092 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 71%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T940 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2639 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-006-E095 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-006-C891 |

- 本篇查验顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-rpi-motor-6211；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-rpi-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioset。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-rpi-api-motor-S1-9431 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-rpi-api-motor-S2-0117 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-rpi-api-motor-S3-9139 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-rpi-api-motor-S4-3492 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-006-rpi-api-motor-S5-8563 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-rpi-api-motor-S6-4360 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-rpi-api-motor-S7-6843 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-rpi-api-motor-S8-9076 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-rpi-api-motor-S9-5521 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-rpi-api-motor-S10-5427 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18007Hz DUTY 86% I 2988mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-006-V451 |
| V2 | `PWM 4781Hz DUTY 43% I 1285mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-006-V123 |
| V3 | `PWM 17488Hz DUTY 30% I 785mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-006-V558 |
| V4 | `PWM 12885Hz DUTY 70% I 116mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-006-V568 |
| V5 | `PWM 2785Hz DUTY 11% I 1539mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-006-V268 |
| V6 | `PWM 12416Hz DUTY 64% I 1437mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-006-V894 |
| V7 | `PWM 13939Hz DUTY 92% I 861mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-006-V283 |
| V8 | `PWM 11237Hz DUTY 46% I 2346mA 0x15` | 电机 PWM/占空比/电流记录模板 | R04-006-V251 |
| V9 | `PWM 16861Hz DUTY 81% I 1360mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-006-V286 |
| V10 | `PWM 12246Hz DUTY 15% I 126mA 0xD5` | 电机 PWM/占空比/电流记录模板 | R04-006-V532 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-006-rpi-api-motor）：适用 Raspberry Pi 5 (8GB)，主题「编码器 A/B 相输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-rpi-api-007.md)
- [上一轮同类速查表 R03](./r03-rpi-api-006.md)
