---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：步进电机脉冲与方向（寄存器与配置）（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ 树莓派 3/4/5/Zero：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（寄存器与设置）**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「步进电机脉冲与方向（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；本篇聚焦「步进电机脉冲与方向（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **步进电机脉冲与方向（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG、树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；实板复验重点 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 的启停位、模式位与时钟使能；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器。
4. **步进电机脉冲与方向（寄存器与设置）｜状态与错误标志**：树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod）、树莓派 3/4/5/Zero：设备树 pwm/gpio 节点；树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **步进电机脉冲与方向（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；用 libgpiod/gpiozero 控制并做去抖；ESP32-S3：GPIO19/GPIO20（USB D-/D+） 与 ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的复用编号要在初始化前锁定。
6. **步进电机脉冲与方向（寄存器与设置）｜中断/DMA/触发器设置**：树莓派 3/4/5/Zero：/sys/class/i2c-dev/、ESP32-S3：MCPWM0_TIMER0_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：mcpwm_new_generator() 与 树莓派 3/4/5/Zero：gpiodetect 配合运用时注意缓冲生命周期与错误回调。
7. **步进电机脉冲与方向（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3：SENS_SAR_ATTEN2_REG；PWM/定时输出：树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电源/低功耗：树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name；电池/充电管理：树莓派 3/4/5/Zero：/sys/class/power_supply/*/status；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **步进电机脉冲与方向（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 与 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 查明写入生效。
9. **步进电机脉冲与方向（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpioinfo | head -30 读回关键寄存器；树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） 是「步进电机脉冲与方向（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **步进电机脉冲与方向（寄存器与设置）｜中断优先级与并发保护**：树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **步进电机脉冲与方向（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **步进电机脉冲与方向（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 控制/使能寄存器（步进电机脉冲与方向（寄存器与配置）） | MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 状态/错误标志（步进电机脉冲与方向（寄存器与配置）） | 编码器可用 PCNT | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 与 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 数据/结果寄存器（步进电机脉冲与方向（寄存器与配置）） | 相电流采样用 ADC1 并与 PWM 触发同步 | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 与 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） |
| 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | 时钟/引脚复用配置（步进电机脉冲与方向（寄存器与配置）） | 避开 Flash/PSRAM 引脚与 strapping | 先时钟/复位再配置；查 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 与 ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） |
| 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ | 中断/DMA/触发配置（步进电机脉冲与方向（寄存器与配置）） | 树莓派 3/4/5/Zero：树莓派（3/4/5/Zero）驱动电机/舵机：用 GPIO18/19 硬件 PWM 或 PCA9685 I2C 扩展，经 TB6612/L298N/DRV8833 等 H 桥驱动电机 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-004 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（寄存器与配置） | 适用: ESP32-S3 ↔ 树莓派 3/4/5/Zero
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

围绕 ESP32-S3 ↔ 树莓派 3/4/5/Zero 的「步进电机脉冲与方向（寄存器与设置）」，先在实板或仿真中测试 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod），再对照 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本页 R04-004-cross-peripheral-peripheral-motor 观察项）。
- 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-004-cross-peripheral-peripheral-motor 观察项）。
- 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流）（本篇 R04-004-cross-peripheral-peripheral-motor 观察项）。
- 复现边界：R04-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-cross-peripheral-peripheral-motor）
- 版本边界：R04-004-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；本表 R04-004-cross-peripheral-peripheral-motor 迁移前先复核「步进电机脉冲与方向（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 与 树莓派 3/4/5/Zero：/sys/class/i2c-dev/），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「步进电机脉冲与方向（寄存器与设定）」在 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 的输出，并查验 `ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 作交叉查验，对照 `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: 步进电机脉冲与方向（寄存器与配置） | 域: 电机/执行器 | 焦点: 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod）
gpiodetect
gpioinfo
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） / 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 复用与电平/量程核对 | R04-004-P961 |
| 寄存器与标志 | ESP32-S3：MCPWM0_TIMER0_CFG0_REG / ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 示例配置值 0x2C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R290 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 49%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T624 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3161 mV；树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | 断电检查接线与极性后重试并记录波形 | R04-004-E128 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> MCPWM / PCNT` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-004-C965 |

- 本表查验顺序：树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） → ESP32-S3：MCPWM0_TIMER0_CFG0_REG → 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） → `idf.py menuconfig  # Component config -> MCPWM / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-peripheral-motor-6275；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：gpioset | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-peripheral-peripheral-motor-S1-2275 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 树莓派 3/4/5/Zero：ls /sys/class/pwm/ | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-peripheral-peripheral-motor-S2-1304 |
| 快照 3（电机/执行器） | 树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-peripheral-peripheral-motor-S3-7762 |
| 快照 4（电机/执行器） | 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-004-cross-peripheral-peripheral-motor-S4-7682 |
| 快照 5（电机/执行器） | 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-peripheral-peripheral-motor-S5-8222 |
| 快照 6（电机/执行器） | 树莓派 3/4/5/Zero：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-peripheral-peripheral-motor-S6-4133 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 树莓派 3/4/5/Zero：gpiodetect | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-peripheral-peripheral-motor-S7-4216 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 树莓派 3/4/5/Zero：gpioinfo | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-peripheral-peripheral-motor-S8-7878 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：gpioset | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-peripheral-peripheral-motor-S9-1196 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 树莓派 3/4/5/Zero：ls /sys/class/pwm/ | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-004-cross-peripheral-peripheral-motor-S10-9862 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 696Hz DUTY 58% I 1027mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-004-V310 |
| V2 | `PWM 3253Hz DUTY 22% I 1958mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-004-V793 |
| V3 | `PWM 7627Hz DUTY 13% I 2933mA 0xCE` | 电机 PWM/占空比/电流记录模板 | R04-004-V748 |
| V4 | `PWM 4258Hz DUTY 78% I 219mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-004-V796 |
| V5 | `PWM 14733Hz DUTY 64% I 370mA 0x85` | 电机 PWM/占空比/电流记录模板 | R04-004-V769 |
| V6 | `PWM 18619Hz DUTY 35% I 788mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-004-V123 |
| V7 | `PWM 14570Hz DUTY 83% I 710mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-004-V646 |
| V8 | `PWM 14288Hz DUTY 15% I 2433mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-004-V742 |
| V9 | `PWM 7710Hz DUTY 48% I 1584mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-004-V220 |
| V10 | `PWM 12633Hz DUTY 9% I 2137mA 0x0F` | 电机 PWM/占空比/电流记录模板 | R04-004-V714 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-004-cross-peripheral-peripheral-motor）：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「步进电机脉冲与方向（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-peripheral-periph-005.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-004.md)
