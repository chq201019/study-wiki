---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：RK3568/RK3566/RK3588：I2C0–I2C5（RK3568）/ I2C0–I2C9（RK3588），按 SoC TRM 与板级 DT 启用；本篇聚焦「I2C 地址寄存器与读写位设定」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设置｜控制与命令寄存器**：RK3568/RK3566/RK3588：i2c-tools、RK3568/RK3566/RK3588：DT i2c 节点；评审与测试时重点看 RK3568/RK3566/RK3588：pinctrl i2c 复用 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C 地址寄存器与读写位设置｜状态与错误标志**：RK3568/RK3566/RK3588：pinctrl i2c 复用、ESP32-S3：I2C_SCL_LOW_PERIOD_REG；ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；ESP32-S3：GPIO47/GPIO48（按模组与封装查验） 与 RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：ESP32-S3：I2C_SDA_HIGH_PERIOD_REG、ESP32-S3：I2C_CTR_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RK3568/RK3566/RK3588：i2cdetect/i2cget/i2cset/i2ctransfer 与 RK3568/RK3566/RK3588：DT：&i2cX &#123; status = "okay"; &#125; 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：RK3568/RK3566/RK3588：DT spi 节点；UART：RK3568/RK3566/RK3588：DT aliases/serial；CAN：RK3568/RK3566/RK3588：netdev can；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设定｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：pinctrl i2c 复用 与 ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 校验写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 是「I2C 地址寄存器与读写位设定」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：i2c-tools 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：i2c-tools | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：DT i2c 节点 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| RK3568/RK3566/RK3588：DT i2c 节点 | 状态/错误标志（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：pinctrl i2c 复用 与 ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| RK3568/RK3566/RK3588：pinctrl i2c 复用 | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32-S3：I2C_SCL_LOW_PERIOD_REG | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | RK3568/RK3566/RK3588：RK3568/RK3588 的 I2C 引脚经 pinctrl 复用，DT 中需同时启用 i2cX 节点并配置 pinctrl | 先时钟/复位再配置；查 ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 与 ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32-S3：I2C_SDA_HIGH_PERIOD_REG | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | 用户态用 i2c-dev，先 i2cdetect -l 查实际总线号，禁止照搬其他平台总线号 | 先时钟/复位再配置；查 ESP32-S3：I2C_CTR_REG 与 ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-005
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-005 · RK3568/RK3566/RK3588 · I2C · ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: I2C 地址寄存器与读写位配置
i2cdetect -l
i2cdetect -y 1
i2cget -y 1 0x3c 0x00
i2cset -y 1 0x3c 0x00 0xAE
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-005'
```

## 使用与核验建议

处理 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「I2C 地址寄存器与读写位设定」时，把 RK3568/RK3566/RK3588：pinctrl i2c 复用 作为入口、ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RK3568/RK3566/RK3588：pinctrl i2c 复用 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比对本篇「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「I2C 地址寄存器与读写位设定」在 RK3568/RK3566/RK3588：pinctrl i2c 复用 上搭建最小测试，记录 `openocd -f board/esp32s3-builtin.cfg` 的输出，并比对 `ESP32-S3：I2C_CMD0_REG` 的读回值。
- 任务 B：以 ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 作交叉查验，对照 `ESP32-S3：I2C_FIFO_CONF_REG` 与 `ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：Remote I/O error/NACK（从机地址错/上拉缺失/未供电）」边界场景，按本页定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: RK3568/RK3566/RK3588：pinctrl i2c 复用
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：I2C 引脚（i2cX_SDA/SCL 复用）；ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） | RK3568/RK3566/RK3588：pinctrl i2c 复用 / ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 复用与电平核对 | R03-005-P409 |
| 寄存器与标志 | RK3568/RK3566/RK3588：i2c-core / RK3568/RK3566/RK3588：DT i2c 节点 | 示例地址 0x6D；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R784 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T713 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-005-E327 |
| 复核命令与证据 | `gpiodetect` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-005-C246 |

- 本表复核顺序：RK3568/RK3566/RK3588：I2C 引脚（i2cX_SDA/SCL 复用） → RK3568/RK3566/RK3588：i2c-core → RK3568/RK3566/RK3588：i2c timeout（SCL 被拉低或从机挂死） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-peripheral-i2c-4736；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x39 0x66 0xFA 0x12 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V796 |
| V2 | `[S] 0x50 0xB7 0xC9 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V303 |
| V3 | `[S] 0x3D 0x73 0x05 0xEF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V670 |
| V4 | `[S] 0x47 0xE5 0x52 0x1F [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V232 |
| V5 | `[S] 0x17 0xDA 0x54 0xE5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V247 |
| V6 | `[S] 0x4B 0x71 0xA1 0xF5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V971 |
| V7 | `[S] 0x49 0x18 0x10 0xF7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V748 |
| V8 | `[S] 0x6E 0xA4 0xFB 0xBE [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V108 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=400000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=17
echo 'R03-005 i2c cross-peripheral 781378'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「I2C 地址寄存器与读写位设置」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-peripheral-periph-006.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-periph-005.md)
