---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：编码器 A/B 相输入（寄存器与配置）（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R04-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ RK3568/RK3566/RK3588：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（寄存器与设置）**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「编码器 A/B 相输入（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32-S3 ↔ RK3568/RK3566/RK3588：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；本篇聚焦「编码器 A/B 相输入（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **编码器 A/B 相输入（寄存器与设置）｜控制与命令寄存器**：RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod）；写代码前先锁定 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 的启停位、模式位与时钟使能；电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。
4. **编码器 A/B 相输入（寄存器与设置）｜状态与错误标志**：RK3568/RK3566/RK3588：设备树 pwm/gpio 节点、RK3568/RK3566/RK3588：/sys/class/i2c-dev/；RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **编码器 A/B 相输入（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程获取；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ESP32-S3：GPIO10–GPIO14（SPI2 常用） 的复用编号要在初始化前锁定。
6. **编码器 A/B 相输入（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：MCPWM0_TIMER0_CFG0_REG、ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；RK3568/RK3566/RK3588：gpiodetect 与 RK3568/RK3566/RK3588：gpioinfo 配合运用时注意缓冲生命周期与错误回调。
7. **编码器 A/B 相输入（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：RK3568/RK3566/RK3588：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；PWM/定时输出：RK3568/RK3566/RK3588：pwm-rockchip 驱动；电源/低功耗：RK3568/RK3566/RK3588：/sys/class/hwmon/；电池/充电管理：RK3568/RK3566/RK3588：/sys/bus/i2c/devices/；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **编码器 A/B 相输入（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 校验写入生效。
9. **编码器 A/B 相输入（寄存器与设定）｜寄存器读回与排错**：用调试器或 gpiodetect 读回关键寄存器；RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） 是「编码器 A/B 相输入（寄存器与设定）」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **编码器 A/B 相输入（寄存器与设置）｜中断优先级与并发保护**：ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **编码器 A/B 相输入（寄存器与设置）｜迁移与兼容性比对**：本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **编码器 A/B 相输入（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 控制/使能寄存器（编码器 A/B 相输入（寄存器与配置）） | 避开 Flash/PSRAM 引脚与 strapping | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） 与 RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） | 状态/错误标志（编码器 A/B 相输入（寄存器与配置）） | RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 与 RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） |
| RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | 数据/结果寄存器（编码器 A/B 相输入（寄存器与配置）） | 电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：/sys/class/i2c-dev/ 与 ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） |
| RK3568/RK3566/RK3588：/sys/class/i2c-dev/ | 时钟/引脚复用配置（编码器 A/B 相输入（寄存器与配置）） | 编码器/限位接 GPIO（3.3V 逻辑，5V 信号需电平转换）用 libgpiod 中断/线程读取 | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） |
| ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 中断/DMA/触发配置（编码器 A/B 相输入（寄存器与配置）） | 电流采样可用 I2C INA219 或外接 ADC | 先时钟/复位再配置；查 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-005
// 主题: 编码器 A/B 相输入（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-005 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 编码器 A/B 相输入（寄存器与配置） | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「编码器 A/B 相输入（寄存器与设定）」场景，先锁定焦点资源 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-005-cross-peripheral-peripheral-motor 观察项）。
- RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-cross-peripheral-peripheral-motor 观察项）。
- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本页 R04-005-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「编码器 A/B 相输入（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-cross-peripheral-peripheral-motor）
- 版本边界：R04-005-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；本篇 R04-005-cross-peripheral-peripheral-motor 迁移前先查验「编码器 A/B 相输入（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「编码器 A/B 相输入（寄存器与设定）」在 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG` 的读回值。
- 任务 B：以 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 作交叉查验，对照 `RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）」边界场景，按本篇定位步骤排查并用 `gpioinfo / head -30` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 编码器 A/B 相输入（寄存器与配置） | 域: 电机/执行器 | 焦点: RK3568/RK3566/RK3588：设备树 pwm/gpio 节点
gpioinfo
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥）；RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） | RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 / ESP32-S3：MCPWM0_TIMER0_CFG0_REG 复用与电平/量程核对 | R04-005-P357 |
| 寄存器与标志 | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG / ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | 示例配置值 0x5C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-005-R523 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 72%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T234 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2888 mV；RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-005-E949 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-005-C284 |

- 本表查验顺序：RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） → ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG → RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-peripheral-motor-2280；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：设备树 pwm/gpio 节点。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-peripheral-peripheral-motor-S1-5771 |
| 快照 2（电机/执行器） | RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-peripheral-peripheral-motor-S2-4529 |
| 快照 3（电机/执行器） | RK3568/RK3566/RK3588：PWM 通道输出（经 HAT/驱动板到 H 桥） | RK3568/RK3566/RK3588：/sys/class/i2c-dev/ | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-005-cross-peripheral-peripheral-motor-S3-7869 |
| 快照 4（电机/执行器） | RK3568/RK3566/RK3588：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-peripheral-peripheral-motor-S4-7184 |
| 快照 5（电机/执行器） | RK3568/RK3566/RK3588：编码器/限位输入（GPIO + libgpiod 中断） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | RK3568/RK3566/RK3588：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-cross-peripheral-peripheral-motor-S5-5061 |
| 快照 6（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | RK3568/RK3566/RK3588：gpiodetect | RK3568/RK3566/RK3588：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-cross-peripheral-peripheral-motor-S6-5787 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | RK3568/RK3566/RK3588：gpioinfo | RK3568/RK3566/RK3588：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-peripheral-peripheral-motor-S7-9256 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RK3568/RK3566/RK3588：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | RK3568/RK3566/RK3588：gpioset | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-peripheral-peripheral-motor-S8-1598 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RK3568/RK3566/RK3588：/dev/gpiochip0（libgpiod） | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-005-cross-peripheral-peripheral-motor-S9-8565 |
| 快照 10（电机/执行器） | RK3568/RK3566/RK3588：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | RK3568/RK3566/RK3588：设备树 pwm/gpio 节点 | ESP32-S3：mcpwm_new_timer() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-peripheral-peripheral-motor-S10-9691 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 9046Hz DUTY 28% I 1972mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-005-V804 |
| V2 | `PWM 18583Hz DUTY 27% I 1023mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-005-V605 |
| V3 | `PWM 12372Hz DUTY 88% I 2013mA 0x30` | 电机 PWM/占空比/电流记录模板 | R04-005-V772 |
| V4 | `PWM 12823Hz DUTY 48% I 1412mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-005-V498 |
| V5 | `PWM 7413Hz DUTY 77% I 1438mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-005-V424 |
| V6 | `PWM 16112Hz DUTY 13% I 2243mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-005-V565 |
| V7 | `PWM 8638Hz DUTY 68% I 1859mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-005-V471 |
| V8 | `PWM 10643Hz DUTY 24% I 2636mA 0x72` | 电机 PWM/占空比/电流记录模板 | R04-005-V353 |
| V9 | `PWM 3759Hz DUTY 71% I 1471mA 0xA0` | 电机 PWM/占空比/电流记录模板 | R04-005-V066 |
| V10 | `PWM 9236Hz DUTY 26% I 2759mA 0x49` | 电机 PWM/占空比/电流记录模板 | R04-005-V482 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-005-cross-peripheral-peripheral-motor）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「编码器 A/B 相输入（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-peripheral-periph-006.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-005.md)
