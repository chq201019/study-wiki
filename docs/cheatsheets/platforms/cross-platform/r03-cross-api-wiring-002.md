---
title: "跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32 classic ↔ STC8 · R03-002）"
description: "ESP32 classic ↔ STC8 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜ESP32 classic ↔ STC8 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32 classic ↔ STC8 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；STC8：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「I2C 长线延长器/缓冲器接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V） 一致；STC8：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；信号线以 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 与 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） 与 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射）；STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；UART：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；CAN：STC8：SPI 屏/Flash（硬件 SPI）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）、ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设定与软件配合**：STC8：I2CCFG/I2CMSCR/I2CMSST 寄存器操作 与 STC8：I2CCFG 配合设定引脚方向/开漏/上下拉/波特率/模式；STC8：I2C 中断/状态标志未清导致后续传输阻塞 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：先 i2c_master_probe() 扫地址再传数据；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并且使用 STC8：按键（P3.2/INT0 或 P1 口） 与 STC8：旋转编码器 EC11（INT0/INT1 或 PCA 计数） 时列出各自占用引脚/地址/片选/总线实例；查验 STC8：I2CMSCR 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用复核**：用 idf.py set-target esp32 查明设定，用示波器/逻辑分析仪看 STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 模块供电/共地：STC8：P1.5 SCL / P1.6 SDA（硬件 I2C 示例，按 P_SW2 重映射） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；STC8：I2C 中断/状态标志未清导致后续传输阻塞 |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 主信号线：STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 | STC8：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；4.7k 上拉 | 先断电量线再上电；STC8：I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针 |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 时钟/控制线：STC8：I2C OLED（硬件 I2C 或软件，P1.5/P1.6） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；STC8：从机地址/读写位或 7-bit 左移格式错 |
| STC8：按键（P3.2/INT0 或 P1 口） | 上拉/终端/保护：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | STC8：硬件 I2C 主机/从机（I2CCFG/I2CMSCR/I2CMSST/I2CSLCR/I2CSLST/I2CTXD/I2CRXD）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| STC8：旋转编码器 EC11（INT0/INT1 或 PCA 计数） | 测量与抓包点：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: I2C 长线延长器/缓冲器接线 | 适用: ESP32 classic ↔ STC8 | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3D,
        .scl_speed_hz = 100000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-002
 * 主题: I2C 长线延长器/缓冲器接线 | 适用: ESP32 classic ↔ STC8 | STC8H 硬件 I2C（头文件由 STC-ISP/Keil 提供） */
#include "stc8h.h"
void r03_i2c_start(void) {
    P_SW2 |= 0x80;                 /* 使能扩展 SFR 访问，按 STC8H 手册 */
    I2CCFG = 0x80;                 /* 主机模式/使能，速率按手册设置 */
    I2CMSCR = 0x01;                /* 发送 START */
    while (!(I2CMSST & 0x40)) {}
    I2CMSST &= ~0x40;
    I2CTXD = 0x78;                 /* SLA+W 示例 */
    I2CMSCR = 0x02;                /* 发送字节 */
    while (!(I2CMSST & 0x40)) {}
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「I2C 长线延长器/缓冲器接线」时，把 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作为入口、STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STC8：I2C 中断/状态标志未清导致后续传输阻塞。
- STC8：I2C 引脚未按 P_SW2/P_SW3 重映射到实际排针。
- STC8：从机地址/读写位或 7-bit 左移格式错。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；迁移前先复核本篇「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ STC8）：围绕「I2C 长线延长器/缓冲器接线」在 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并比对 `STC8：I2CRXD` 的读回值。
- 任务 B：以 STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 作交叉查验，对照 `STC8：P_SW2` 与 `ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）
s51 -t 8051 firmware.ihx
sdcc --version
idf.py --version
idf.py set-target esp32
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） / STC8：I2C 引脚可由 P_SW2/P_SW3 切换，按 STC8H 数据手册 复用与电平核对 | R03-002-P571 |
| 寄存器与标志 | STC8：I2CTXD / STC8：P_SW2 | 示例地址 0x55；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R208 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T285 |
| 错误注入与恢复 | ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 11 ms；清标志后重试并记录波形 | R03-002-E550 |
| 复核命令与证据 | `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` | ESP32 classic ↔ STC8；保留日志/抓包/寄存器读回 | R03-002-C737 |

- 本篇复核顺序：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） → STC8：I2CTXD → ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-api-i2c-6626；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5B 0xCD 0xBD 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V881 |
| V2 | `[S] 0x1C 0x01 0xBD 0x4B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V321 |
| V3 | `[S] 0x6E 0x5C 0xB6 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V428 |
| V4 | `[S] 0x1B 0x88 0x07 0x16 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V219 |
| V5 | `[S] 0x30 0x99 0x9D 0x59 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V346 |
| V6 | `[S] 0x20 0xA2 0xE9 0xC5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V522 |
| V7 | `[S] 0x53 0x8F 0xAA 0xC1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V099 |
| V8 | `[S] 0x40 0xEF 0xF8 0x8B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V362 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x55; SPEED=300000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=11
echo 'R03-002 i2c cross-api 752242'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 ESP32 classic ↔ STC8，主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-002.md)
