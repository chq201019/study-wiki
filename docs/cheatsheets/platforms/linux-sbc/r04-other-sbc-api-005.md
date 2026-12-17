---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：限位开关与急停输入（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：限位开关与急停输入（API 与寄存器）；适用 Lichee RV Dock / MangoPi MQ-Pro（D1） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/other-sbc"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Lichee RV Dock / MangoPi MQ-Pro（D1） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson API 对照速查表：限位开关与急停输入（API 与寄存器）（Lichee RV Dock / MangoPi MQ-Pro（D1） · R04-005）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Lichee RV Dock / MangoPi MQ-Pro（D1））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-other-sbc-api-motor

## 适用范围与版本

- 适用型号：Lichee RV Dock / MangoPi MQ-Pro（D1）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-005-other-sbc-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（API 与寄存器）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Lichee RV Dock / MangoPi MQ-Pro（D1））以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「限位开关与急停输入（API 与寄存器）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-other-sbc-api-motor。
2. **限位开关与急停输入（API 与寄存器）｜API 体系与版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Lichee RV Dock / MangoPi MQ-Pro（D1））运用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；BeagleBone Black SRM。本表聚焦「限位开关与急停输入（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **限位开关与急停输入（API 与寄存器）｜初始化与引脚设定 API**：ls /sys/class/pwm/、i2cdetect -y 1（HAT/电流传感器）；配合 /sys/class/i2c-dev/ 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **限位开关与急停输入（API 与寄存器）｜采样/输出/读写 API**：systemctl status / dmesg 查看驱动、gpiodetect；量产签核前复核 systemctl status / dmesg 查看驱动 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **限位开关与急停输入（API 与寄存器）｜寄存器与 API 对照**：/sys/class/i2c-dev/、PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）、HAT 驱动/overlay 设置 分别相应控制/状态/数据路径；GPIO 不可直驱电机。
6. **限位开关与急停输入（API 与寄存器）｜回调/中断/错误处理 API**：gpioinfo、gpioset；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **限位开关与急停输入（API 与寄存器）｜超时、重试与故障恢复 API**：PWM 通道/引脚映射与板级引脚图不符；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **限位开关与急停输入（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；PWM/定时输出：i2cdetect -y 1 查找 PCA9685；电源/低功耗：rtcwake -m mem -s 60；电池/充电管理：cat /sys/class/power_supply/*/capacity；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **限位开关与急停输入（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **限位开关与急停输入（API 与寄存器）｜调试与复验 API 用法**：dtc -I fs -O dts /proc/device-tree > board.dts；gpioinfo | head -30；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **限位开关与急停输入（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **限位开关与急停输入（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档 与 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 限位开关与急停输入（API 与寄存器） 功能 1 | `ls /sys/class/pwm/` | `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）`（错误：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 编码器/限位输入（GPIO + libgpiod 中断） |
| 限位开关与急停输入（API 与寄存器） 功能 2 | `i2cdetect -y 1（HAT/电流传感器）` | `HAT 驱动/overlay 配置`（错误：PWM 通道/引脚映射与板级引脚图不符） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） |
| 限位开关与急停输入（API 与寄存器） 功能 3 | `systemctl status / dmesg 查看驱动` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：编码器丢步（无上拉/去抖/中断处理延迟）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 独立电机电源 5V/12V 与 GND（与板卡共地） |
| 限位开关与急停输入（API 与寄存器） 功能 4 | `gpiodetect` | `/dev/gpiochip0（libgpiod）`（错误：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |
| 限位开关与急停输入（API 与寄存器） 功能 5 | `gpioinfo` | `设备树 pwm/gpio 节点`（错误：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；注意初始化顺序与返回码；焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） |

## 命令 / 代码片段

```bash
# R04-005 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电机/执行器 | 核验日期 2026-12-16
# 主题: 限位开关与急停输入（API 与寄存器） | 适用: Lichee RV Dock / MangoPi MQ-Pro（D1）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「限位开关与急停输入（API 与寄存器）」，先在实板或仿真中复验 systemctl status / dmesg 查看驱动，再对照 gpioinfo 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-other-sbc-api-motor）。

## 易错点与边界条件

- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-005-other-sbc-api-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-005-other-sbc-api-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本页 R04-005-other-sbc-api-motor 观察项）。
- 复现边界：R04-005 的结论以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-other-sbc-api-motor）
- 版本边界：R04-005-other-sbc-api-motor 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-005-other-sbc-api-motor 迁移前先比对「限位开关与急停输入（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 systemctl status / dmesg 查看驱动 与 gpioinfo），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（Lichee RV Dock / MangoPi MQ-Pro（D1））：围绕「限位开关与急停输入（API 与寄存器）」在 systemctl status / dmesg 查看驱动 上搭建最小复验，记录 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 的输出，并复核 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 的读回值。
- 任务 B：以 gpioinfo 作交叉比对，对照 `HAT 驱动/overlay 设置` 与 `H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突」边界场景，按本篇定位步骤排查并用 `gpioinfo / head -30` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Lichee RV Dock / MangoPi MQ-Pro（D1）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-other-sbc-api-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Lichee RV Dock / MangoPi MQ-Pro（D1）
# 主题: 限位开关与急停输入（API 与寄存器） | 域: 电机/执行器 | 焦点: systemctl status / dmesg 查看驱动
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | systemctl status / dmesg 查看驱动 / gpioinfo 复用与电平/量程核对 | R04-005-P444 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm/gpio 节点 | 示例配置值 0x18；按 BeagleBone Black SRM 读回 | R04-005-R980 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 16%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T953 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3246 mV；PWM 通道/引脚映射与板级引脚图不符 | 断电检查接线与极性后重试并记录波形 | R04-005-E002 |
| 复核命令与证据 | `config-pin -q P9.12（BeagleBone）` | Lichee RV Dock / MangoPi MQ-Pro（D1）；保留日志/波形/寄存器读回 | R04-005-C775 |

- 本表复核顺序：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → PWM 通道/引脚映射与板级引脚图不符 → `config-pin -q P9.12（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-other-sbc-motor-2222；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-other-sbc-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 systemctl status / dmesg 查看驱动。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-005-other-sbc-api-motor-S1-3579 |
| 快照 2（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-other-sbc-api-motor-S2-6197 |
| 快照 3（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-other-sbc-api-motor-S3-6203 |
| 快照 4（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-other-sbc-api-motor-S4-8489 |
| 快照 5（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-005-other-sbc-api-motor-S5-6569 |
| 快照 6（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-005-other-sbc-api-motor-S6-7596 |
| 快照 7（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-005-other-sbc-api-motor-S7-7431 |
| 快照 8（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-other-sbc-api-motor-S8-5689 |
| 快照 9（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-other-sbc-api-motor-S9-2507 |
| 快照 10（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-other-sbc-api-motor-S10-0853 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 6214Hz DUTY 72% I 2927mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-005-V609 |
| V2 | `PWM 3927Hz DUTY 92% I 1531mA 0xA6` | 电机 PWM/占空比/电流记录模板 | R04-005-V271 |
| V3 | `PWM 8627Hz DUTY 86% I 2642mA 0x3E` | 电机 PWM/占空比/电流记录模板 | R04-005-V448 |
| V4 | `PWM 10331Hz DUTY 77% I 1077mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-005-V274 |
| V5 | `PWM 17642Hz DUTY 22% I 997mA 0x2E` | 电机 PWM/占空比/电流记录模板 | R04-005-V144 |
| V6 | `PWM 19477Hz DUTY 22% I 2203mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-005-V284 |
| V7 | `PWM 10297Hz DUTY 38% I 1181mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-005-V582 |
| V8 | `PWM 11903Hz DUTY 86% I 1153mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-005-V907 |
| V9 | `PWM 881Hz DUTY 88% I 1077mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-005-V647 |
| V10 | `PWM 6553Hz DUTY 92% I 832mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-005-V048 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-005-other-sbc-api-motor）：适用 Lichee RV Dock / MangoPi MQ-Pro（D1），主题「限位开关与急停输入（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-other-sbc-api-006.md)
- [上一轮同类速查表 R03](./r03-other-sbc-api-005.md)
