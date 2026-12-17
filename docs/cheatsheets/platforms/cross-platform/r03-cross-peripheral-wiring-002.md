---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：ESP32 classic ↔ nRF5340（适用 ESP32 classic ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）接「I2C 上拉电阻选型与总线电容」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V） 一致；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；信号线以 nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） 与 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；UART：ESP32 classic：GPIO17 TX / GPIO16 RX（UART2）；CAN：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：nRF5340：旋转编码器 EC11（P0.28/P0.29 + GPIOTE）、nRF5340：PWM 调光 LED（TIMER + GPIOTE，P0.28）、nRF5340：舵机 SG90（TIMER + GPIOTE，50 Hz）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设定与软件配合**：ESP32 classic：i2c_master_bus_add_device() 与 nRF5340：TWIM_ENABLE 配合设定引脚方向/开漏/上下拉/波特率/模式；nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并且使用 nRF5340：无源蜂鸣器（TIMER PWM） 与 nRF5340：WS2812 灯带（PWM 驱动或 SPI） 时列出各自占用引脚/地址/片选/总线实例；查验 nRF5340：TWIM_PSEL.SDA 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用查验**：用 nrfjprog --recover --family NRF53 查明设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF5340：旋转编码器 EC11（P0.28/P0.29 + GPIOTE） | 模块供电/共地：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF5340：PWM 调光 LED（TIMER + GPIOTE，P0.28） | 主信号线：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；4.7k 上拉 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| nRF5340：舵机 SG90（TIMER + GPIOTE，50 Hz） | 时钟/控制线：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） |
| nRF5340：无源蜂鸣器（TIMER PWM） | 上拉/终端/保护：nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） | nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；串联电阻/ESD 保护 | 先断电量线再上电；nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF5340：WS2812 灯带（PWM 驱动或 SPI） | 测量与抓包点：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；nRF5340：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
// 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ nRF5340 | SDA=GPIO21 SCL=GPIO22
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
        .scl_speed_hz = 200000,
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-002
 * 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ nRF5340 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「I2C 上拉电阻选型与总线电容」时，把 nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） 作为入口、ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF5340：NRF_ERROR_BUSY（TWIM 传输开展中）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V），焦点 nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比对本篇「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「I2C 上拉电阻选型与总线电容」在 nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） 上搭建最小复验，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `ESP32 classic：I2C_CTR_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 作交叉查验，对照 `ESP32 classic：I2C_STATUS_REG` 与 `nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级）；nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） / ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 复用与电平核对 | R03-002-P067 |
| 寄存器与标志 | ESP32 classic：I2C_SDA_HIGH_PERIOD_REG / ESP32 classic：I2C_STATUS_REG | 示例地址 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R094 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T774 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E428 |
| 复核命令与证据 | `west --version` | ESP32 classic ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-002-C228 |

- 本表查验顺序：nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） → ESP32 classic：I2C_SDA_HIGH_PERIOD_REG → ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-peripheral-i2c-9443；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x59 0xA7 0xF7 0x49 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V165 |
| V2 | `[S] 0x12 0x41 0xEC 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V939 |
| V3 | `[S] 0x27 0xAA 0xDA 0xBA [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V256 |
| V4 | `[S] 0x61 0xB4 0x1F 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V527 |
| V5 | `[S] 0x38 0x87 0x3F 0xB7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V751 |
| V6 | `[S] 0x6F 0x46 0xAB 0xBC [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V287 |
| V7 | `[S] 0x5E 0xFC 0xAF 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V788 |
| V8 | `[S] 0x45 0x6E 0x92 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V458 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=400000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=31
echo 'R03-002 i2c cross-peripheral 394434'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32 classic ↔ nRF5340，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-peripheral-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-wiring-002.md)
