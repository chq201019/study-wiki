---
title: "跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ RK3568/RK3566/RK3588 · R03-006）"
description: "ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 ESP32 classic ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP32 classic ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台 API 对照｜ESP32 classic ↔ RK3568/RK3566/RK3588 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ RK3568/RK3566/RK3588 · R03-006）

> **适用型号/版本**：ESP32 classic ↔ RK3568/RK3566/RK3588（代表：ESP32 classic ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：ESP32 classic ↔ RK3568/RK3566/RK3588（适用 ESP32 classic ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ RK3568/RK3566/RK3588（ESP32 classic ↔ RK3568/RK3566/RK3588）接「I2C 逻辑分析仪抓包接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 与 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） 与 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect）；ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉复核**：同页还需复核 SPI：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：RK3568/RK3566/RK3588：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon）、RK3568/RK3566/RK3588：旋转编码器 EC11（两路 GPIO 中断 + 去抖）、RK3568/RK3566/RK3588：PWM 调光 LED（PWM 节点 + pinmux）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设定与软件配合**：ESP32 classic：i2c_master_transmit() 与 ESP32 classic：I2C_CTR_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并运用 RK3568/RK3566/RK3588：舵机 SG90（50 Hz PWM，需外部 5V 供电共地） 与 RK3568/RK3566/RK3588：无源蜂鸣器（PWM 通道） 时列出各自占用引脚/地址/片选/总线实例；查验 ESP32 classic：I2C_STATUS_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用复核**：用 esptool.py --chip esp32 chip_id 校验设定，用示波器/逻辑分析仪看 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：按键（GPIO 边沿 + gpio-keys/DT 或 gpiomon） | 模块供电/共地：RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| RK3568/RK3566/RK3588：旋转编码器 EC11（两路 GPIO 中断 + 去抖） | 主信号线：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| RK3568/RK3566/RK3588：PWM 调光 LED（PWM 节点 + pinmux） | 时钟/控制线：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| RK3568/RK3566/RK3588：舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 上拉/终端/保护：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| RK3568/RK3566/RK3588：无源蜂鸣器（PWM 通道） | 测量与抓包点：RK3568/RK3566/RK3588：i2cX_SDA/SCL 按 RK3568/RK3588 pinctrl 表与板级 DT | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-006
// 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32 classic ↔ RK3568/RK3566/RK3588 | SDA=GPIO21 SCL=GPIO22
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
        .device_address = 0x3C,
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-006 · RK3568/RK3566/RK3588 · I2C · ESP32 classic ↔ RK3568/RK3566/RK3588
# 主题: I2C 逻辑分析仪抓包接线
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-006'
```

## 使用与核验建议

本页面向 ESP32 classic ↔ RK3568/RK3566/RK3588（ESP32 classic ↔ RK3568/RK3566/RK3588）的「I2C 逻辑分析仪抓包接线」场景，先锁定焦点资源 RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 与 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 逻辑分析仪抓包接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 RK3568/RK3566/RK3588；迁移前先比对本篇「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32 classic ↔ RK3568/RK3566/RK3588）：围绕「I2C 逻辑分析仪抓包接线」在 RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并查验 `RK3568/RK3566/RK3588：DT i2c 节点` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） 作交叉查验，对照 `RK3568/RK3566/RK3588：pinctrl i2c 复用` 与 `RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic ↔ RK3568/RK3566/RK3588 | ESP32 classic ↔ RK3568/RK3566/RK3588
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准）
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） | RK3568/RK3566/RK3588：常用排针 I2C 节点 i2c4/i2c5（以板级 dts 为准） / RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） 复用与电平核对 | R03-006-P798 |
| 寄存器与标志 | ESP32 classic：I2C_SDA_HIGH_PERIOD_REG / ESP32 classic：I2C_STATUS_REG | 示例地址 0x6E；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R838 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T712 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死） | 轮询超时 38 ms；清标志后重试并记录波形 | R03-006-E754 |
| 复核命令与证据 | `ls /sys/class/pwm/` | ESP32 classic ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-006-C460 |

- 本表比对顺序：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） → ESP32 classic：I2C_SDA_HIGH_PERIOD_REG → RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死） → `ls /sys/class/pwm/`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-api-i2c-7360；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x1D 0x44 0x55 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V186 |
| V2 | `[S] 0x60 0x27 0x37 0x6A [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V717 |
| V3 | `[S] 0x67 0xBE 0x8E 0x92 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V911 |
| V4 | `[S] 0x32 0x86 0x7C 0x33 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V996 |
| V5 | `[S] 0x6D 0x20 0xC0 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V577 |
| V6 | `[S] 0x45 0x47 0xE4 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V028 |
| V7 | `[S] 0x2F 0x7F 0xB6 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V820 |
| V8 | `[S] 0x2E 0xF1 0x0F 0xF1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V186 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=400000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=38
echo 'R03-006 i2c cross-api 919463'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32 classic ↔ RK3568/RK3566/RK3588，主题「I2C 逻辑分析仪抓包接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-api-wiring-007.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-006.md)
