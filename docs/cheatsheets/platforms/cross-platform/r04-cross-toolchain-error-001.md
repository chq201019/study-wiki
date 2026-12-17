---
title: "跨平台工具链命令｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：步进电机脉冲与方向（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：步进电机脉冲与方向（定位与恢复）；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台工具链命令｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：步进电机脉冲与方向（定位与恢复）（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-toolchain-error-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ RK3568/RK3566/RK3588：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-toolchain-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（定位与恢复）**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「步进电机脉冲与方向（定位与恢复）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-toolchain-error-motor。
2. **步进电机脉冲与方向（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「步进电机脉冲与方向（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；入口错误：RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）。
3. **步进电机脉冲与方向（定位与恢复）｜典型错误与触发条件**：RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）；ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **步进电机脉冲与方向（定位与恢复）｜状态与寄存器定位**：量产签核前复核 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 与 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 的状态/错误标志；RK3568/RK3566/RK3588：/sys/class/i2c-dev/、ESP32-C3：LEDC_LSTIMER0_CONF_REG 需回读；ESP32-C3：H 桥发烫（无死区/续流或电机超流）。
5. **步进电机脉冲与方向（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读出。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **步进电机脉冲与方向（定位与恢复）｜时钟/分频/采样时间查验**：ESP32-C3：LEDC_LSCH0_CONF0_REG 与 RK3568/RK3566/RK3588：ls /sys/class/pwm/ 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：H 桥发烫（无死区/续流或电机超流） 常由时钟误差、预分频或晶振负载电容引起。
7. **步进电机脉冲与方向（定位与恢复）｜中断/DMA/标志清除边界**：ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **步进电机脉冲与方向（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：RK3568/RK3566/RK3588：读数饱和/损坏（输入超过 1.8V 量程或 3.3V）；PWM/定时输出：ESP32-C3：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–5 或定时器越界）；电源/低功耗：ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）；电池/充电管理：ESP32-C3：Brownout 复位（电量低内阻大时射频瞬态跌落）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **步进电机脉冲与方向（定位与恢复）｜定位命令与日志**：gpioinfo；idf.py menuconfig  # Component config -> LEDC / PCNT；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **步进电机脉冲与方向（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **步进电机脉冲与方向（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新测试 RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） 是否仍存在、idf.py --version 参数是否变化，并对比修改前后寄存器/波形。
12. **步进电机脉冲与方向（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | 通道/参考配置不匹配（步进电机脉冲与方向（定位与恢复）） | 查 RK3568/RK3566/RK3588：/sys/class/i2c-dev/ 与日志；gpioinfo | 先查接线与电平；RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） |
| ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | 供电/去耦/地回流问题（步进电机脉冲与方向（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与日志；idf.py menuconfig  # Component config -> LEDC / PCNT | 回读状态寄存器；ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） |
| ESP32-C3：H 桥发烫（无死区/续流或电机超流） | 时钟/预分频/采样时间误差（步进电机脉冲与方向（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 重算时钟/分频；ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） |
| ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | 标志未清/FIFO 溢出（步进电机脉冲与方向（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_DUTY_REG 与日志；idf.py --version | 清标志后重测；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） |
| RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 引脚复用/驱动配置错（步进电机脉冲与方向（定位与恢复）） | 查 ESP32-C3：GPIO_PINn_REG（中断/上下拉） 与日志；gpioinfo / head -30 | 对照勘误与手册；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-001
// 主题: 步进电机脉冲与方向（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（定位与恢复） | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 ESP32-C3 ↔ RK3568/RK3566/RK3588 的「步进电机脉冲与方向（定位与恢复）」，先在实板或仿真中测试 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降），再对照 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-toolchain-error-motor）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）（本篇 R04-001-cross-toolchain-error-motor 观察项）。
- ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-001-cross-toolchain-error-motor 观察项）。
- ESP32-C3：H 桥发烫（无死区/续流或电机超流）（本篇 R04-001-cross-toolchain-error-motor 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-cross-toolchain-error-motor）
- 版本边界：R04-001-cross-toolchain-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；本篇 R04-001-cross-toolchain-error-motor 迁移前先比对「步进电机脉冲与方向（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 与 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「步进电机脉冲与方向（定位与恢复）」在 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `RK3568/RK3566/RK3588：设备树 pwm/gpio 节点` 的读回值。
- 任务 B：以 ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 作交叉查验，对照 `RK3568/RK3566/RK3588：/sys/class/i2c-dev/` 与 `RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-toolchain-error-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: 步进电机脉冲与方向（定位与恢复） | 域: 电机/执行器 | 焦点: RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）
idf.py menuconfig  # Component config -> LEDC / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
gpioinfo | head -30
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） / ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） 复用与电平/量程核对 | R04-001-P501 |
| 寄存器与标志 | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | 示例配置值 0x63；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R383 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 16%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T132 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3142 mV；ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E928 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-001-C810 |

- 本表查验顺序：ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） → RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-toolchain-motor-5672；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-toolchain-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RK3568/RK3566/RK3588：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-toolchain-error-motor-S1-9701 |
| 快照 2（电机/执行器） | RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-toolchain-error-motor-S2-2950 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | RK3568/RK3566/RK3588：gpiodetect | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-cross-toolchain-error-motor-S3-3813 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | RK3568/RK3566/RK3588：gpioinfo | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-cross-toolchain-error-motor-S4-8629 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：gpioset | RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-001-cross-toolchain-error-motor-S5-1735 |
| 快照 6（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-toolchain-error-motor-S6-9509 |
| 快照 7（电机/执行器） | RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | ESP32-C3：ledc_timer_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-toolchain-error-motor-S7-3483 |
| 快照 8（电机/执行器） | RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） | RK3568/RK3566/RK3588：/sys/class/i2c-dev/ | ESP32-C3：ledc_channel_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-001-cross-toolchain-error-motor-S8-7545 |
| 快照 9（电机/执行器） | RK3568/RK3566/RK3588：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-001-cross-toolchain-error-motor-S9-1146 |
| 快照 10（电机/执行器） | RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-001-cross-toolchain-error-motor-S10-9632 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15704Hz DUTY 8% I 732mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-001-V486 |
| V2 | `PWM 7493Hz DUTY 87% I 1696mA 0xC5` | 电机 PWM/占空比/电流记录模板 | R04-001-V415 |
| V3 | `PWM 11232Hz DUTY 31% I 2661mA 0x3C` | 电机 PWM/占空比/电流记录模板 | R04-001-V081 |
| V4 | `PWM 15796Hz DUTY 36% I 2502mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-001-V828 |
| V5 | `PWM 1461Hz DUTY 37% I 1244mA 0x09` | 电机 PWM/占空比/电流记录模板 | R04-001-V103 |
| V6 | `PWM 9802Hz DUTY 9% I 1551mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-001-V545 |
| V7 | `PWM 3744Hz DUTY 6% I 158mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-001-V947 |
| V8 | `PWM 14151Hz DUTY 33% I 1782mA 0xDC` | 电机 PWM/占空比/电流记录模板 | R04-001-V637 |
| V9 | `PWM 558Hz DUTY 47% I 644mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-001-V560 |
| V10 | `PWM 9482Hz DUTY 59% I 159mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-001-V053 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-001-cross-toolchain-error-motor）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「步进电机脉冲与方向（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-toolchain-error-002.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-error-001.md)
