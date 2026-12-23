---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-P4）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对；适用 ESP32-P4 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "ESP32-C2/C5/C61/H2/P4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) ledc: ... / PWM 无输出或频率不对（ESP32-P4）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-P4）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-P4（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：错误码（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **E (xxx) ledc: ... / PWM 无输出或频率不对**：可能原因：通道/定时器资源不足/GPIO 复用未配置/频率与分辨率冲突/输出极性；排查与修复：检查 LEDC 通道数（按型号）与 timer 分配；计算 freq/resolution 约束；确认 GPIO 未被其他外设占用；逻辑分析仪测波形；边界/易误判：LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案。
2. **E (xxx) wifi: esp_wifi_connect failed / reason code ...** — 触发条件：Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置；处理步骤：查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置；注意：C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测；先保留原始日志/错误码再修改。
3. **Stack smashing protect failure!**：原因栈溢出：局部大数组/深递归/任务栈过小/中断栈；修复增大任务栈 `xTaskCreate(..., stack_size, ...)`；大缓冲用 static/堆或 PSRAM；避免中断中深调用；启用 stack canary 定位；边界条件/易错：默认任务栈在 IDF 与 Arduino 封装下不同，不能照搬；若修复无效，回到供电、时钟、共地与接线四项复测。
4. **E (xxx) rmt: ... / WS2812 闪烁或无色**：可能原因：RMT 通道/内存块不足/时序参数错误/5V 数据电平不足/电源跌落/共地缺失；排查与修复：复位信号 ≥50us；确认数据电平（3.3V→5V 灯带可加电平转换/74HCT245）；灯带电源 5V 独立供电共地并加大电容；按 IDF 版本用新 rmt API；边界/易误判：长时间灯带从 3.3V 直驱容易不稳定；电源注入与线阻导致末端偏色。
5. **E (xxx) adc: ADC2 ... Wi-Fi conflict / ADC reading unstable** — 触发条件：classic ESP32 ADC2 与 Wi-Fi 共用；未校准/衰减配置错/输入阻抗高/电源噪声；处理步骤：Wi-Fi 工作时用 ADC1；按量程设置 attenuation；读取 eFuse 校准值/`adc_cali`；输入加 RC 滤波与缓冲；避免超 VDD33；注意：C3/C6 只有 ADC1；S3 ADC2 与 Wi-Fi 共存约束查 TRM/IDF 文档；先保留原始日志/错误码再修改。
6. **A fatal error occurred: MD5 of file does not match data in flash!**：原因 Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护；修复检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧；边界条件/易错：不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size；若修复无效，回到供电、时钟、共地与接线四项复测。
7. **rst:0x1 (POWERON_RESET),boot:0x8 (SPI_FAST_FLASH_BOOT) 反复重启**：可能原因：启动模式/Flash 读取失败/看门狗/电源跌落/崩溃重启；排查与修复：看完整启动日志与 reset reason；检查 strapping/BOOT 电平、Flash 引脚与模式、供电、WDT 喂狗、panic backtrace；边界/易误判：上电瞬间外设把 strapping 脚拉错会进入错误启动模式。
8. **Brownout detector was triggered** — 触发条件：供电电压跌落：USB 线材压降/外设电流峰值/LDO 余量不足/电池内阻大；处理步骤：换短粗 USB 线/足额电源；3V3 加 100uF+10uF 去耦；大电流外设（Wi-Fi/电机/灯带）独立供电并共地；降低发射功率测试；注意：Brownout 阈值可由 eFuse/寄存器配置，但不要用关闭 Brownout 掩盖供电问题；先保留原始日志/错误码再修改。
9. **E (xxx) i2c: / i2c.master: I2C transaction timeout / NACK**：原因 I2C 从机无应答：地址错/接线/上拉缺失/供电/总线挂死/线太长；修复扫描地址（0x3C 等）；确认 4.7kΩ 上拉到 3.3V；缩短线；降低速率到 100kHz；用逻辑分析仪看波形；总线挂死发 9 时钟恢复；边界条件/易错：ESP32 的 ADC2/strapping 引脚误用也会导致外设无输出，先核对引脚；若修复无效，回到供电、时钟、共地与接线四项复测。
10. **E (xxx) nvs: ... / NVS partition full / not found**：可能原因：NVS 分区未烧录/分区表名错/键值过多/命名长度超限；排查与修复：检查分区表 nvs 分区；擦除/重烧分区表；删除旧键或扩大分区；检查 `nvs_flash_init` 返回值与 key 长度（≤15 字符）；边界/易误判：固件升级/回滚可能保留不兼容数据结构，需版本化/迁移。
11. **A fatal error occurred: Failed to connect to ESP32: No serial data received** — 触发条件：串口未进入下载模式/端口错误/驱动/权限/波特率/BOOT 引脚电路；处理步骤：确认端口（USB 转串口 vs USB Serial/JTAG）；按住 BOOT 再复位；检查 TX/RX 交叉、GND、驱动与 dialout 权限；降低波特率 `-b 115200`；注意：ESP32-S3 支持 USB Serial/JTAG 与 UART0 两种下载口，/dev/ttyACM0 与 /dev/ttyUSB0 不可混淆；先保留原始日志/错误码再修改。
12. **Guru Meditation Error: Core 0 panic'ed (LoadProhibited / StoreProhibited)**：原因非法地址访问：空指针/野指针/栈溢出/数组越界/生命周期结束仍使用；修复用 `idf.py monitor` 看 backtrace 与 addr2line；检查任务栈大小（高水位）；启用 ASan/断言；检查指针与 DMA 缓冲生命周期；边界条件/易错：PSRAM/外部内存指针与内部 DMA 能力不同；地址未对齐也可能触发；若修复无效，回到供电、时钟、共地与接线四项复测。

