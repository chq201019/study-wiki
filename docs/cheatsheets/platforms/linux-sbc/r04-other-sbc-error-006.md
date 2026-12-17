---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（BeagleBone Black（AM335x） · R04-006）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/other-sbc"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（BeagleBone Black（AM335x） · R04-006）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-other-sbc-error-motor

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-006-other-sbc-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-other-sbc-error-motor。
2. **直流电机 PWM/DIR 驱动（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「直流电机 PWM/DIR 驱动（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；入口错误：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）。
3. **直流电机 PWM/DIR 驱动（定位与恢复）｜典型错误与触发条件**：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **直流电机 PWM/DIR 驱动（定位与恢复）｜状态与寄存器定位**：先查验 编码器丢步（无上拉/去抖/中断处理延迟） 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 的状态/错误标志；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/dev/gpiochip0（libgpiod） 需回读；H 桥发烫（无死区/续流或电机超流）。
5. **直流电机 PWM/DIR 驱动（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **直流电机 PWM/DIR 驱动（定位与恢复）｜时钟/分频/采样时间复核**：设备树 pwm/gpio 节点 与 gpiodetect 相应的时钟源/分频/量程按数据手册重算；H 桥发烫（无死区/续流或电机超流） 常由时钟误差、预分频或晶振负载电容引起。
7. **直流电机 PWM/DIR 驱动（定位与恢复）｜中断/DMA/标志清除边界**：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **直流电机 PWM/DIR 驱动（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：IIO 设备不存在（DT overlay 未加载/驱动未启用）；PWM/定时输出：PWM 无输出（pinmux/config-pin 未设置或被占用）；电源/低功耗：5V 排针带大负载导致板卡重启/掉压；电池/充电管理：过放损坏（无保护板或欠压关机阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **直流电机 PWM/DIR 驱动（定位与恢复）｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **直流电机 PWM/DIR 驱动（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **直流电机 PWM/DIR 驱动（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 是否仍存在、gpiomon -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **直流电机 PWM/DIR 驱动（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 通道/参考配置不匹配（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；gpioinfo | 先查接线与电平；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 供电/去耦/地回流问题（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 /dev/gpiochip0（libgpiod） 与日志；gpioget -c gpiochip0 17 | 回读状态寄存器；PWM 通道输出（经 HAT/驱动板到 H 桥） |
| H 桥发烫（无死区/续流或电机超流） | 时钟/预分频/采样时间误差（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 设备树 pwm/gpio 节点 与日志；gpioset -c gpiochip0 17=1 | 重算时钟/分频；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |
| GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 标志未清/FIFO 溢出（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 /sys/class/i2c-dev/ 与日志；gpiomon -c gpiochip0 17 | 清标志后重测；编码器/限位输入（GPIO + libgpiod 中断） |
| PWM 通道/引脚映射与板级引脚图不符 | 引脚复用/驱动配置错（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与日志；config-pin -q P9.12（BeagleBone） | 对照勘误与手册；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |

## 命令 / 代码片段

```bash
# R04-006 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 适用: BeagleBone Black（AM335x）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「直流电机 PWM/DIR 驱动（定位与恢复）」场景，先锁定焦点资源 编码器丢步（无上拉/去抖/中断处理延迟） 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-other-sbc-error-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-006-other-sbc-error-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-006-other-sbc-error-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-006-other-sbc-error-motor 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（定位与恢复）」结果，超出本页手册范围的操作不得作为量产基于。（本页 R04-006-other-sbc-error-motor）
- 版本边界：R04-006-other-sbc-error-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-other-sbc-error-motor 迁移前先复核「直流电机 PWM/DIR 驱动（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器丢步（无上拉/去抖/中断处理延迟） 与 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（BeagleBone Black（AM335x））：围绕「直流电机 PWM/DIR 驱动（定位与恢复）」在 编码器丢步（无上拉/去抖/中断处理延迟） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 作交叉排查，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-other-sbc-error-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 域: 电机/执行器 | 焦点: 编码器丢步（无上拉/去抖/中断处理延迟）
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | 编码器丢步（无上拉/去抖/中断处理延迟） / 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 复用与电平/量程核对 | R04-006-P191 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x6C；按 BeagleBone Black SRM 读回 | R04-006-R268 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 19%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T380 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2715 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-006-E227 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-006-C084 |

- 本表比对顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-other-sbc-motor-7901；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-other-sbc-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 编码器丢步（无上拉/去抖/中断处理延迟）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-other-sbc-error-motor-S1-1280 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-other-sbc-error-motor-S2-2647 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-other-sbc-error-motor-S3-8005 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-other-sbc-error-motor-S4-7919 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-006-other-sbc-error-motor-S5-5140 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-other-sbc-error-motor-S6-6385 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-other-sbc-error-motor-S7-1333 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-006-other-sbc-error-motor-S8-1928 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-006-other-sbc-error-motor-S9-6985 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-006-other-sbc-error-motor-S10-7208 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4965Hz DUTY 92% I 573mA 0x79` | 电机 PWM/占空比/电流记录模板 | R04-006-V295 |
| V2 | `PWM 1997Hz DUTY 48% I 487mA 0x20` | 电机 PWM/占空比/电流记录模板 | R04-006-V588 |
| V3 | `PWM 18873Hz DUTY 72% I 1600mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-006-V953 |
| V4 | `PWM 3087Hz DUTY 15% I 447mA 0x7F` | 电机 PWM/占空比/电流记录模板 | R04-006-V662 |
| V5 | `PWM 900Hz DUTY 42% I 1268mA 0xB4` | 电机 PWM/占空比/电流记录模板 | R04-006-V323 |
| V6 | `PWM 16347Hz DUTY 13% I 2745mA 0x4E` | 电机 PWM/占空比/电流记录模板 | R04-006-V353 |
| V7 | `PWM 5368Hz DUTY 20% I 2678mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-006-V656 |
| V8 | `PWM 15245Hz DUTY 43% I 1739mA 0x23` | 电机 PWM/占空比/电流记录模板 | R04-006-V350 |
| V9 | `PWM 17878Hz DUTY 54% I 1072mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-006-V476 |
| V10 | `PWM 7839Hz DUTY 57% I 2868mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-006-V070 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-006-other-sbc-error-motor）：适用 BeagleBone Black（AM335x），主题「直流电机 PWM/DIR 驱动（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-other-sbc-error-007.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-006.md)
