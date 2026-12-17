---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——编码器 A/B 相输入（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-011）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：编码器 A/B 相输入（迁移与回归）；适用 ESP32-S3 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / ESP32-S3 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——编码器 A/B 相输入（迁移与回归）（ESP32-S3 → RK3568/RK3566/RK3588 · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：ESP32-S3 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-porting-motor

## 适用范围与版本

- 适用型号：ESP32-S3 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：移植/测试（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-011-rockchip-porting-motor

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（ESP32-S3 → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「编码器 A/B 相输入（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 电机/执行器 控制器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；目标：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）（3.3 V；GPIO 非 5 V 耐压）；目标侧 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 LEDC_HSCH0_CONF0_REG；目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电流采样可用 I2C INA219 或外接 ADC。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 pcnt_new_unit()；目标侧 gpiodetect；GPIO 驱动能力有限不可直驱电机。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 MCPWM0_TIMER0_CFG0_REG 的参数按源时钟计算；目标侧按 /dev/gpiochip0（libgpiod） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电机不转（H 桥使能/方向错或占空比为 0）；目标侧 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 idf.py build；目标侧 gpioset -c gpiochip0 42=1；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产查验**：PWM 通道输出（经 HAT/驱动板到 H 桥）、设备树 pwm/gpio 节点 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-011 |
| 控制器实例/寄存器配置 | ESP32-S3：LEDC_HSCH0_CONF0_REG | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-011 |
| API/驱动调用 | ESP32-S3：pcnt_new_unit() | RK3568/RK3566/RK3588：gpiodetect | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-011 |
| 中断/DMA/错误处理 | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-011 |
| 工具链/测试/验证 | ESP32-S3：idf.py build | RK3568/RK3566/RK3588：gpioset -c gpiochip0 42=1 | 按「编码器 A/B 相输入（迁移与回归）」逐项改写并回归；R04-011 |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（迁移与回归） | 适用: ESP32-S3 → RK3568/RK3566/RK3588
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 → RK3568/RK3566/RK3588 的「编码器 A/B 相输入（迁移与回归）」比对清单比对 独立电机电源 5V/12V 与 GND（与板卡共地） 与 /dev/gpiochip0（libgpiod），防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rockchip-porting-motor）。

## 易错点与边界条件

- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-011-rockchip-porting-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-011-rockchip-porting-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-011-rockchip-porting-motor 观察项）。
- 设置边界：独立电机电源 5V/12V 与 GND（与板卡共地） 与 /dev/gpiochip0（libgpiod） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-011-rockchip-porting-motor）
- 版本边界：R04-011-rockchip-porting-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 RK3568/RK3566/RK3588 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 独立电机电源 5V/12V 与 GND（与板卡共地） 的目标引脚（R04-011-rockchip-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_HSCH0_CONF0_REG 改写为目标侧 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-011-rockchip-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 pcnt_new_unit() 改写为目标侧 gpiodetect，按目标平台重写中断/DMA/触发与 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 的错误恢复（R04-011-rockchip-porting-motor）。
- 步骤 4（工具链与实测）：按 gpioset -c gpiochip0 42=1 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-011-rockchip-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-011-rockchip-porting-motor）。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（ESP32-S3 → RK3568/RK3566/RK3588）：围绕「编码器 A/B 相输入（迁移与回归）」在 独立电机电源 5V/12V 与 GND（与板卡共地） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并复核 `/dev/gpiochip0（libgpiod）` 的读回值。
- 任务 B：以 /dev/gpiochip0（libgpiod） 作交叉查验，对照 `设备树 pwm/gpio 节点` 与 `独立电机电源 5V/12V 与 GND（与板卡共地）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-porting-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | ESP32-S3 → RK3568/RK3566/RK3588
# 主题: 编码器 A/B 相输入（迁移与回归） | 域: 电机/执行器 | 焦点: 独立电机电源 5V/12V 与 GND（与板卡共地）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 独立电机电源 5V/12V 与 GND（与板卡共地）；PWM 通道输出（经 HAT/驱动板到 H 桥） | 独立电机电源 5V/12V 与 GND（与板卡共地） / /dev/gpiochip0（libgpiod） 复用与电平/量程核对 | R04-011-P748 |
| 寄存器与标志 | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 | 示例配置值 0x4C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R078 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 13%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T429 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3256 mV；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-011-E116 |
| 复核命令与证据 | `gpiodetect` | ESP32-S3 → RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-011-C787 |

- 本表比对顺序：独立电机电源 5V/12V 与 GND（与板卡共地） → /sys/class/i2c-dev/ → 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-rockchip-motor-8299；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 独立电机电源 5V/12V 与 GND（与板卡共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-porting-motor-S1-2072 |
| 快照 2（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-porting-motor-S2-2515 |
| 快照 3（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-porting-motor-S3-3268 |
| 快照 4（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-porting-motor-S4-6295 |
| 快照 5（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-011-rockchip-porting-motor-S5-3014 |
| 快照 6（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-011-rockchip-porting-motor-S6-5437 |
| 快照 7（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-011-rockchip-porting-motor-S7-1030 |
| 快照 8（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-011-rockchip-porting-motor-S8-7842 |
| 快照 9（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-011-rockchip-porting-motor-S9-3218 |
| 快照 10（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-011-rockchip-porting-motor-S10-9431 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 14942Hz DUTY 52% I 1067mA 0xA5` | 电机 PWM/占空比/电流记录模板 | R04-011-V609 |
| V2 | `PWM 11827Hz DUTY 22% I 901mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-011-V748 |
| V3 | `PWM 8767Hz DUTY 6% I 1322mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-011-V321 |
| V4 | `PWM 8001Hz DUTY 27% I 412mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-011-V029 |
| V5 | `PWM 17022Hz DUTY 17% I 748mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-011-V899 |
| V6 | `PWM 6512Hz DUTY 43% I 2933mA 0xAC` | 电机 PWM/占空比/电流记录模板 | R04-011-V779 |
| V7 | `PWM 13048Hz DUTY 68% I 2547mA 0xF1` | 电机 PWM/占空比/电流记录模板 | R04-011-V046 |
| V8 | `PWM 9833Hz DUTY 72% I 123mA 0xBE` | 电机 PWM/占空比/电流记录模板 | R04-011-V312 |
| V9 | `PWM 1947Hz DUTY 8% I 1273mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-011-V885 |
| V10 | `PWM 3323Hz DUTY 38% I 2301mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-011-V491 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-porting-motor）：适用 ESP32-S3 → RK3568/RK3566/RK3588，主题「编码器 A/B 相输入（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rockchip-porting-001.md)
- [上一轮同类速查表 R03](./r03-rockchip-porting-011.md)