## 对照表

| 错误码/现象 | 可能原因 | 排查与修复 | 边界/易误判 |
| --- | --- | --- | --- |
| E (xxx) ledc: ... / PWM 无输出或频率不对 | 通道/定时器资源不足/GPIO 复用未配置/频率与分辨率冲突/输出极性 | 检查 LEDC 通道数（按型号）与 timer 分配；计算 freq/resolution 约束；确认 GPIO 未被其他外设占用；逻辑分析仪测波形 | LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案 |
| E (xxx) wifi: esp_wifi_connect failed / reason code ... | Wi-Fi 连接失败：SSID/密码/信道/AP 模式/天线/供电/共存配置 | 查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置 | C6 Wi-Fi 6 与旧 AP/配置兼容性、BLE/Wi-Fi 共存需实测 |
| Stack smashing protect failure! | 栈溢出：局部大数组/深递归/任务栈过小/中断栈 | 增大任务栈 'xTaskCreate(..., stack_size, ...)'；大缓冲用 static/堆或 PSRAM；避免中断中深调用；启用 stack canary 定位 | 默认任务栈在 IDF 与 Arduino 封装下不同，不能照搬 |
| E (xxx) rmt: ... / WS2812 闪烁或无色 | RMT 通道/内存块不足/时序参数错误/5V 数据电平不足/电源跌落/共地缺失 | 复位信号 ≥50us；确认数据电平（3.3V→5V 灯带可加电平转换/74HCT245）；灯带电源 5V 独立供电共地并加大电容；按 IDF 版本用新 rmt API | 长时间灯带从 3.3V 直驱容易不稳定；电源注入与线阻导致末端偏色 |
| E (xxx) adc: ADC2 ... Wi-Fi conflict / ADC reading unstable | classic ESP32 ADC2 与 Wi-Fi 共用；未校准/衰减配置错/输入阻抗高/电源噪声 | Wi-Fi 工作时用 ADC1；按量程设置 attenuation；读取 eFuse 校准值/'adc_cali'；输入加 RC 滤波与缓冲；避免超 VDD33 | C3/C6 只有 ADC1；S3 ADC2 与 Wi-Fi 共存约束查 TRM/IDF 文档 |
| A fatal error occurred: MD5 of file does not match data in flash! | Flash 写入后校验失败：Flash 质量/频率模式不匹配/供电不稳/写保护 | 检查 Flash 模式 qio/dio、频率 80/40MHz 与模组匹配；降低写入波特率；换电源线/供电；必要时 erase_flash 重烧 | 不同模组 Flash 厂商/容量不同，不要照抄其他模组的 flash_mode/flash_size |

## 命令 / 代码片段

```c
// ESP32-C2/C5/C61/H2/P4 GPIO / 外设初始化片段（ESP-IDF v5.5，）
#include "driver/gpio.h"
void board_pin_init(void) {
    gpio_config_t io = {
        .pin_bit_mask = 1ULL << 4,          // 以 GPIO4 为例，按表替换
        .mode = GPIO_MODE_INPUT_OUTPUT,
        .pull_up_en = GPIO_PULLUP_ENABLE,
        .pull_down_en = GPIO_PULLDOWN_DISABLE,
        .intr_type = GPIO_INTR_DISABLE
    };
    gpio_config(&io);
    gpio_set_level(GPIO_NUM_4, 1);
    // 外设时钟/驱动按目标外设单独初始化；strapping 引脚先核对启动电平
}
// 备注：E (xxx) ledc: ... / PWM 无输出或频率不对
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 ESP32-C2/C5/C61/H2/P4「E (xxx) ledc: ... / PWM 无输出或频率不对」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 ESP32-P4 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易误判：LEDC 高分辨率下频率降低；舵机 50Hz 需足够低分辨率或不同方案。
- 边界条件：查看 disconnect reason（201/202/203/15 等）；确认 2.4GHz 与 AP 兼容；检查天线与供电；AP/STA 模式与信道配置。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 ESP32 classic 迁到 RP2040 时：先核对目标平台 Pin Definitions/设备树中与「E (xxx) ledc: ... / PWM 无输出或频率不对」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「E (xxx) ledc: ... / PWM 无输出或频率不对」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- ESP32-C2/C5/C61/H2/P4 官方 Errata / Troubleshooting 与工具错误码文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：错误码 / r01-esp32-others-error-007](./r01-esp32-others-error-007.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 错误码速查表：E (xxx) twai: bus-o](./r01-esp32-others-error-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 错误码速查表：Brownout detector w](./r01-esp32-others-error-006.md)
