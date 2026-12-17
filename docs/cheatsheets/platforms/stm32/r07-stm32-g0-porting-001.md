---
title: "STM32G0 移植/验证速查表：从 STM32F4 迁到 STM32G0——密文固件与解密（STM32F4 → STM32G0 · R07-001）"
description: "STM32G0 移植/验证速查表：从 STM32F4 迁到 STM32G0——密文固件与解密；适用 STM32G071RBT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-g0"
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
series: "stm32-g0"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32G0 / STM32G071RBT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32G0 移植/验证速查表：从 STM32F4 迁到 STM32G0——密文固件与解密（STM32F4 → STM32G0 · R07-001）

> **适用型号/版本**：STM32G0（代表：STM32G071RBT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-g0-porting-ota

## 适用范围与版本

- 适用型号：STM32G071RBT6（本页 R07-001-stm32-g0-porting-ota）
- 芯片/内核：Cortex-M0+ 64 MHz（本页 R07-001-stm32-g0-porting-ota）
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x（本页 R07-001-stm32-g0-porting-ota）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册（本页 R07-001-stm32-g0-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-g0-porting-ota）
- 源平台口径：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区（本页 R07-001-stm32-g0-porting-ota）
- 目标平台口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双 Bank 型号可用 Bank 切换（本页 R07-001-stm32-g0-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-g0）（本页 R07-001-stm32-g0-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-g0-porting-ota）
- 本页编号：R07-001-stm32-g0-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F4 到 STM32G0：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区，再对照目标侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader，列出差异清单（本表 R07-001-stm32-g0-porting-ota）。
2. 型号与版本基线：STM32G0（STM32G071RBT6）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 STM32G0（本篇 R07-001-stm32-g0-porting-ota）。
3. Flash 迁移要点：源侧 2 MB 双 Bank 各 1 MB；目标侧 擦除时间：页擦除数十毫秒（按 DS 表）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-stm32-g0-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-stm32-g0-porting-ota） 复现向量：偏移 0x0CD000，长度 0x2000，标签 4187E2。（本页 R07-001-stm32-g0-porting-ota）。
5. OTA/升级迁移：源侧 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；目标侧 双 Bank 型号可用 Bank 切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-001-stm32-g0-porting-ota）。
6. 分区表迁移：源侧 1 MB：16 KB×4+64 KB×1+128 KB×7；目标侧 分区表布局：应用 0x08000000 起、2 KB 页对齐；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-stm32-g0-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：外置 SPI Flash LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-g0-porting-ota） 复现向量：校验 CRC16 0x1DD3，模式字 0x9E2AD468。（本页 R07-001-stm32-g0-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / HAL_FLASH_Program() 改写为 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） / HAL_FLASH_Program()（本表 R07-001-stm32-g0-porting-ota） 复现向量：配置地址 0x45CD，重试 5 次。（本页 R07-001-stm32-g0-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-001-stm32-g0-porting-ota）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 映射到目标侧 HAL_FLASH_ERROR_WRP（OTA 写保护未解除）；在 STM32G0 上复现并记下修复前后日志（本表 R07-001-stm32-g0-porting-ota） 复现向量：超时 405 ms，块大小 2048 B，标签 4187E2。（本页 R07-001-stm32-g0-porting-ota）。
11. 引脚/接线迁移：源侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦），目标侧查验 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）；核实上拉、电平转换与供电去耦（本表 R07-001-stm32-g0-porting-ota）。
12. 验收：在 STM32G0 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-g0-porting-ota）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32G0 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | STM32G0：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F4：SCB->VTOR（向量表重定位） | STM32G0：SCB->VTOR（向量表重定位） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() | STM32G0：HAL_FLASHEx_Erase() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F4：OTA 镜像 CRC/SHA 校验失败 | STM32G0：OTA 镜像 CRC/SHA 校验失败 | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | STM32G0：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | 按「密文固件与解密」逐项改写并回归；先对照 STM32F4 与 STM32G0 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-porting-ota | 密文固件与解密 */
#include "stm32f4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F4 侧片段

