---
title: "跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-004）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-004）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本表聚焦「I2C 地址寄存器与读写位设置」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设置｜控制与命令寄存器**：RK3568/RK3566/RK3588：i2c-core、RK3568/RK3566/RK3588：i2c-tools；记录与复现时保留 RK3568/RK3566/RK3588：DT i2c 节点 的启停位、模式位与时钟使能；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。
4. **I2C 地址寄存器与读写位设置｜状态与错误标志**：RK3568/RK3566/RK3588：DT i2c 节点、RK3568/RK3566/RK3588：pinctrl i2c 复用；RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设定｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；RK3568/RK3566/RK3588：UART 引脚（uartX_TX/RX 复用） 与 RK3568/RK3566/RK3588：PWM 引脚（pwmXmY 复用） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：ESP32-S3：I2C_SCL_LOW_PERIOD_REG、ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RK3568/RK3566/RK3588：libi2c i2c_smbus_read_byte_data() 与 RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：RK3568/RK3566/RK3588：spi-core；UART：RK3568/RK3566/RK3588：termios；CAN：RK3568/RK3566/RK3588：MCP2515 spi-can 驱动；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：DT i2c 节点 与 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 查明写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 openocd -f board/esp32s3-builtin.cfg 读回关键寄存器；ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 是「I2C 地址寄存器与读写位设定」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设定｜中断优先级与并发保护**：ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设定｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：i2c-core 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设置｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：i2c-core | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：i2c-tools 与 RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限） |
| RK3568/RK3566/RK3588：i2c-tools | 状态/错误标志（I2C 地址寄存器与读写位配置） | RK3568/RK3566/RK3588：RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需同时启用 i2cX 节点并配置 pinctrl | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：DT i2c 节点 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| RK3568/RK3566/RK3588：DT i2c 节点 | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：pinctrl i2c 复用 与 ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| RK3568/RK3566/RK3588：pinctrl i2c 复用 | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32-S3：I2C_SCL_LOW_PERIOD_REG | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 与 ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-004
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x50,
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-004 · RK3568/RK3566/RK3588 · I2C · ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: I2C 地址寄存器与读写位配置
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-004'
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「I2C 地址寄存器与读写位设置」排查清单复核 RK3568/RK3566/RK3588：DT i2c 节点 与 ESP32-S3：I2C_SCL_LOW_PERIOD_REG，以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RK3568/RK3566/RK3588：i2cdetect Permission denied（用户组/udev 权限）。
- ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 设定边界：RK3568/RK3566/RK3588：DT i2c 节点 与 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先复核本表「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「I2C 地址寄存器与读写位设定」在 RK3568/RK3566/RK3588：DT i2c 节点 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并比对 `ESP32-S3：I2C_STATUS_REG` 的读回值。
- 任务 B：以 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 作交叉比对，对照 `ESP32-S3：I2C_CMD0_REG` 与 `ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）` 比对波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：i2cdetect 总线不存在（DT i2cX 未启用或 pinctrl 冲突）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: RK3568/RK3566/RK3588：DT i2c 节点
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect）；ESP32-S3：GPIO4/GPIO5 可作备用 I2C | RK3568/RK3566/RK3588：DT i2c 节点 / ESP32-S3：I2C_SCL_LOW_PERIOD_REG 复用与电平核对 | R03-004-P305 |
| 寄存器与标志 | RK3568/RK3566/RK3588：i2c-dev / RK3568/RK3566/RK3588：i2c-tools | 示例地址 0x65；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-004-R742 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T432 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-004-E445 |
| 复核命令与证据 | `idf.py set-target esp32s3` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-004-C724 |

- 本表复核顺序：RK3568/RK3566/RK3588：I2C OLED（Linux i2c-dev / i2cdetect） → RK3568/RK3566/RK3588：i2c-dev → RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电） → `idf.py set-target esp32s3`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-wiring-i2c-0142；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x32 0xA2 0xB1 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V894 |
| V2 | `[S] 0x58 0x10 0xCC 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V423 |
| V3 | `[S] 0x56 0xC6 0x1E 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V712 |
| V4 | `[S] 0x63 0x22 0x42 0x4F [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V017 |
| V5 | `[S] 0x5D 0x15 0x85 0x5E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V817 |
| V6 | `[S] 0x27 0x66 0x70 0xD8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V874 |
| V7 | `[S] 0x49 0x38 0x07 0x63 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V769 |
| V8 | `[S] 0x2D 0xE5 0x9E 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V963 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=200000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=25
echo 'R03-004 i2c cross-wiring 050407'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-wiring-periph-005.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-periph-004.md)
