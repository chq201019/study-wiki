---
title: "STM32G4 外设/寄存器速查表：DMA / DMAMUX（STM32G431CBU6）"
description: "STM32G4 外设/寄存器速查表：DMA / DMAMUX；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "STM32G4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：DMA / DMAMUX（STM32G431CBU6）

> **适用型号/版本**：STM32G4（代表型号：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G431CBU6（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：外设/寄存器（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA / DMAMUX**：关键寄存器/接口 DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA；配置与用法：外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增；易错/边界：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志。
2. **GPIO** 寄存器组：GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2；使用要点：模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位；限制条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V；初始化前先确认外设时钟/引脚复用与复位值。
3. **Flash 与启动** — 配置入口 FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR）；Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动；边界条件：误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
4. **RNG / CRYP / HASH / PKA**：关键寄存器/接口 RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_*；配置与用法：硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名；易错/边界：部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理。
5. **ADC** 寄存器组：ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR）；使用要点：12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道；限制条件：ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦；初始化前先确认外设时钟/引脚复用与复位值。
6. **DMA / DMAMUX** — 配置入口 DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA；DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7）；边界条件：DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
7. **I2C**：关键寄存器/接口 I2C_CR1 / I2C_CR2 / I2C_OAR1 / I2C_CCR / I2C_TRISE（新系列 I2C_TIMINGR/ISR/ICR/RDR/TDR）；配置与用法：主机/从机、100k/400k/1M 速率、时钟延展、地址 7/10-bit、DMA；易错/边界：旧 F1/F4 I2C 外设勘误多（busy/仲裁）；新系列用 TIMINGR 自动计算时序；上拉与电容影响。
8. **系列专属外设/特性** 寄存器组：各系列 Reference Manual/TRM 对应章节（RCC/GPIO/外设）+ 数据手册 Errata；G4 有 CORDIC、FMAC、HRTIM、快速 ADC（5MSPS）、DAC、比较器、运放；适用于数字电源/电机；使用要点：先核对系列差异：F1 AFIO remap vs F4 AFR；F7/H7 Cache/MPU；L0/L4 低功耗寄存器；H5/L5/U5 TrustZone；WB/WL 双核 IPC；按目标 Reference Manual 与 CubeMX 配置时钟树；限制条件：不要跨系列直接复制寄存器地址/位定义；用 CubeMX 生成目标系列初始化代码并逐项比对时钟树；初始化前先确认外设时钟/引脚复用与复位值。
9. **SPI** — 配置入口 SPI_CR1 / SPI_CR2 / SPI_SR / SPI_DR / SPI_CRCPR；主/从模式、CPOL/CPHA、数据宽度 8/16-bit、NSS 软件/硬件管理、DMA 请求；边界条件：NSS 管理与片选时序；SPI 时钟频率 ≤ PCLK/2；F4/H7 有 SPI/I2S 复用与 FIFO；调试时先用最小寄存器读回/状态寄存器确认外设就绪。
10. **DAC（按型号）**：关键寄存器/接口 DAC_CR / DAC_SWTRIGR / DAC_DHRx / DAC_DORx；配置与用法：12-bit DAC 输出、缓冲/非缓冲、噪声/三角波、DMA 波形生成；易错/边界：无缓冲模式带载弱；DAC 输出引脚需配置模拟模式；部分低端系列无 DAC。
11. **SYSCFG / AFIO / 封装** 寄存器组：SYSCFG_MEMRMP/CFGR/EXTICR；F1 AFIO_MAPR/AFIO_EVCR；使用要点：引脚重映射、外部中断路由、内存映射/位带（F1/F3/F4 有 bit-band region）；限制条件：F1 重映射影响多个外设引脚，需统一规划；配置前开 SYSCFG/AFIO 时钟；初始化前先确认外设时钟/引脚复用与复位值。
12. **PWR 低功耗** — 配置入口 PWR_CR / PWR_CSR（新系列 PWR_CR1-4/SR2）；WFI/WFE；Sleep / Stop / Standby（Shutdown on some）；电压调节器/调压范围；唤醒引脚/RTC；边界条件：Stop/Standby 关闭时钟/域不同；Standby 唤醒相当于复位；电压调压范围与主频匹配；调试时先用最小寄存器读回/状态寄存器确认外设就绪。

