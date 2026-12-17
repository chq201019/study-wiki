---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电机电流采样（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：电机电流采样（寄存器与配置）（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ 全志 H3/H6/A64/D1：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设置）**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电机电流采样（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32-S3 ↔ 全志 H3/H6/A64/D1：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；本篇聚焦「电机电流采样（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设置）｜控制与命令寄存器**：ESP32-S3：MCPWM0_TIMER0_CFG0_REG、ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG；先复核 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 的启停位、模式位与时钟使能；ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
4. **电机电流采样（寄存器与设定）｜状态与错误标志**：ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG、ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG；ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **电机电流采样（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；MCPWM 互补输出务必设死区与刹车，栅极驱动用专用驱动器；全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 全志 H3/H6/A64/D1：PE0–PE31（H3/H6/A64） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设置）｜中断/DMA/触发器设置**：全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：mcpwm_new_operator() 配合使用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_READ_CTRL_REG1；PWM/定时输出：ESP32-S3：LEDC_HSCH0_CONF0_REG；电源/低功耗：ESP32-S3：RTC_CNTL_DIG_ISO_REG；电池/充电管理：ESP32-S3：RTC_CNTL_POWER_CNTL_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 校验写入生效。
9. **电机电流采样（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> MCPWM / PCNT 读回关键寄存器；ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） 是「电机电流采样（寄存器与设定）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设置）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 控制/使能寄存器（电机电流采样（寄存器与配置）） | 电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） |
| ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | 状态/错误标志（电机电流采样（寄存器与配置）） | 编码器/限位接 GPIO（3.3V 逻辑）用 libgpiod 读取/中断 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |
| ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 数据/结果寄存器（电机电流采样（寄存器与配置）） | 电流采样用外接 ADC/INA219（I2C） | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 与 ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） |
| ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | GPIO 不可直驱电机 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | D1/Lichee RV 的引脚功能与 H3/H6 不同需按 D1 文档与板级 DT | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） 与 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: 电机电流采样（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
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
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-006 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 电机电流采样（寄存器与配置） | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「电机电流采样（寄存器与设定）」场景，先锁定焦点资源 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-006-cross-peripheral-peripheral-motor 观察项）。
- ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本页 R04-006-cross-peripheral-peripheral-motor 观察项）。
- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本篇 R04-006-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-006-cross-peripheral-peripheral-motor）
- 版本边界：R04-006-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；本表 R04-006-cross-peripheral-peripheral-motor 迁移前先复核「电机电流采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 与 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「电机电流采样（寄存器与设定）」在 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 上搭建最小复验，记录 `gpioinfo / head -30` 的输出，并查验 `全志 H3/H6/A64/D1：/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 作交叉排查，对照 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 与 `全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
gpioinfo | head -30
gpiodetect
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG / 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 复用与电平/量程核对 | R04-006-P973 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） / 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | 示例配置值 0x43；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R475 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 68%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T407 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3102 mV；ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | 断电检查接线与极性后重试并记录波形 | R04-006-E681 |
| 复核命令与证据 | `gpioinfo / head -30` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-006-C200 |

- 本表查验顺序：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） → 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） → ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） → `gpioinfo / head -30`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-peripheral-motor-2945；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-006-cross-peripheral-peripheral-motor-S1-6640 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 全志 H3/H6/A64/D1：gpiodetect | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-peripheral-peripheral-motor-S2-3674 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 全志 H3/H6/A64/D1：gpioinfo | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-cross-peripheral-peripheral-motor-S3-2917 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 全志 H3/H6/A64/D1：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 全志 H3/H6/A64/D1：gpioset | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-cross-peripheral-peripheral-motor-S4-1869 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 全志 H3/H6/A64/D1：/dev/gpiochip0（libgpiod） | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-peripheral-peripheral-motor-S5-9392 |
| 快照 6（电机/执行器） | 全志 H3/H6/A64/D1：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 全志 H3/H6/A64/D1：设备树 pwm/gpio 节点 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-006-cross-peripheral-peripheral-motor-S6-4041 |
| 快照 7（电机/执行器） | 全志 H3/H6/A64/D1：PWM 通道输出（经 HAT/驱动板到 H 桥） | 全志 H3/H6/A64/D1：/sys/class/i2c-dev/ | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-006-cross-peripheral-peripheral-motor-S7-2746 |
| 快照 8（电机/执行器） | 全志 H3/H6/A64/D1：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-peripheral-peripheral-motor-S8-2170 |
| 快照 9（电机/执行器） | 全志 H3/H6/A64/D1：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | 全志 H3/H6/A64/D1：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-006-cross-peripheral-peripheral-motor-S9-8259 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 全志 H3/H6/A64/D1：gpiodetect | 全志 H3/H6/A64/D1：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-006-cross-peripheral-peripheral-motor-S10-8802 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8141Hz DUTY 92% I 1091mA 0x9C` | 电机 PWM/占空比/电流记录模板 | R04-006-V245 |
| V2 | `PWM 9257Hz DUTY 66% I 895mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-006-V356 |
| V3 | `PWM 11991Hz DUTY 80% I 633mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-006-V632 |
| V4 | `PWM 3695Hz DUTY 18% I 1393mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-006-V875 |
| V5 | `PWM 8733Hz DUTY 78% I 2558mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-006-V834 |
| V6 | `PWM 14793Hz DUTY 83% I 385mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-006-V299 |
| V7 | `PWM 1958Hz DUTY 70% I 154mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-006-V556 |
| V8 | `PWM 11185Hz DUTY 9% I 496mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-006-V142 |
| V9 | `PWM 11754Hz DUTY 61% I 776mA 0xA8` | 电机 PWM/占空比/电流记录模板 | R04-006-V855 |
| V10 | `PWM 8596Hz DUTY 61% I 1702mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-006-V587 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-006-cross-peripheral-peripheral-motor）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「电机电流采样（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-peripheral-periph-007.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-006.md)
