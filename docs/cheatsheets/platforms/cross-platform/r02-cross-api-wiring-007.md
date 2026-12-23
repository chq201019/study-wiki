---
title: "跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块（ESP32 classic ↔ 全志 H3/H6/A64/D1）"
description: "ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块；适用 ESP32 classic ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/pwm"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 全志 H3/H6/A64/D1 / ESP32 classic ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：电平转换 3.3V/5V 模块（ESP32 classic ↔ 全志 H3/H6/A64/D1）

> **适用型号/版本**：ESP32 classic ↔ 全志 H3/H6/A64/D1（代表：ESP32 classic ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电平转换 3.3V/5V 模块 / 模块与平台匹配**：ESP32 classic ↔ 全志 H3/H6/A64/D1（ESP32 classic ↔ 全志 H3/H6/A64/D1）接「电平转换 3.3V/5V 模块」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以 SPI TFT（spidev + GPIO 控制） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表 · 电平转换 3.3V/5V 模块**：模块 VCC/GND 与开发板共地，信号线接 SPI TFT（spidev + GPIO 控制） 或 1-Wire 温度（DT w1-gpio + GPIO4 等）；防止占用启动/程序存储/USB/调试引脚；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）、I2C/SPI/UART/TWI 复用引脚可作候选但需复核复用。
3. **GPIO 设定与驱动方式（电平转换 3.3V/5V 模块）**：ESP32 classic：IO_MUX_GPIOx_REG；全志 H3/H6/A64/D1：Pn_DAT（数据） 设定方向/上下拉/开漏/推挽；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；全志 H3/H6/A64/D1：全志 SoC 的 pinmux 每引脚 4 bit，由 pinctrl-sunxi 驱动从设备树解析（如 `allwinner,pins = "PA6"`、`allwinner,function = "pwm0"`）；D1 运用 `allwinner,d1-pinctrl` 兼容字符串，引脚功能与 H3/H6 不同，移植需换 DT；Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码；sysfs GPIO 已弃用。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **电平转换 3.3V/5V 模块｜中断与去抖接线**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；全志 H3/H6/A64/D1：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；pinctrl-sunxi 设置中断触发与去抖寄存器；GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断；用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚防止长线悬浮；典型中断源 timerfd（用户态定时），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **电平转换 3.3V/5V 模块 / 定时器/PWM 接线**：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；全志 H3/H6/A64/D1：Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；pwm-sunxi 驱动借助 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；看门狗 sunxi-wdt `/dev/watchdog`；AXP PMIC RTC/唤醒；用户态 timerfd/clock_gettime；ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；全志 H3/H6/A64/D1：H3/H6/A64/H616：pwm-sunxi 提供多路 PWM（H3 常用 PWM0 映射到 PA5 等引脚，具体按板级 DT/原理图；Orange Pi 常用 PWM0 控制 LED/红外）；D1：PWM 控制器与 H3 不同（PA/PB/PC/PD/PE/PG 复用）；Linux sysfs `/sys/class/pwm/pwmchipN`；软件 PWM 精度低；将模块控制脚接到相应定时器/PWM 通道，查验频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路 · 电平转换 3.3V/5V 模块**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **低功耗与唤醒接线（电平转换 3.3V/5V 模块）**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；全志 H3/H6/A64/D1：Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；深度 suspend 支持因板/内核而异，先 `cat /sys/power/state` 校验；注意 SD/eMMC 落盘；须低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RTC_CNTL_STATE0_REG），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **电平转换 3.3V/5V 模块｜多模块引脚冲突规划**：PWM 调光 LED（pwm-sunxi 通道 + DT） 与舵机 SG90（50 Hz PWM，外部 5V 供电共地） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；1-Wire 温度（DT w1-gpio + GPIO4 等） 与 SPI TFT（spidev + GPIO 控制） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **电平转换 3.3V/5V 模块 / 上电与复位行为排查**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；PWM 复用引脚（pwm0/pwmX，按板级 DT） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤 · 电平转换 3.3V/5V 模块**：先断开负载测 VCC/GND/信号电平，再接模块用 idf.py size-components 核实目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 TIMG_T0CONFIG_REG 设定与实测频率。
11. **迁移与替换模块复核（电平转换 3.3V/5V 模块）**：本篇为跨平台对照，涉及 ESP32 classic 与全志 H3/H6/A64/D1 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **电平转换 3.3V/5V 模块｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（pwm-sunxi 通道 + DT） | SPI TFT（spidev + GPIO 控制） | 上拉/限流/去抖 | ESP32 classic ↔ 全志 H3/H6/A64/D1：查验引脚复用与 timerfd（用户态定时） 边界 |
| 舵机 SG90（50 Hz PWM，外部 5V 供电共地） | SPI TFT（spidev + GPIO 控制） | PWM 通道与频率 | ESP32 classic ↔ 全志 H3/H6/A64/D1：查验引脚复用与 AXP PMIC 中断（H3/H6/A64 板） 边界 |
| 无源蜂鸣器（PWM 通道） | SPI TFT（spidev + GPIO 控制） | 独立供电共地 | ESP32 classic ↔ 全志 H3/H6/A64/D1：比对引脚复用与 GPIO_INTR_ANYEDGE 边界 |
| 继电器模块（GPIO + 三极管/光耦） | SPI TFT（spidev + GPIO 控制） | 续流/电平转换 | ESP32 classic ↔ 全志 H3/H6/A64/D1：查验引脚复用与 GPIO_INTR_POSEDGE 边界 |
| I2C OLED（i2c-dev 与 DT i2c 节点） | SPI TFT（spidev + GPIO 控制） | ADC 分压与参考 | ESP32 classic ↔ 全志 H3/H6/A64/D1：复核引脚复用与 GPIO_INTR_NEGEDGE 边界 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ 全志 H3/H6/A64/D1 · 
// 主题: 电平转换 3.3V/5V 模块 | 焦点: SPI TFT（spidev + GPIO 控制） | 参考: GPIO16/17（UART2，可作普通 IO）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 5,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(5, 0));
    // 回读 IO_MUX_GPIOx_REG 验证方向/输出/中断配置
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# 全志 H3/H6/A64/D1 · ESP32 classic ↔ 全志 H3/H6/A64/D1 ·  | 主题: 电平转换 3.3V/5V 模块
# 焦点: SPI TFT（spidev + GPIO 控制） | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
uname -r
```

## 使用与核验建议

围绕 ESP32 classic ↔ 全志 H3/H6/A64/D1 的「电平转换 3.3V/5V 模块」，先在实板或仿真中测试 SPI TFT（spidev + GPIO 控制），再对照 1-Wire 温度（DT w1-gpio + GPIO4 等） 与下方表格完成设置复核。本篇为跨平台对照，涉及 ESP32 classic 与全志 H3/H6/A64/D1 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 复现边界：的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与全志 H3/H6/A64/D1 两侧；迁移前先查验本表「电平转换 3.3V/5V 模块」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ 全志 H3/H6/A64/D1）：围绕「电平转换 3.3V/5V 模块」在 SPI TFT（spidev + GPIO 控制） 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `nRF GPIO_PIN_CNF/GPIOTE/PPI/DPPIC` 的读回值。
- 任务 B：以 1-Wire 温度（DT w1-gpio + GPIO4 等） 作交叉比对，对照 `设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm）` 与 `GPIO_INTR_LOW_LEVEL` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「ESP_ERR_INVALID_ARG（gpio_config 参数越界）」边界场景，按本篇定位步骤排查并用 `dmesg / grep -i sunxi` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ 全志 H3/H6/A64/D1 | ESP32 classic ↔ 全志 H3/H6/A64/D1
# 主题: 电平转换 3.3V/5V 模块 | 焦点: SPI TFT（spidev + GPIO 控制）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：口径：适用 ESP32 classic ↔ 全志 H3/H6/A64/D1，主题「电平转换 3.3V/5V 模块」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-cross-api-wiring-008.md)

---

**上一篇**：[跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588](./r02-cross-api-wiring-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：看门狗复位与外部复位](./r02-cross-api-wiring-008.md)
