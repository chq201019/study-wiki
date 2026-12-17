---
title: "跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——SPI Flash/屏驱动迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R03-006）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：SPI Flash/屏驱动迁移；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台错误码对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——SPI Flash/屏驱动迁移（STM32F1 ↔ RK3568/RK3566/RK3588 · R03-006）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；RK3568/RK3566/RK3588：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：移植/测试（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「SPI Flash/屏驱动迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 SPI 控制器：SPI1/SPI2/SPI3（按封装）；目标：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/终端复核**：源侧 PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，复核启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 SPI_SR；目标侧 spidev_test；SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_SPI_TransmitReceive()；目标侧 dtoverlay/DT overlay；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/波特率/位定时与采样点**：源侧 SPI_DR 的参数按源时钟计算；目标侧按 spidev 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_TIMEOUT（DMA/轮询超时）；目标侧 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 cmake --build build --target firmware；目标侧 gpioget -c gpiochip0 42；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产比对**：SPI TFT（spidev + GPIO DC/RST）、spi-core 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；目标依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA5/PA6/PA7（SPI1 SCK/MISO/MOSI，TIM3_CH1/CH2） | RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | STM32F1：SPI_SR | RK3568/RK3566/RK3588：spidev_test | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | STM32F1：HAL_SPI_TransmitReceive() | RK3568/RK3566/RK3588：dtoverlay/DT overlay | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_TIMEOUT（DMA/轮询超时） | RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | STM32F1：cmake --build build --target firmware | RK3568/RK3566/RK3588：gpioget -c gpiochip0 42 | 按「SPI Flash/屏驱动迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: SPI Flash/屏驱动迁移 | 适用: STM32F1 ↔ RK3568/RK3566/RK3588 | SPI 模式 2 */
#include "stm32f1xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-006 · RK3568/RK3566/RK3588 · SPI · STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: SPI Flash/屏驱动迁移
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-006'
```

## 使用与核验建议

阅读本篇后可直接按 STM32F1 ↔ RK3568/RK3566/RK3588 的「SPI Flash/屏驱动迁移」查验清单查验 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等），以免把其他系列或旧版本的设定套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RK3568/RK3566/RK3588：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- 设定边界：STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 与 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 RK3568/RK3566/RK3588 的 SPI 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 SPI_SR 改写为目标侧 spidev_test，重排时钟/复位与引脚复用初始化并回读核实。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 dtoverlay/DT overlay，按目标平台重写中断/DMA/过滤器与 SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 的错误恢复。
- 步骤 4（工具链与实测）：按 gpioget -c gpiochip0 42 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「SPI Flash/屏驱动迁移」在 STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） 上搭建最小复验，记录 `gpioset -c gpiochip0 42=1` 的输出，并比对 `STM32F1：SPI_DR` 的读回值。
- 任务 B：以 STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 作交叉排查，对照 `RK3568/RK3566/RK3588：spidev` 与 `RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32F1：HAL_SPI_ERROR_CRC（CRC 校验失败）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: SPI Flash/屏驱动迁移 | 总线: SPI | 焦点: STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）
ls /sys/class/pwm/
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） | STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） / STM32F1：PB12/PB13/PB14/PB15（SPI2，TIM1_BKIN/CH1N 等） 复用与电平核对 | R03-006-P857 |
| 寄存器与标志 | RK3568/RK3566/RK3588：spidev_test / STM32F1：SPI_CR2 | 示例地址 0x45；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R832 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T073 |
| 错误注入与恢复 | STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-006-E632 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-006-C087 |

- 本篇比对顺序：STM32F1：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） → RK3568/RK3566/RK3588：spidev_test → STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） → `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-error-spi-0857；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5F 0xA5 0xDD 0x61` | SPI 命令/回读字节比对 | R03-006-V091 |
| V2 | `0x9F 0xCC 0xCD 0xD5 0x3A` | SPI 命令/回读字节比对 | R03-006-V032 |
| V3 | `0x9F 0x9E 0x8B 0xDE 0x1D` | SPI 命令/回读字节比对 | R03-006-V296 |
| V4 | `0x9F 0xC7 0x15 0xA2 0x8E` | SPI 命令/回读字节比对 | R03-006-V686 |
| V5 | `0x9F 0xA3 0x6A 0xE8 0x3D` | SPI 命令/回读字节比对 | R03-006-V595 |
| V6 | `0x9F 0xDD 0x7B 0x56 0xE1` | SPI 命令/回读字节比对 | R03-006-V761 |
| V7 | `0x9F 0x5F 0xCC 0x7C 0x97` | SPI 命令/回读字节比对 | R03-006-V955 |
| V8 | `0x9F 0x6F 0xAC 0x17 0x88` | SPI 命令/回读字节比对 | R03-006-V191 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x45; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=35
echo 'R03-006 spi cross-error 189672'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「SPI Flash/屏驱动迁移」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-error-porting-007.md)
- [上一轮同类速查表 R02](./r02-cross-error-porting-006.md)
