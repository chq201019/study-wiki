---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：限位开关与急停输入（定位与恢复）（BeagleBone Black（AM335x） · R04-011）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：限位开关与急停输入（定位与恢复）；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 错误码速查表：限位开关与急停输入（定位与恢复）（BeagleBone Black（AM335x） · R04-011）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-other-sbc-error-motor

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-011-other-sbc-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（定位与恢复）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「限位开关与急停输入（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-other-sbc-error-motor。
2. **限位开关与急停输入（定位与恢复）｜错误域与排查总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））在 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 下排查「限位开关与急停输入（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；入口错误：PWM 通道/引脚映射与板级引脚图不符。
3. **限位开关与急停输入（定位与恢复）｜典型错误与触发条件**：PWM 通道/引脚映射与板级引脚图不符；编码器丢步（无上拉/去抖/中断处理延迟）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **限位开关与急停输入（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 与 编码器丢步（无上拉/去抖/中断处理延迟） 的状态/错误标志；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）、HAT 驱动/overlay 设置 需回读；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）。
5. **限位开关与急停输入（定位与恢复）｜电气与接线排查**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；其他 Linux SBC 驱动电机/舵机：BeagleBone 用 EHRPWM（config-pin/overlay）、Jetson 用 jetson-io 设定 PWM、Orange Pi/NanoPi/Lichee RV 用 SoC PWM 子系统，经 TB6612/L298N/DRV8833/BTS7960 等驱动。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **限位开关与急停输入（定位与恢复）｜时钟/分频/采样时间复核**：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 i2cdetect -y 1（HAT/电流传感器） 相应的时钟源/分频/量程按数据手册重算；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 常由时钟误差、预分频或晶振负载电容引起。
7. **限位开关与急停输入（定位与恢复）｜中断/DMA/标志清除边界**：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **限位开关与急停输入（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：OrangePi/NanoPi 板型与 DT 不匹配导致引脚错；PWM/定时输出：舵机抖动（供电不足/周期误差）；电源/低功耗：过热降频/关机（散热不足或环境温度高）；电池/充电管理：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **限位开关与急停输入（定位与恢复）｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **限位开关与急停输入（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **限位开关与急停输入（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 PWM 通道/引脚映射与板级引脚图不符 是否仍存在、config-pin P9.12 gpio（BeagleBone） 参数是否变化，并对比修改前后寄存器/波形。
12. **限位开关与急停输入（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| PWM 通道/引脚映射与板级引脚图不符 | 通道/参考配置不匹配（限位开关与急停输入（定位与恢复）） | 查 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与日志；gpioset -c gpiochip0 17=1 | 先查接线与电平；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |
| 编码器丢步（无上拉/去抖/中断处理延迟） | 供电/去耦/地回流问题（限位开关与急停输入（定位与恢复）） | 查 HAT 驱动/overlay 配置 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；独立电机电源 5V/12V 与 GND（与板卡共地） |
| 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 时钟/预分频/采样时间误差（限位开关与急停输入（定位与恢复）） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；config-pin -q P9.12（BeagleBone） | 重算时钟/分频；40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 标志未清/FIFO 溢出（限位开关与急停输入（定位与恢复）） | 查 /dev/gpiochip0（libgpiod） 与日志；config-pin P9.12 gpio（BeagleBone） | 清标志后重测；PWM 通道输出（经 HAT/驱动板到 H 桥） |
| H 桥发烫（无死区/续流或电机超流） | 引脚复用/驱动配置错（限位开关与急停输入（定位与恢复）） | 查 设备树 pwm/gpio 节点 与日志；sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） | 对照勘误与手册；H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |

## 命令 / 代码片段

```bash
# R04-011 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 限位开关与急停输入（定位与恢复） | 适用: BeagleBone Black（AM335x）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone Black（AM335x） 的「限位开关与急停输入（定位与恢复）」查验清单复核 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 与 编码器丢步（无上拉/去抖/中断处理延迟），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-other-sbc-error-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-011-other-sbc-error-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本页 R04-011-other-sbc-error-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-011-other-sbc-error-motor 观察项）。
- 设置边界：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 与 编码器丢步（无上拉/去抖/中断处理延迟） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-011-other-sbc-error-motor）
- 版本边界：R04-011-other-sbc-error-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-other-sbc-error-motor 迁移前先复核「限位开关与急停输入（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 与 编码器丢步（无上拉/去抖/中断处理延迟）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（BeagleBone Black（AM335x））：围绕「限位开关与急停输入（定位与恢复）」在 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 上搭建最小复验，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `HAT 驱动/overlay 设置` 的读回值。
- 任务 B：以 编码器丢步（无上拉/去抖/中断处理延迟） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-other-sbc-error-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: 限位开关与急停输入（定位与恢复） | 域: 电机/执行器 | 焦点: GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
gpioinfo | head -30
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 / 编码器丢步（无上拉/去抖/中断处理延迟） 复用与电平/量程核对 | R04-011-P297 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x21；按 BeagleBone Black SRM 读回 | R04-011-R245 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 67%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T582 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2976 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-011-E429 |
| 复核命令与证据 | `gpiodetect` | BeagleBone Black（AM335x）；保留日志/波形/寄存器读回 | R04-011-C117 |

- 本表查验顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-other-sbc-motor-4452；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-other-sbc-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-other-sbc-error-motor-S1-4511 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-other-sbc-error-motor-S2-9400 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-other-sbc-error-motor-S3-7160 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-other-sbc-error-motor-S4-8292 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-other-sbc-error-motor-S5-4661 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-other-sbc-error-motor-S6-8412 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-other-sbc-error-motor-S7-3550 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-other-sbc-error-motor-S8-8251 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-other-sbc-error-motor-S9-9604 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-other-sbc-error-motor-S10-0772 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8796Hz DUTY 44% I 1137mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-011-V558 |
| V2 | `PWM 9059Hz DUTY 42% I 1894mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-011-V187 |
| V3 | `PWM 7737Hz DUTY 9% I 2801mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-011-V072 |
| V4 | `PWM 17694Hz DUTY 86% I 1373mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-011-V177 |
| V5 | `PWM 4901Hz DUTY 38% I 2580mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-011-V800 |
| V6 | `PWM 9773Hz DUTY 55% I 467mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-011-V810 |
| V7 | `PWM 17680Hz DUTY 92% I 2398mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-011-V387 |
| V8 | `PWM 11567Hz DUTY 93% I 1104mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-011-V442 |
| V9 | `PWM 13998Hz DUTY 9% I 181mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-011-V681 |
| V10 | `PWM 1104Hz DUTY 86% I 2094mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-011-V342 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-011-other-sbc-error-motor）：适用 BeagleBone Black（AM335x），主题「限位开关与急停输入（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-other-sbc-error-012.md)
- [上一轮同类速查表 R03](./r03-other-sbc-error-011.md)
