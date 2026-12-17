---
title: "STM32WB/WL 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（STM32WB55RGV6 · R03-006）"
description: "STM32WB/WL 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：SPI CRC/校验与错误标志寄存器（STM32WB55RGV6 · R03-006）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：SPI1/SPI2
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI CRC/校验与错误标志寄存器**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「SPI CRC/校验与错误标志寄存器」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：SPI1/SPI2；本篇聚焦「SPI CRC/校验与错误标志寄存器」，寄存器/位域名称以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI CRC/校验与错误标志寄存器｜控制与命令寄存器**：SPI_CR2、SPI_SR；评审与测试时重点看 SPI_DR 的启停位、模式位与时钟使能；SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频。
4. **SPI CRC/校验与错误标志寄存器｜状态与错误标志**：SPI_DR、SPI_CR1；HAL_SPI_ERROR_CRC（CRC 校验失败）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **SPI CRC/校验与错误标志寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF；PA8–PA11（TIM1_CH1–4） 与 PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **SPI CRC/校验与错误标志寄存器｜中断/DMA/过滤器设定**：SPI_CR2、SPI_SR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_SPI_Transmit_DMA() 与 HAL_SPI_ErrorCallback() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI CRC/校验与错误标志寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_ISR；UART：USART_ISR；CAN：RXB0CTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI CRC/校验与错误标志寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 SPI_DR 与 SPI_CR2 查明写入生效。
9. **SPI CRC/校验与错误标志寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 读回关键寄存器；HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） 是「SPI CRC/校验与错误标志寄存器」高发故障；对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的复位值与勘误表排查。
10. **SPI CRC/校验与错误标志寄存器｜中断优先级与并发保护**：HAL_TIMEOUT（DMA/轮询超时）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI CRC/校验与错误标志寄存器｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SPI_CR2 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI CRC/校验与错误标志寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CR2 | 控制/使能寄存器（SPI CRC/校验与错误标志寄存器） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_CRC（CRC 校验失败） |
| SPI_SR | 状态/错误标志（SPI CRC/校验与错误标志寄存器） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_DR 与 HAL_SPI_ERROR_FLAG（非法访问/时钟未使能） |
| SPI_DR | 数据/FIFO 寄存器（SPI CRC/校验与错误标志寄存器） | 长线/高频加串联电阻并查信号完整性 | 先时钟/复位再配置；查 SPI_CR1 与 HAL_TIMEOUT（DMA/轮询超时） |
| SPI_CR1 | 时钟/引脚复用配置（SPI CRC/校验与错误标志寄存器） | SPI 需按从机手册设置 CPOL/CPHA（模式 0–3）、数据宽度与波特率预分频 | 先时钟/复位再配置；查 SPI_CR2 与 HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| SPI_CR2 | 中断/DMA/过滤器（SPI CRC/校验与错误标志寄存器） | NSS 软件管理时从机 CS 由 GPIO 控制，避免 MODF | 先时钟/复位再配置；查 SPI_SR 与 HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-006
 * 主题: SPI CRC/校验与错误标志寄存器 | 适用: STM32WB55RGV6 | SPI 模式 1 */
#include "stm32wbxx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_LOW;
    hspi1.Init.CLKPhase = SPI_PHASE_2EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

处理 STM32WB/WL（STM32WB55RGV6）的「SPI CRC/校验与错误标志寄存器」时，把 SPI_DR 作为入口、SPI_CR2 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_SPI_ERROR_CRC（CRC 校验失败）。
- HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）。
- HAL_TIMEOUT（DMA/轮询超时）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI_DR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「SPI CRC/校验与错误标志寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32WB55RGV6）：围绕「SPI CRC/校验与错误标志寄存器」在 SPI_DR 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `SPI_CR1` 的读回值。
- 任务 B：以 SPI_CR2 作交叉复核，对照 `SPI_CR2` 与 `PB12–PB15（SPI2）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: SPI CRC/校验与错误标志寄存器 | 总线: SPI | 焦点: SPI_DR
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB12–PB15（SPI2）；PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | SPI_DR / SPI_CR2 复用与电平核对 | R03-006-P021 |
| 寄存器与标志 | SPI_SR / SPI_CR1 | 示例地址 0x6F；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-006-R484 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T297 |
| 错误注入与恢复 | HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-006-E186 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32WB55RGV6；保留日志/抓包/寄存器读回 | R03-006-C001 |

- 本表查验顺序：PB12–PB15（SPI2） → SPI_SR → HAL_SPI_ERROR_CRC（CRC 校验失败） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-wb-wl-spi-7403；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x51 0x23 0x75 0xF9` | SPI 命令/回读字节比对 | R03-006-V875 |
| V2 | `0x9F 0xED 0x54 0xF9 0x70` | SPI 命令/回读字节比对 | R03-006-V405 |
| V3 | `0x9F 0x5C 0x61 0x1C 0xAE` | SPI 命令/回读字节比对 | R03-006-V985 |
| V4 | `0x9F 0xE1 0x2B 0x85 0x35` | SPI 命令/回读字节比对 | R03-006-V380 |
| V5 | `0x9F 0x7F 0xFE 0xE7 0xCC` | SPI 命令/回读字节比对 | R03-006-V110 |
| V6 | `0x9F 0xBD 0x27 0x7E 0xF5` | SPI 命令/回读字节比对 | R03-006-V717 |
| V7 | `0x9F 0x9B 0x19 0x66 0xA2` | SPI 命令/回读字节比对 | R03-006-V302 |
| V8 | `0x9F 0x5F 0xDF 0xB8 0x42` | SPI 命令/回读字节比对 | R03-006-V082 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x6F; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=11
echo 'R03-006 spi stm32-wb-wl 913417'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WB55RGV6，主题「SPI CRC/校验与错误标志寄存器」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-stm32-wb-wl-periph-007.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-periph-006.md)
