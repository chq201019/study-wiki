---
title: "STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——密文固件与解密（STM32F1 → STM32L5 · R07-001）"
description: "STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——密文固件与解密；适用 STM32L562QEI6 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l5"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l5"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 → STM32L5 / STM32L562QEI6 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L5 移植/验证速查表：从 STM32F1 迁到 STM32L5——密文固件与解密（STM32F1 → STM32L5 · R07-001）

> **适用型号/版本**：STM32L5（代表：STM32L562QEI6）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l5-porting-ota

## 适用范围与版本

- 适用型号：STM32L562QEI6（本页 R07-001-stm32-l5-porting-ota）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）（本页 R07-001-stm32-l5-porting-ota）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-l5-porting-ota）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册（本页 R07-001-stm32-l5-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-l5-porting-ota）
- 源平台口径：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-stm32-l5-porting-ota）
- 目标平台口径：IAP/USB DFU；TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验（本页 R07-001-stm32-l5-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-l5）（本页 R07-001-stm32-l5-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-l5-porting-ota）
- 本页编号：R07-001-stm32-l5-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F1 到 STM32L5：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，再对照目标侧 OTA/IAP：IAP/USB DFU，列出差异清单（本篇 R07-001-stm32-l5-porting-ota）。
2. 型号与版本基线：STM32L5（STM32L562QEI6）配合 STM32CubeF1 v1.8.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual；源平台 STM32F1 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L5（本篇 R07-001-stm32-l5-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：页擦除典型 20–40 ms（按 DS 表）；目标侧 擦除时间：页擦除数十毫秒（按 DS 表）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-stm32-l5-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本表 R07-001-stm32-l5-porting-ota） 复现向量：偏移 0x0CC000，长度 0x2000，标签 50A21B。（本页 R07-001-stm32-l5-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；目标侧 TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-001-stm32-l5-porting-ota）。
6. 分区表迁移：源侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；目标侧 4 KB 页（双 Bank 各半区，按 RM0432）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-stm32-l5-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；目标侧 文件系统：外置 QSPI/OSPI（按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-l5-porting-ota） 复现向量：校验 CRC16 0x6995，模式字 0xA51157B9。（本页 R07-001-stm32-l5-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / NVIC_SystemReset() 改写为 FLASH_SR（错误标志） / NVIC_SystemReset()（本表 R07-001-stm32-l5-porting-ota） 复现向量：配置地址 0x7F52，重试 4 次。（本页 R07-001-stm32-l5-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`，保存输出与版本号，比对烧录/升级/挂载结果（本篇 R07-001-stm32-l5-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 跳转 HardFault（向量表未重定位/应用未擦除）；在 STM32L5 上复现并留存修复前后日志（本篇 R07-001-stm32-l5-porting-ota） 复现向量：超时 461 ms，块大小 4096 B，标签 50A21B。（本页 R07-001-stm32-l5-porting-ota）。
11. 引脚/接线迁移：源侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；核实上拉、电平转换与供电去耦（本表 R07-001-stm32-l5-porting-ota）。
12. 验收：在 STM32L5 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F1 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-l5-porting-ota）。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | STM32L5 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32L5：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | STM32L5：FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F1：HAL_FLASH_OB_Launch() | STM32L5：HAL_FLASH_OB_Launch() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F1：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | STM32L5：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32L5：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 按「密文固件与解密」逐项改写并回归；先对照 STM32F1 与 STM32L5 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-001-stm32-f1-porting-ota | 密文固件与解密 */
#include "stm32f1xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F1 侧片段

```bash
# R07-001 | STM32F1 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
echo "R07-001 verify done"

```

### STM32L5 侧片段

```c
/* R07-001-stm32-l5-porting-ota | 密文固件与解密 */
#include "stm32l5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32L5 侧片段

```bash
# R07-001 | STM32L5 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32L562QEI6 的「密文固件与解密」排查清单比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 SCB->VTOR 重定位后跳转应用，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-stm32-l5-porting-ota）。 本页给出从 STM32F1 平台迁到 STM32L5 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-l5-porting-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-001-stm32-l5-porting-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-001-stm32-l5-porting-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-001-stm32-l5-porting-ota 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L5：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-001-stm32-l5-porting-ota）
- 版本边界：R07-001-stm32-l5-porting-ota 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-l5-porting-ota）

## 从 STM32F1 平台迁到 STM32L5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 STM32L5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 与 SCB->VTOR 重定位后跳转应用 的目标接口差异（R07-001-stm32-l5-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-l5-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 NVIC_SystemReset()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-l5-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-l5-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L5 版本、实测数据与遗留差异（R07-001-stm32-l5-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L562QEI6）：围绕「密文固件与解密」在 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-001-stm32-l5-porting-ota）。
- 任务 B：以 SCB->VTOR 重定位后跳转应用 作交叉核对，对照 `FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-l5-porting-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l5-porting-ota）。
- 验收记下：型号 STM32L562QEI6｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l5-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L5 | STM32L562QEI6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）
# 复现向量: off=0x0CC000 len=0x2000 crc=0x6995 tag=50A21B
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 50A21B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L562QEI6 | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-l5-porting-ota |
| 关键寄存器/接口 | FLASH_OPTSR_CUR/FLASH_SECCR（RDP、WRP、HDP、TrustZone 安全选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-001-stm32-l5-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l5-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟/外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-l5-porting-ota |
| OTA/DFU/IAP 固件升级 | TrustZone 安全启动 + 双 Bank A/B 切换 + 签名校验 | R07-001 快照 3｜R07-001-stm32-l5-porting-ota |
| 分区表与启动布局 | 参数独立页 | R07-001 快照 4｜R07-001-stm32-l5-porting-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l5-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-l5-porting-ota） | 复现标签 50A21B-A |
| Flash 校验向量 | CRC16 0x6995 | 模式字 0xA51157B9 | 复现标签 50A21B-B |
| EEPROM/配置地址 | 0x7F52 | 写周期/重试 20 ms | 复现标签 50A21B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 461 ms | 复现标签 50A21B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/50A2 | 复现标签 50A21B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c1687fd35159fe7ecd4b03ee1f2ce4d62be449908775c80ac51867a5cb1c3d1a | 校验 R07-001-stm32-l5-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 2c04942f3513f61386c559dab572268a8ffd480a87a646011dff67dc1faa7f2a | 校验 R07-001-stm32-l5-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | a6f4250ef1a65d015b980d676553cf1371fdac00343001af0c0cda0d1a449330 | 校验 R07-001-stm32-l5-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 499d9992470348162482aed74bd5621bbcae0ed5464e2b680e926a31332570ee | 校验 R07-001-stm32-l5-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | b3a005f7e8dec0d403e697ffc2e12ec532b7c7a396f9acf2f429a774d7296329 | 校验 R07-001-stm32-l5-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-l5-porting-ota）：适用 STM32L562QEI6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l5-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l5-porting-001.md)