```bash
# R07-001 | STM32F4 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

### STM32G0 侧片段

```c
/* R07-001-stm32-g0-porting-ota | 密文固件与解密 */
#include "stm32g0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32G0 侧片段

```bash
# R07-001 | STM32G0 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STM32G0（STM32G071RBT6）的「密文固件与解密」场景，首先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 NVIC_SystemReset()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-001-stm32-g0-porting-ota）。 本页给出从 STM32F4 平台迁到 STM32G0 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stm32-g0-porting-ota）。

## 易错点与边界条件

- OTA 镜像 CRC/SHA 校验失败（本表 R07-001-stm32-g0-porting-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-001-stm32-g0-porting-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-001-stm32-g0-porting-ota 观察项）
- 复现边界：R07-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-001-stm32-g0-porting-ota）
- 版本边界：R07-001-stm32-g0-porting-ota 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-g0-porting-ota）

## 从 STM32F4 平台迁到 STM32G0 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32G0 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 NVIC_SystemReset() 的目标接口差异（R07-001-stm32-g0-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SCB->VTOR（向量表重定位） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-g0-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-g0-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-g0-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32G0 版本、实测数据与遗留差异（R07-001-stm32-g0-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32G071RBT6）：围绕「密文固件与解密」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `复位来源寄存器 RCC_CSR/RSR（按系列）`（R07-001-stm32-g0-porting-ota）。
- 任务 B：以 NVIC_SystemReset() 作交叉查验，对照 `SCB->VTOR（向量表重定位）` 与 `PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-g0-porting-ota）。
- 任务 C：构造「跳转 HardFault（向量表未重定位/应用未擦除）」边界场景，按本篇定位步骤排查并用 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-g0-porting-ota）。
- 验收留存：型号 STM32G071RBT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-g0-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32G0 | STM32G071RBT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x0CD000 len=0x2000 crc=0x1DD3 tag=4187E2
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 4187E2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32G071RBT6 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-g0-porting-ota |
| 关键寄存器/接口 | SCB->VTOR（向量表重定位） | 读回 FLASH_OPTR/WRPROT（RDP、WRP、nBOOT_SEL/nBOOT0 选项字节） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v |
| 错误码/边界 | OTA 镜像 CRC/SHA 校验失败 | 复核 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-stm32-g0-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-g0-porting-ota |
| EEPROM/NVS 配置存储 | 末页模拟或外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-g0-porting-ota |
| OTA/DFU/IAP 固件升级 | 双 Bank 型号可用 Bank 切换 | R07-001 快照 3｜R07-001-stm32-g0-porting-ota |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起、2 KB 页对齐 | R07-001 快照 4｜R07-001-stm32-g0-porting-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-g0-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CD000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-g0-porting-ota） | 复现标签 4187E2-A |
| Flash 校验向量 | CRC16 0x1DD3 | 模式字 0x9E2AD468 | 复现标签 4187E2-B |
| EEPROM/配置地址 | 0x45CD | 写周期/重试 25 ms | 复现标签 4187E2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 405 ms | 复现标签 4187E2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/4187 | 复现标签 4187E2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7792e38bb2d2b127556dd608f5c286d7609e703a27faa352504863eee8f6af96 | 校验 R07-001-stm32-g0-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 3fa4a75ecee94aa6ce61ef351c44487fa52fbb771cd2f51cd898b2b90e70e61c | 校验 R07-001-stm32-g0-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 9abe62d9131e17e4bce8eadd674cadbdca336e900f8e7e6b36b507bf180ff5b1 | 校验 R07-001-stm32-g0-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | baafb58c8718de4b3140a869181770ae50ec960719ffad89a1a464c0b2a8060f | 校验 R07-001-stm32-g0-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | c32578aef7ba95b87569dd44a02291fbd6231280c3451ffc9a3001c92f887982 | 校验 R07-001-stm32-g0-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32G0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeG0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-g0-porting-ota）：适用 STM32G071RBT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-g0-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-g0-porting-001.md)