## 对照表

| 外设/寄存器组 | 关键寄存器/地址/位域 | 配置/用法要点 | 易错与边界 |
| --- | --- | --- | --- |
| DMA / DMAMUX | DMA_ISR / DMA_IFCR / DMA_CCRx / DMA_CNDTRx / DMA_CPARx / DMA_CMARx；F4+ Stream；H7 DMAMUX/BDMA | 外设/内存到内存搬运、循环/普通模式、优先级、传输宽度与地址递增 | 通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志 |
| GPIO | GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2 | 模式（输入/输出/复用/模拟）、推挽/开漏、上下拉、速度快慢；BSRR/BRR 原子置位复位 | 复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V |
| Flash 与启动 | FLASH_ACR / FLASH_KEYR / FLASH_SR / FLASH_CR；选项字节（RDP/nWRP/BOR） | Flash 编程前解锁 KEYR、按页/扇区擦除；中断向量表位置与 BOOT0 配置决定启动 | 误开 RDP Level 2 会永久锁死调试；不同系列页大小/扇区结构不同 |
| RNG / CRYP / HASH / PKA | RNG_CR/SR/DR；CRYP_* / HASH_* / PKA_* | 硬件随机数、AES/DES/HASH、公钥加速（按系列）；安全启动/固件签名 | 部分系列无密码外设；使用前查参考手册与勘误；安全密钥存储与生命周期管理 |
| ADC | ADC_CR1 / ADC_CR2 / ADC_SQRx / ADC_SMPRx / ADC_DR / ADC_SR（新系列 ADC_ISR/CFGR/SMPR/DR） | 12/16-bit（按系列）、规则/注入通道、扫描/DMA、外部触发、校准、温度/VREFINT 通道 | ADC 时钟分频需 ≤ datasheet 上限；采样时间匹配输入阻抗；校准与参考电压去耦 |
| DMA / DMAMUX | DMA_ISR/IFCR/CCRx/CNDTR/CPAR/CMAR；F4+ Stream 结构；H7 DMAMUX/BDMA | DMA 传输需配置源/目的地址、宽度、循环模式与中断；注意 Cache 一致性（F7/H7） | DMA 与 CPU 同时访问同一缓存行需 clean/invalidate；不同系列 DMA 通道映射查 Reference Manual |

## 命令 / 代码片段

```c
/* STM32G4 GPIO 初始化片段（STM32Cube HAL v1.28.x，） */
#include "stm32xx_hal.h"   // 按系列替换为 stm32f4xx_hal.h 等
void board_pin_init(void) {
    __HAL_RCC_GPIOC_CLK_ENABLE();
    GPIO_InitTypeDef io = {0};
    io.Pin  = GPIO_PIN_13;
    io.Mode = GPIO_MODE_OUTPUT_PP;
    io.Pull = GPIO_NOPULL;
    io.Speed = GPIO_SPEED_FREQ_LOW;
    HAL_GPIO_Init(GPIOC, &io);
    HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_SET);
    // 备注：DMA / DMAMUX；使用 SWD 时保留 PA13/PA14
}
```

## 使用与核验建议

在 STM32G431CBU6 上落实「DMA / DMAMUX」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：通道/请求映射按系列不同；F7/H7 Cache 一致性需 clean/invalidate；传输完成中断清标志。
- 边界条件：复位默认模拟模式（现代系列）；F1 复用需开 AFIO 时钟并写 MAPR；非 FT 引脚不可 5V。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 STM32F4 迁到 STM32G4 时：先核对目标平台 Pin Definitions/设备树中与「DMA / DMAMUX」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「DMA / DMAMUX」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- STM32G4 Reference Manual / TRM 外设寄存器章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：外设/寄存器 / r01-stm32-g4-periph-007](./r01-stm32-g4-periph-007.md)

---

**上一篇**：[STM32G4 外设/寄存器速查表：DMA / DMAMUX（Nucleo-G474RE · R](./r01-stm32-g4-periph-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 外设/寄存器速查表：低功耗模式（STM32G474RET6）](./r01-stm32-g4-periph-006.md)
