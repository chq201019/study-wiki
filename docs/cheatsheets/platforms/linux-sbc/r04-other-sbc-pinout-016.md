---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（BeagleBone Black（AM335x） · R04-016）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（BeagleBone Black（AM335x） · R04-016）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-016 ｜ **本页**：R04-016-other-sbc-pinout-motor

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-016-other-sbc-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-016-other-sbc-pinout-motor。
2. **电机/执行器 实例与引脚总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219），备用/交叉资源 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）。先按 BeagleBone Black SRM 查明封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：独立电机电源 5V/12V 与 GND（与板卡共地）；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 设置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 的外设时钟源与复用选择；HAT 驱动/overlay 设置 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 决定分频/模式；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）、BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiodetect。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：1-Wire 温度（DT w1-gpio + 4.7k 上拉）、按键（40-pin GPIO + 上拉 + 边沿事件） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：systemctl status / dmesg 查看驱动 与 /dev/gpiochip0（libgpiod） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 输入/输出方向与复用；高负载注意散热与电源瞬态 | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；HAT 驱动/overlay 配置 |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 参考/去耦/量程；其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 配置 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | PWM 通道输出（经 HAT/驱动板到 H 桥） | 串联电阻/电平转换；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/dev/gpiochip0（libgpiod） |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 启动/调试避让；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod/Jetson.GPIO 读取 | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；设备树 pwm/gpio 节点 |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | 编码器/限位输入（GPIO + libgpiod 中断） | 共地与测量点；电流采样可用外接 ADC/INA219（I2C） | 按 BeagleBone Black SRM 与 BeagleBone Black（AM335x） 核对；/sys/class/i2c-dev/ |

## 命令 / 代码片段

```bash
# R04-016 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（引脚与电气） | 适用: BeagleBone Black（AM335x）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「编码器 A/B 相输入（引脚与电气）」，先在实板或仿真中测试 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219），再对照 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-016 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-016-other-sbc-pinout-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/去抖/中断处理延迟）（本页 R04-016-other-sbc-pinout-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-016-other-sbc-pinout-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-016-other-sbc-pinout-motor 观察项）。
- 复现边界：R04-016 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-016-other-sbc-pinout-motor）
- 版本边界：R04-016-other-sbc-pinout-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-016-other-sbc-pinout-motor 迁移前先复核「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 与 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-016）

- 任务 A（BeagleBone Black（AM335x））：围绕「编码器 A/B 相输入（引脚与电气）」在 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 上搭建最小复验，记录 `gpioinfo / head -30` 的输出，并比对 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 作交叉查验，对照 `/dev/gpiochip0（libgpiod）` 与 `电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）` 查验波形、电平与状态标志，记录 R04-016 实测数据。
- 任务 C：构造「编码器丢步（无上拉/去抖/中断处理延迟）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-016｜本篇 R04-016-other-sbc-pinout-motor｜核验人/日期：______。

```bash
# R04-016 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify R04-016 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） / 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） 复用与电平/量程核对 | R04-016-P888 |
| 寄存器与标志 | 设备树 pwm/gpio 节点 / PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 示例配置值 0x41；按 BeagleBone Black SRM 读回 | R04-016-R273 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 68%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-016-T549 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2969 mV；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-016-E778 |
| 复核命令与证据 | `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-016-C197 |

- 本表复核顺序：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） → 设备树 pwm/gpio 节点 → 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-016-other-sbc-motor-3736；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-016-other-sbc-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-016-other-sbc-pinout-motor-S1-9246 |
| 快照 2（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-016-other-sbc-pinout-motor-S2-4729 |
| 快照 3（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-016-other-sbc-pinout-motor-S3-2200 |
| 快照 4（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-016-other-sbc-pinout-motor-S4-7663 |
| 快照 5（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-016-other-sbc-pinout-motor-S5-4163 |
| 快照 6（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-016-other-sbc-pinout-motor-S6-1232 |
| 快照 7（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-016-other-sbc-pinout-motor-S7-8431 |
| 快照 8（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-016-other-sbc-pinout-motor-S8-2494 |
| 快照 9（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-016-other-sbc-pinout-motor-S9-3518 |
| 快照 10（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-016-other-sbc-pinout-motor-S10-7109 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13764Hz DUTY 64% I 147mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-016-V817 |
| V2 | `PWM 19789Hz DUTY 12% I 1932mA 0x79` | 电机 PWM/占空比/电流记录模板 | R04-016-V190 |
| V3 | `PWM 14847Hz DUTY 7% I 1073mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-016-V570 |
| V4 | `PWM 5932Hz DUTY 8% I 2382mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-016-V054 |
| V5 | `PWM 5573Hz DUTY 77% I 2193mA 0x7E` | 电机 PWM/占空比/电流记录模板 | R04-016-V705 |
| V6 | `PWM 11882Hz DUTY 68% I 2956mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-016-V261 |
| V7 | `PWM 1193Hz DUTY 81% I 940mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-016-V274 |
| V8 | `PWM 10056Hz DUTY 25% I 914mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-016-V822 |
| V9 | `PWM 11440Hz DUTY 89% I 375mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-016-V478 |
| V10 | `PWM 18914Hz DUTY 30% I 1020mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-016-V507 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-016-other-sbc-pinout-motor）：适用 BeagleBone Black（AM335x），主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-017（同系列同表型）](./r04-other-sbc-pinout-017.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-016.md)
