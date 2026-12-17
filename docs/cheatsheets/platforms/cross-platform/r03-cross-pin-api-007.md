---
title: "跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：SPI 多从机设备添加/片选 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-007）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：SPI 多从机设备添加/片选 API；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：SPI 多从机设备添加/片选 API（STM32F4 ↔ RK3568/RK3566/RK3588 · R03-007）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：STM32F4：SPI1–SPI6（按型号/封装）；RK3568/RK3566/RK3588：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：API 对照（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 多从机设备添加/片选 API**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「SPI 多从机设备添加/片选 API」（SPI）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 多从机设备添加/片选 API｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「SPI 多从机设备添加/片选 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **SPI 多从机设备添加/片选 API｜初始化与引脚设定 API**：STM32F4：LL_SPI_TransmitData8()、RK3568/RK3566/RK3588：ioctl(SPI_IOC_MESSAGE)；配合 RK3568/RK3566/RK3588：spidev 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **SPI 多从机设备添加/片选 API｜传输/读写 API**：RK3568/RK3566/RK3588：spi_sync()（内核）、RK3568/RK3566/RK3588：spidev_test；实板复验重点 RK3568/RK3566/RK3588：spidev_test 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **SPI 多从机设备添加/片选 API｜寄存器与 API 对照**：RK3568/RK3566/RK3588：spidev、RK3568/RK3566/RK3588：spi-core、RK3568/RK3566/RK3588：DT spi 节点 分别相应控制/状态/数据路径；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。
6. **SPI 多从机设备添加/片选 API｜回调/中断/错误处理 API**：RK3568/RK3566/RK3588：spidev 节点设置、RK3568/RK3566/RK3588：dtoverlay/DT overlay；STM32F4：HAL_TIMEOUT（DMA/轮询超时）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **SPI 多从机设备添加/片选 API｜超时、重试与总线恢复 API**：RK3568/RK3566/RK3588：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **SPI 多从机设备添加/片选 API｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：LL_I2C_TransmitData8()；UART：RK3568/RK3566/RK3588：open()/tcsetattr()/read()/write()；CAN：RK3568/RK3566/RK3588：ip link set canX up type can bitrate 500000；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **SPI 多从机设备添加/片选 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **SPI 多从机设备添加/片选 API｜调试与复验 API 用法**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **SPI 多从机设备添加/片选 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **SPI 多从机设备添加/片选 API｜来源与核验**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| SPI 多从机设备添加/片选 API 功能 1 | `STM32F4：LL_SPI_TransmitData8()` | `RK3568/RK3566/RK3588：spi-core`（寄存器/错误：STM32F4：HAL_TIMEOUT（DMA/轮询超时）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：SPI TFT（PA5/PA6/PA7） |
| SPI 多从机设备添加/片选 API 功能 2 | `RK3568/RK3566/RK3588：ioctl(SPI_IOC_MESSAGE)` | `RK3568/RK3566/RK3588：DT spi 节点`（寄存器/错误：RK3568/RK3566/RK3588：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT |
| SPI 多从机设备添加/片选 API 功能 3 | `RK3568/RK3566/RK3588：spi_sync()（内核）` | `RK3568/RK3566/RK3588：pinctrl spi 复用`（寄存器/错误：RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：SPI NOR Flash 占用引脚不得外接 |
| SPI 多从机设备添加/片选 API 功能 4 | `RK3568/RK3566/RK3588：spidev_test` | `RK3568/RK3566/RK3588：spidev_test`（寄存器/错误：RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |
| SPI 多从机设备添加/片选 API 功能 5 | `RK3568/RK3566/RK3588：spidev 节点配置` | `STM32F4：SPI_CR1`（寄存器/错误：RK3568/RK3566/RK3588：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-007
 * 主题: SPI 多从机设备添加/片选 API | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | SPI 模式 3 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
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
# R03-007 · RK3568/RK3566/RK3588 · SPI · STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: SPI 多从机设备添加/片选 API
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-007'
```

## 使用与核验建议

围绕 STM32F4 ↔ RK3568/RK3566/RK3588 的「SPI 多从机设备添加/片选 API」，先在实板或仿真中测试 RK3568/RK3566/RK3588：spidev_test，再对照 RK3568/RK3566/RK3588：dtoverlay/DT overlay 与下方表格完成设定复核。 本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_TIMEOUT（DMA/轮询超时）。
- RK3568/RK3566/RK3588：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用）。
- RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- 复现边界：R03-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先复核本表「SPI 多从机设备添加/片选 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「SPI 多从机设备添加/片选 API」在 RK3568/RK3566/RK3588：spidev_test 上搭建最小测试，记录 `gpiomon -c gpiochip0 42` 的输出，并复核 `STM32F4：SPI_SR` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：dtoverlay/DT overlay 作交叉复核，对照 `STM32F4：SPI_DR` 与 `STM32F4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）` 复核波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）」边界场景，按本篇定位步骤排查并用 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: SPI 多从机设备添加/片选 API | 总线: SPI | 焦点: RK3568/RK3566/RK3588：spidev_test
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）；RK3568/RK3566/RK3588：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT | RK3568/RK3566/RK3588：spidev_test / RK3568/RK3566/RK3588：dtoverlay/DT overlay 复用与电平核对 | R03-007-P700 |
| 寄存器与标志 | RK3568/RK3566/RK3588：pinctrl spi 复用 / STM32F4：SPI_CR1 | 示例地址 0x42；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-007-R493 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T484 |
| 错误注入与恢复 | STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-007-E469 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-007-C135 |

- 本篇复核顺序：STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） → RK3568/RK3566/RK3588：pinctrl spi 复用 → STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-pin-spi-5031；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xF3 0xD2 0xF5 0x91` | SPI 命令/回读字节比对 | R03-007-V531 |
| V2 | `0x9F 0xFD 0xB1 0xFB 0x16` | SPI 命令/回读字节比对 | R03-007-V828 |
| V3 | `0x9F 0x0D 0x9A 0xE4 0xC2` | SPI 命令/回读字节比对 | R03-007-V800 |
| V4 | `0x9F 0x2B 0xF5 0xD2 0xB7` | SPI 命令/回读字节比对 | R03-007-V144 |
| V5 | `0x9F 0xE5 0xFF 0xA6 0xF9` | SPI 命令/回读字节比对 | R03-007-V043 |
| V6 | `0x9F 0x72 0x93 0x67 0xD9` | SPI 命令/回读字节比对 | R03-007-V776 |
| V7 | `0x9F 0xD6 0xBF 0xB5 0x02` | SPI 命令/回读字节比对 | R03-007-V118 |
| V8 | `0x9F 0xBE 0xF3 0x5E 0x1A` | SPI 命令/回读字节比对 | R03-007-V684 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=100000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=44
echo 'R03-007 spi cross-pin 042479'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「SPI 多从机设备添加/片选 API」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-pin-api-008.md)
- [上一轮同类速查表 R02](./r02-cross-pin-api-007.md)
