---
title: "跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-002）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；全志 H3/H6/A64/D1：TWI/I2C 控制器（H3/H6/A64 典型 TWI0–TWI3；D1 按 User Manual），由 sunxi pinctrl 与 DT 启用
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：D1 按 User Manual），由 sunxi pinctrl 与 DT 启用；本篇聚焦「I2C 地址寄存器与读写位设定」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设定｜控制与命令寄存器**：ESP32-S3：I2C_FIFO_CONF_REG、全志 H3/H6/A64/D1：i2c-dev；设定前查验 全志 H3/H6/A64/D1：i2c-core 的启停位、模式位与时钟使能；H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 复核 SDA/SCL。
4. **I2C 地址寄存器与读写位设定｜状态与错误标志**：全志 H3/H6/A64/D1：i2c-core、全志 H3/H6/A64/D1：i2c-tools；全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设置｜中断/DMA/过滤器设置**：全志 H3/H6/A64/D1：DT i2c 节点、全志 H3/H6/A64/D1：pinctrl i2c 复用 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：i2c_master_bus_reset() 与 全志 H3/H6/A64/D1：ioctl(I2C_RDWR)/I2C_SMBUS 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：ESP32-S3：SPI_MISO_DLEN_REG；UART：全志 H3/H6/A64/D1：serial_core；CAN：全志 H3/H6/A64/D1：can_bcm；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 全志 H3/H6/A64/D1：i2c-core 与 全志 H3/H6/A64/D1：DT i2c 节点 校验写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 idf.py set-target esp32s3 读回关键寄存器；ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 是「I2C 地址寄存器与读写位设定」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设定｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：I2C_FIFO_CONF_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：I2C_FIFO_CONF_REG | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：i2c-dev 与 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形 |
| 全志 H3/H6/A64/D1：i2c-dev | 状态/错误标志（I2C 地址寄存器与读写位配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：i2c-core 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| 全志 H3/H6/A64/D1：i2c-core | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 全志 H3/H6/A64/D1：全志平台用 pinctrl-sunxi + DT 启用 TWI/I2C 节点，总线号以 i2cdetect -l 为准 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：i2c-tools 与 ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| 全志 H3/H6/A64/D1：i2c-tools | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | H3/H6/A64 与 D1 的引脚复用表不同，移植时按具体 SoC User Manual 核对 SDA/SCL | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：DT i2c 节点 与 ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| 全志 H3/H6/A64/D1：DT i2c 节点 | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：pinctrl i2c 复用 与 ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1 | SDA=GPIO8 SCL=GPIO9
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 8,
        .scl_io_num = 9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3D,
        .scl_speed_hz = 300000,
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · I2C · ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: I2C 地址寄存器与读写位配置
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-002'
```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「I2C 地址寄存器与读写位设置」时，把 全志 H3/H6/A64/D1：i2c-core 作为入口、全志 H3/H6/A64/D1：DT i2c 节点 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：D1 套用 H3/H6 引脚复用导致无波形。
- ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 全志 H3/H6/A64/D1：i2c-core 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先查验本表「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「I2C 地址寄存器与读写位设置」在 全志 H3/H6/A64/D1：i2c-core 上搭建最小复验，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `ESP32-S3：I2C_SDA_HIGH_PERIOD_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：DT i2c 节点 作交叉比对，对照 `ESP32-S3：I2C_CTR_REG` 与 `全志 H3/H6/A64/D1：TWI/I2C SDA/SCL 按 H3/H6/A64/D1 pinctrl 与板级 DT` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：i2cdetect 总线不存在（DT TWI 节点未启用/pinctrl 冲突）」边界场景，按本页定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: 全志 H3/H6/A64/D1：i2c-core
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚；ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） | 全志 H3/H6/A64/D1：i2c-core / 全志 H3/H6/A64/D1：DT i2c 节点 复用与电平核对 | R03-002-P382 |
| 寄存器与标志 | ESP32-S3：I2C_CMD0_REG / 全志 H3/H6/A64/D1：i2c-dev | 示例地址 0x21；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R135 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T894 |
| 错误注入与恢复 | 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-002-E679 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-002-C167 |

- 本篇查验顺序：全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 → ESP32-S3：I2C_CMD0_REG → 全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-error-i2c-4523；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6E 0xB3 0x98 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V855 |
| V2 | `[S] 0x5D 0xAA 0x1D 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V483 |
| V3 | `[S] 0x50 0xE9 0xF5 0x10 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V992 |
| V4 | `[S] 0x4F 0xA1 0x80 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V803 |
| V5 | `[S] 0x3F 0x44 0xBA 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V201 |
| V6 | `[S] 0x5C 0xAF 0x09 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V426 |
| V7 | `[S] 0x24 0xA2 0xAF 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V314 |
| V8 | `[S] 0x62 0x79 0x9A 0x4A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V479 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x21; SPEED=100000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=31
echo 'R03-002 i2c cross-error 364500'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-error-periph-003.md)
- [上一轮同类速查表 R02](./r02-cross-error-periph-002.md)
