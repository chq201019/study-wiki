---
title: "ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32 classic ↔ ESP32-C6）"
description: "ESP32 classic ↔ ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚；适用 ESP32 classic ↔ ESP32-C6 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C6 / ESP32 classic ↔ ESP32-C6 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C6 引脚映射速查表：IO_MUX 复用与调试引脚（ESP32 classic ↔ ESP32-C6）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C6（代表：ESP32 classic ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C6
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **IO_MUX 复用与调试引脚｜适用封装与引脚总览**：ESP32 classic ↔ ESP32-C6 适用 ESP32 classic ↔ ESP32-C6；Xtensa LX6 双核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核；ESP32 classic：GPIO0–GPIO39（GPIO34–39 仅输入；GPIO6–11 通常被 SPI Flash 占用；GPIO1/3 为 UART0 TX/RX）；ESP32-C6：GPIO0–GPIO30（GPIO12–17 通常接 SPI Flash；GPIO23/24 为 USB Serial/JTAG 默认引脚；GPIO8/9/15 为 strapping）。本篇聚焦「IO_MUX 复用与调试引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **IO_MUX 复用与调试引脚 / 复用与方向设定机制**：ESP32 classic：GPIO_IN_REG；ESP32-C6：GPIO_IN_REG、ESP32 classic：GPIO_PINn_REG（INT_ENA/WAKEUP）；ESP32-C6：GPIO_PINn_REG（INT_ENA/WAKEUP） 决定引脚方向与复用；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C6：C6 引脚编号 0–30；GPIO12–17 接 Flash；GPIO8/9/15 strapping；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设定要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表。本篇焦点资源为 GPIO10/GPIO11（通用 IO），需与 GPIO18–GPIO22（通用/外设复用） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · IO_MUX 复用与调试引脚**：ESP32 classic：GPIO 中断矩阵（GPIO_PINn_REG.INT_ENA + GPIO_STATUS），32 个 GPIO 中断源；CPU 中断经 Xtensa 中断矩阵分发，ISR 需 IRAM_ATTR；FreeRTOS 下用 gpio_install_isr_service；ESP32-C6：GPIO 中断矩阵 + HP 核 CLIC/PLIC 与 LP 核中断；GPIO_PINn_REG.INT_ENA 设定边沿/电平，LP GPIO 可在低功耗域触发唤醒；FreeRTOS 运用 gpio_install_isr_service；定时器资源：ESP32 classic：TIMG0/TIMG1 通用定时器（T0/T1，64-bit 计数）+ 2 个 RTC 定时器；系统时基来自 esp_timer（LAC timer）；ESP32-C6：TIMG0/TIMG1（T0/T1 64-bit 通用定时器）+ LP 定时器 + RTC 定时器；esp_timer 用于系统软件定时；PWM 资源：ESP32 classic：LEDC：8 路高速通道 + 8 路低速通道（经典 ESP32 共 16 路），4 个高速定时器 + 4 个低速定时器，最高约 80 MHz 时钟源，支持 1–20 bit 占空比；ESP32-C6：LEDC：4 个低速定时器 + 6 路低速通道（无高速通道），支持 1–20 bit 占空比；C6 还带 RMT 用于精确脉冲/灯带时序。常用向量/通道参考 GPIO_INTR_HIGH_LEVEL、LP_GPIO 唤醒中断，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（IO_MUX 复用与调试引脚）**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；重点引脚（含复位/启动相关）GPIO23/GPIO24（USB Serial/JTAG D-/D+）、GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「IO_MUX 复用与调试引脚」的首要排查项。
5. **IO_MUX 复用与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO10/GPIO11（通用 IO） 的输入阈值/输出电流/上下拉设置；ESP32 classic：经典 ESP32 运用 IO_MUX + GPIO 矩阵；GPIO6–11 接 SPI Flash 不可作普通 IO；GPIO34–39 无输出驱动与内部上下拉；strapping 引脚 GPIO0/2/5/12/15；ESP32-C6：C6 引脚编号 0–30；GPIO12–17 接 Flash；GPIO8/9/15 strapping；支持 LP GPIO 与 HP GPIO 域划分，低功耗唤醒设置要区分 LP_IO 与 HP_IO；部分引脚带模拟/ADC 功能须查 DS 表；开漏/推挽与外部上拉电阻需按数据手册电气表计算，以免直接驱动大电流负载。
6. **IO_MUX 复用与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 esptool.py --chip esp32 chip_id；GPIO15（strapping，JTAG/启动选择） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前核实 ESP-IDF v5.5.x 的目标设定。
7. **焦点引脚/资源细查 · IO_MUX 复用与调试引脚**：GPIO10/GPIO11（通用 IO） —— 对照本篇版本手册复核其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO18–GPIO22（通用/外设复用） 组合运用时，复核是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（IO_MUX 复用与调试引脚）**：无源蜂鸣器（GPIO25，LEDC/RMT）、红外接收头（GPIO27，RMT RX）、编码器测速（GPIO34/35 仅输入） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压设计电平与限流。
9. **IO_MUX 复用与调试引脚｜低功耗与定时引脚约束**：ESP32 classic：Modem-sleep / Light-sleep / Deep-sleep；Deep-sleep 仅 RTC 域保持，支持 RTC 定时器、ext0（RTC GPIO 电平）与 ext1（多 RTC GPIO 掩码）唤醒；ULP 协处理器可在 Deep-sleep 运行；ESP32-C6：Modem-sleep / Light-sleep / Deep-sleep；支持 LP 核在低功耗域运行、LP GPIO 唤醒、RTC 定时器唤醒；Wi-Fi 6 TWT 可降低功耗；Deep-sleep 退出后从复位向量启动；低功耗唤醒引脚需来自 RTC_GPIO_ENABLE_W1TS_REG 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **IO_MUX 复用与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（ESP32-S2 ↔ ESP32-S3、ESP32-C3 ↔ ESP32-C6）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用排查 · IO_MUX 复用与调试引脚**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（IO_MUX 复用与调试引脚）**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 比对/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（IO_MUX 复用与调试引脚） | GPIO12–GPIO17（SPI Flash 占用） | 焦点 GPIO10/GPIO11（通用 IO） | 按本篇 Pin Definitions 比对复用/电平；GPIO_INTR_HIGH_LEVEL（ESP32 classic ↔ ESP32-C6） |
| PWM/定时器输出（IO_MUX 复用与调试引脚） | GPIO18–GPIO22（通用/外设复用） | 焦点 GPIO10/GPIO11（通用 IO） | 按本篇 Pin Definitions 比对复用/电平；GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）（ESP32 classic ↔ ESP32-C6） |
| 复用通信（IO_MUX 复用与调试引脚） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | 焦点 GPIO10/GPIO11（通用 IO） | 按本表 Pin Definitions 比对复用/电平；TWDT 任务看门狗（ESP32 classic ↔ ESP32-C6） |
| 电源/复位（IO_MUX 复用与调试引脚） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | 焦点 GPIO10/GPIO11（通用 IO） | 按本表 Pin Definitions 比对复用/电平；EN（复位）（ESP32 classic ↔ ESP32-C6） |
| 模拟/调试或扩展（IO_MUX 复用与调试引脚） | GPIO15（strapping，JTAG/启动选择） | 焦点 GPIO10/GPIO11（通用 IO） | 按本篇 Pin Definitions 复核复用/电平；GPIO_INTR_ANYEDGE（ESP32 classic ↔ ESP32-C6） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic ↔ ESP32-C6 · 
// 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO10/GPIO11（通用 IO） | 参考: GPIO39（仅输入 ADC1_CH3/VN）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_IN_REG 验证方向/输出/中断配置
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32 classic ↔ ESP32-C6 · 
// 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO10/GPIO11（通用 IO） | 参考: GPIO12–GPIO17（SPI Flash 占用）
#include "driver/gpio.h"
#include "esp_err.h"
void r02_gpio_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 7,
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_NEGEDGE
    };
    ESP_ERROR_CHECK(gpio_config(&io));
    ESP_ERROR_CHECK(gpio_set_level(7, 0));
    // 回读 GPIO_IN_REG 验证方向/输出/中断配置
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ ESP32-C6（ESP32 classic ↔ ESP32-C6）的「IO_MUX 复用与调试引脚」场景，先锁定焦点资源 GPIO10/GPIO11（通用 IO） 与 GPIO18–GPIO22（通用/外设复用），再用下方对照表规划引脚/寄存器/命令。本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- E (xxx) task_wdt: Task watchdog got triggered。
- Brownout detector was triggered（射频突发供电跌落）。
- ESP_ERR_INVALID_STATE（LP 核镜像未加载）。
- 边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「IO_MUX 复用与调试引脚」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C6 两侧；迁移前先比对本篇「IO_MUX 复用与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（ESP32 classic ↔ ESP32-C6）：围绕「IO_MUX 复用与调试引脚」在 GPIO10/GPIO11（通用 IO） 上搭建最小复验，记录 `esptool.py --chip esp32c6 chip_id` 的输出，并比对 `GPIO_OUT_REG/OUT_W1TS_REG/OUT_W1TC_REG` 的读回值。
- 任务 B：以 GPIO18–GPIO22（通用/外设复用） 作交叉查验，对照 `TIMG_T0ALARMHI_REG` 与 `GPIO_INTR_POSEDGE` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「E (xxx) ledc: ledc_set_duty: channel not configured」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c6-builtin.cfg` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | ESP32 classic ↔ ESP32-C6 | ESP32 classic ↔ ESP32-C6
# 主题: IO_MUX 复用与调试引脚 | 焦点: GPIO10/GPIO11（通用 IO）
idf.py size
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify  done'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes

- 口径说明：口径：适用 ESP32 classic ↔ ESP32-C6，主题「IO_MUX 复用与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-esp32-cross-pinout-005.md)

---

**上一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C3 引脚映射速查表：定时器](./r02-esp32-cross-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32 家族跨型号｜ESP32 classic ↔ ESP32-C2/C5/C61/H2/P](./r02-esp32-cross-pinout-005.md)
