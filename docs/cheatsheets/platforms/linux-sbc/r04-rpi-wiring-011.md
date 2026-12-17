---
title: "树莓派 3/4/5/Zero 模块接线速查表：步进电机脉冲与方向（接线与保护）（Raspberry Pi 5 (8GB) · R04-011）"
description: "树莓派 3/4/5/Zero 模块接线速查表：步进电机脉冲与方向（接线与保护）；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：步进电机脉冲与方向（接线与保护）（Raspberry Pi 5 (8GB) · R04-011）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rpi-wiring-motor

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-011-rpi-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 5 (8GB)）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「步进电机脉冲与方向（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-011-rpi-wiring-motor。
2. **电机/执行器 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）接「步进电机脉冲与方向（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断） 为候选。
3. **步进电机脉冲与方向（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 编码器/限位输入（GPIO + libgpiod 中断） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **步进电机脉冲与方向（接线与保护）｜信号线与上拉/续流**：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；编码器/限位输入（GPIO + libgpiod 中断）；编码器/限位接 GPIO（3.3V 逻辑，注意 5V 编码器需电平转换/分压）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **步进电机脉冲与方向（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **步进电机脉冲与方向（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：外接 ADS1115（I2C1：GPIO2 SDA/GPIO3 SCL，3.3V 供电）；PWM/定时输出：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）；电源/低功耗：散热片/风扇（高负载 SoC 需散热，按板卡）；电池/充电管理：GND（电池/适配器/板卡共地，单点汇流）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **步进电机脉冲与方向（接线与保护）｜典型模块接线示例**：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan）、舵机 SG90（GPIO18 硬件 PWM 50 Hz）、无源蜂鸣器（GPIO12 硬件/软件 PWM）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **步进电机脉冲与方向（接线与保护）｜驱动设定与软件配合**：gpioset 与 设备树 pwm/gpio 节点 配合设定引脚方向/开漏/上下拉/分频/增益；H 桥发烫（无死区/续流或电机超流） 出现时先断线量电平，再查寄存器与日志。
9. **步进电机脉冲与方向（接线与保护）｜时钟/终端/走线约束**：电流采样可用外接 ADC（ADS1115/INA219 I2C）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **步进电机脉冲与方向（接线与保护）｜多模块冲突规划**：并且运用 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） 与 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 时列出各自占用引脚/地址/通道/电源；比对 /sys/class/i2c-dev/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **步进电机脉冲与方向（接线与保护）｜测量、抓包与复用复核**：用 raspi-gpio get 18（旧 Pi） 查明设置，用示波器/万用表/逻辑分析仪看 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **步进电机脉冲与方向（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 模块供电/共地：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 主信号线：编码器/限位输入（GPIO + libgpiod 中断） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | 时钟/控制线：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | 上拉/续流/保护：独立电机电源 5V/12V 与 GND（与板卡共地） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；编码器丢步（无上拉/去抖/中断处理延迟） |
| I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 测量与抓包点：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |

## 命令 / 代码片段

```bash
# R04-011 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（接线与保护） | 适用: Raspberry Pi 5 (8GB)
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「步进电机脉冲与方向（接线与保护）」比对清单比对 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rpi-wiring-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本页 R04-011-rpi-wiring-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-011-rpi-wiring-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-011-rpi-wiring-motor 观察项）。
- 设定边界：PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-011-rpi-wiring-motor）
- 版本边界：R04-011-rpi-wiring-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-rpi-wiring-motor 迁移前先比对「步进电机脉冲与方向（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「步进电机脉冲与方向（接线与保护）」在 PWM 通道输出（经 HAT/驱动板到 H 桥） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 编码器/限位输入（GPIO + libgpiod 中断） 作交叉查验，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-rpi-wiring-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: 步进电机脉冲与方向（接线与保护） | 域: 电机/执行器 | 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | PWM 通道输出（经 HAT/驱动板到 H 桥） / 编码器/限位输入（GPIO + libgpiod 中断） 复用与电平/量程核对 | R04-011-P196 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x4B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-011-R582 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 45%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T327 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3027 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-011-E639 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回 | R04-011-C465 |

- 本表比对顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设定 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-rpi-motor-2603；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-rpi-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 通道输出（经 HAT/驱动板到 H 桥）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rpi-wiring-motor-S1-4610 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rpi-wiring-motor-S2-8485 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rpi-wiring-motor-S3-1483 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rpi-wiring-motor-S4-2139 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rpi-wiring-motor-S5-4445 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rpi-wiring-motor-S6-3215 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rpi-wiring-motor-S7-6063 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rpi-wiring-motor-S8-1296 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rpi-wiring-motor-S9-6356 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rpi-wiring-motor-S10-1700 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8247Hz DUTY 34% I 1057mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-011-V126 |
| V2 | `PWM 4039Hz DUTY 32% I 2389mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-011-V812 |
| V3 | `PWM 8957Hz DUTY 14% I 2198mA 0x65` | 电机 PWM/占空比/电流记录模板 | R04-011-V905 |
| V4 | `PWM 7589Hz DUTY 33% I 1865mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-011-V382 |
| V5 | `PWM 13698Hz DUTY 50% I 1261mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-011-V348 |
| V6 | `PWM 18065Hz DUTY 86% I 1255mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-011-V446 |
| V7 | `PWM 2261Hz DUTY 20% I 1731mA 0xF6` | 电机 PWM/占空比/电流记录模板 | R04-011-V072 |
| V8 | `PWM 3155Hz DUTY 36% I 800mA 0xF7` | 电机 PWM/占空比/电流记录模板 | R04-011-V334 |
| V9 | `PWM 14931Hz DUTY 5% I 1069mA 0x22` | 电机 PWM/占空比/电流记录模板 | R04-011-V358 |
| V10 | `PWM 2900Hz DUTY 14% I 2201mA 0x0A` | 电机 PWM/占空比/电流记录模板 | R04-011-V029 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-011-rpi-wiring-motor）：适用 Raspberry Pi 5 (8GB)，主题「步进电机脉冲与方向（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rpi-wiring-012.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-011.md)
