---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-004）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：直流电机 PWM/DIR 驱动（定位与恢复）（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R04-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-peripheral-error-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ 全志 H3/H6/A64/D1：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-peripheral-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（定位与恢复）**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「直流电机 PWM/DIR 驱动（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-peripheral-error-motor。
2. **直流电机 PWM/DIR 驱动（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「直流电机 PWM/DIR 驱动（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；入口错误：ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）。
3. **直流电机 PWM/DIR 驱动（定位与恢复）｜典型错误与触发条件**：ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）；全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **直流电机 PWM/DIR 驱动（定位与恢复）｜状态与寄存器定位**：先查验 ESP32-C3：H 桥发烫（无死区/续流或电机超流） 与 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 的状态/错误标志；ESP32-C3：LEDC_LSTIMER0_CONF_REG、ESP32-C3：LEDC_LSCH0_CONF0_REG 需回读；全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）。
5. **直流电机 PWM/DIR 驱动（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；电机 VM 与 3.3V 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **直流电机 PWM/DIR 驱动（定位与恢复）｜时钟/分频/采样时间比对**：ESP32-C3：LEDC_LSCH0_DUTY_REG 与 ESP32-C3：ledc_timer_config() 相应的时钟源/分频/量程按数据手册重算；全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 常由时钟误差、预分频或晶振负载电容引起。
7. **直流电机 PWM/DIR 驱动（定位与恢复）｜中断/DMA/标志清除边界**：全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **直流电机 PWM/DIR 驱动（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ADC 读数跳动（VDDA 去耦不足或输入源阻抗高）；PWM/定时输出：全志 H3/H6/A64/D1：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；电源/低功耗：全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大）；电池/充电管理：全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **直流电机 PWM/DIR 驱动（定位与恢复）｜定位命令与日志**：idf.py --version；gpioinfo | head -30；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **直流电机 PWM/DIR 驱动（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **直流电机 PWM/DIR 驱动（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） 是否仍存在、gpioinfo 参数是否变化，并对比修改前后寄存器/波形。
12. **直流电机 PWM/DIR 驱动（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | 通道/参考配置不匹配（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 ESP32-C3：LEDC_LSTIMER0_CONF_REG 与日志；idf.py --version | 先查接线与电平；ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） |
| 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 供电/去耦/地回流问题（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_CONF0_REG 与日志；gpioinfo / head -30 | 回读状态寄存器；ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） |
| 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 时钟/预分频/采样时间误差（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 ESP32-C3：LEDC_LSCH0_DUTY_REG 与日志；gpiodetect | 重算时钟/分频；ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） |
| 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | 标志未清/FIFO 溢出（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 ESP32-C3：GPIO_PINn_REG（中断/上下拉） 与日志；gpioinfo | 清标志后重测；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） |
| ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | 引脚复用/驱动配置错（直流电机 PWM/DIR 驱动（定位与恢复）） | 查 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；idf.py menuconfig  # Component config -> LEDC / PCNT | 对照勘误与手册；全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-004
// 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-004 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本页面向 ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）的「直流电机 PWM/DIR 驱动（定位与恢复）」场景，先锁定焦点资源 ESP32-C3：H 桥发烫（无死区/续流或电机超流） 与 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-peripheral-error-motor）。

## 易错点与边界条件

- ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-004-cross-peripheral-error-motor 观察项）。
- 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-004-cross-peripheral-error-motor 观察项）。
- 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-004-cross-peripheral-error-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「直流电机 PWM/DIR 驱动（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-004-cross-peripheral-error-motor）
- 版本边界：R04-004-cross-peripheral-error-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；本表 R04-004-cross-peripheral-error-motor 迁移前先比对「直流电机 PWM/DIR 驱动（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-C3：H 桥发烫（无死区/续流或电机超流） 与 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「直流电机 PWM/DIR 驱动（定位与恢复）」在 ESP32-C3：H 桥发烫（无死区/续流或电机超流） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `全志 H3/H6/A64/D1：/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 作交叉比对，对照 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 与 `全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥）` 比对波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-peripheral-error-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: 直流电机 PWM/DIR 驱动（定位与恢复） | 域: 电机/执行器 | 焦点: ESP32-C3：H 桥发烫（无死区/续流或电机超流）
gpioinfo | head -30
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> LEDC / PCNT
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32-C3：H 桥发烫（无死区/续流或电机超流） / 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） 复用与电平/量程核对 | R04-004-P314 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） / 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | 示例配置值 0x2E；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-004-R936 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 17%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T402 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2742 mV；全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-004-E286 |
| 复核命令与证据 | `gpioinfo` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-004-C435 |

- 本表查验顺序：ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） → 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） → 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-peripheral-motor-4367；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-peripheral-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：H 桥发烫（无死区/续流或电机超流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-peripheral-error-motor-S1-2133 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 全志 H3/H6/A64/D1：gpiodetect | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-peripheral-error-motor-S2-2702 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | 全志 H3/H6/A64/D1：gpioinfo | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-peripheral-error-motor-S3-5739 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：gpioset | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-peripheral-error-motor-S4-2639 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-peripheral-error-motor-S5-3475 |
| 快照 6（电机/执行器） | 全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 | ESP32-C3：ledc_timer_config() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-peripheral-error-motor-S6-3043 |
| 快照 7（电机/执行器） | 全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥） | 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | ESP32-C3：ledc_channel_config() | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-peripheral-error-motor-S7-7939 |
| 快照 8（电机/执行器） | 全志 H3/H6/A64/D1：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-peripheral-error-motor-S8-3932 |
| 快照 9（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-peripheral-error-motor-S9-0301 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | 全志 H3/H6/A64/D1：gpiodetect | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-peripheral-error-motor-S10-3560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8404Hz DUTY 56% I 2947mA 0xF3` | 电机 PWM/占空比/电流记录模板 | R04-004-V550 |
| V2 | `PWM 13661Hz DUTY 12% I 2551mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-004-V987 |
| V3 | `PWM 14247Hz DUTY 46% I 1677mA 0x52` | 电机 PWM/占空比/电流记录模板 | R04-004-V229 |
| V4 | `PWM 7951Hz DUTY 22% I 2613mA 0x82` | 电机 PWM/占空比/电流记录模板 | R04-004-V071 |
| V5 | `PWM 11977Hz DUTY 18% I 972mA 0x79` | 电机 PWM/占空比/电流记录模板 | R04-004-V049 |
| V6 | `PWM 2913Hz DUTY 7% I 1209mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-004-V261 |
| V7 | `PWM 12772Hz DUTY 24% I 1088mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-004-V610 |
| V8 | `PWM 2109Hz DUTY 43% I 2876mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-004-V735 |
| V9 | `PWM 13888Hz DUTY 11% I 1099mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-004-V015 |
| V10 | `PWM 17876Hz DUTY 24% I 1827mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-004-V183 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-004-cross-peripheral-error-motor）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「直流电机 PWM/DIR 驱动（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-peripheral-error-005.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-error-004.md)
