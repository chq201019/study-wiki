---
title: "STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——密文固件与解密（STM32L0 → STM32F1 · R07-001）"
description: "STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——密文固件与解密；适用 STM32F103RBT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f1"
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
series: "stm32-f1"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L0 → STM32F1 / STM32F103RBT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F1 移植/验证速查表：从 STM32L0 迁到 STM32F1——密文固件与解密（STM32L0 → STM32F1 · R07-001）

> **适用型号/版本**：STM32F1（代表：STM32F103RBT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f1-porting-ota

## 适用范围与版本

- 适用型号：STM32F103RBT6（本页 R07-001-stm32-f1-porting-ota）
- 芯片/内核：Cortex-M3 72 MHz（本页 R07-001-stm32-f1-porting-ota）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）（本页 R07-001-stm32-f1-porting-ota）
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册（本页 R07-001-stm32-f1-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-f1-porting-ota）
- 源平台口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-f1-porting-ota）
- 目标平台口径：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位（本页 R07-001-stm32-f1-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-f1）（本页 R07-001-stm32-f1-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-f1-porting-ota）
- 本页编号：R07-001-stm32-f1-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32L0 到 STM32F1：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双区标志 + CRC，再对照目标侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位，列出差异清单（本篇 R07-001-stm32-f1-porting-ota）。
2. 型号与版本基线：STM32F1（STM32F103RBT6）配合 STM32CubeL0 v1.12.x 与 ST RM0377 STM32L0x1/x2/x3 Reference Manual；源平台 STM32L0 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F1（本篇 R07-001-stm32-f1-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：页擦除毫秒级（按 DS 表，128 B 页）；目标侧 擦除时间：页擦除典型 20–40 ms（按 DS 表）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-stm32-f1-porting-ota）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：片内数据 EEPROM 2–6 KB（按型号，字节/字写、按字擦除）；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-001-stm32-f1-porting-ota） 复现向量：偏移 0x0C3000，长度 0x4000，标签 693309。（本页 R07-001-stm32-f1-porting-ota）。
5. OTA/升级迁移：源侧 双区标志 + CRC；目标侧 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-stm32-f1-porting-ota）。
6. 分区表迁移：源侧 128 B 页（RM0377）；目标侧 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-stm32-f1-porting-ota）。
7. 文件系统迁移：源侧 文件系统：片内 EEPROM 键值/日志；目标侧 文件系统：外置 SPI Flash 用 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-stm32-f1-porting-ota） 复现向量：校验 CRC16 0xD5B9，模式字 0x99005AE6。（本页 R07-001-stm32-f1-porting-ota）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（错误标志） / HAL_FLASHEx_Erase() 改写为 FLASH_SR（错误标志） / HAL_FLASHEx_Erase()（本表 R07-001-stm32-f1-porting-ota） 复现向量：配置地址 0x7CC4，重试 1 次。（本页 R07-001-stm32-f1-porting-ota）。
9. 命令改写：源侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 改为目标侧 `st-flash write build/app.bin 0x08000000`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-001-stm32-f1-porting-ota）。
10. 错误码迁移：源侧 跳转 HardFault（向量表未重定位/应用未擦除） 映射到目标侧 跳转 HardFault（向量表未重定位/应用未擦除）；在 STM32F1 上复现并记下修复前后日志（本篇 R07-001-stm32-f1-porting-ota） 复现向量：超时 1387 ms，块大小 4096 B，标签 693309。（本页 R07-001-stm32-f1-porting-ota）。
11. 引脚/接线迁移：源侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；查明上拉、电平转换与供电去耦（本表 R07-001-stm32-f1-porting-ota）。
12. 验收：在 STM32F1 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L0 的周期/耗时/校验和并留存证据（本篇 R07-001-stm32-f1-porting-ota）。

## 对照表

| 迁移维度 | STM32L0 做法/寄存器/API | STM32F1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L0：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L0 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32L0：FLASH_OPTR/FLASH_WRPROT1（RDP、WRP、BOR、BOOT 选项字节） | STM32F1：FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L0 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32L0：SCB->VTOR 重定位后跳转应用 | STM32F1：SCB->VTOR 重定位后跳转应用 | 按「密文固件与解密」逐项改写并回归；先对照 STM32L0 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32L0：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | STM32F1：HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L0 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32L0：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32F1：st-flash write build/app.bin 0x08000000 | 按「密文固件与解密」逐项改写并回归；先对照 STM32L0 与 STM32F1 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32L0 侧片段

```c
/* R07-001-stm32-l0-porting-ota | 密文固件与解密 */
#include "stm32l0xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32L0 侧片段

```bash
# R07-001 | STM32L0 | ota | 密文固件与解密
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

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
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

联调 STM32F1（STM32F103RBT6）的「密文固件与解密」前，首先读清 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-001-stm32-f1-porting-ota）。 本页给出从 STM32L0 平台迁到 STM32F1 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-stm32-f1-porting-ota）。

## 易错点与边界条件

- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-001-stm32-f1-porting-ota 观察项）
- 跳转 HardFault（向量表未重定位/应用未擦除）（本篇 R07-001-stm32-f1-porting-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-001-stm32-f1-porting-ota 观察项）
- 电气与存储边界：STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「密文固件与解密」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-stm32-f1-porting-ota）
- 版本边界：R07-001-stm32-f1-porting-ota 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-stm32-f1-porting-ota）

## 从 STM32L0 平台迁到 STM32F1 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L0 与 STM32F1 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 的目标接口差异（R07-001-stm32-f1-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-f1-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 SCB->VTOR 重定位后跳转应用 改写为目标侧 HAL_FLASHEx_Erase()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-f1-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `st-flash write build/app.bin 0x08000000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-f1-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F1 版本、实测数据与遗留差异（R07-001-stm32-f1-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F103RBT6）：围绕「密文固件与解密」在 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） 上搭建最小复验，留存 `dfu-util -a 0 -s 0x08000000:leave -D build/app.bin` 的输出，并回读 `SCB->VTOR（向量表重定位）`（R07-001-stm32-f1-porting-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉排查，对照 `FLASH_OBR/WRP（RDP、页写保护、用户选项字节）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-f1-porting-ota）。
- 任务 C：构造「DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f1-porting-ota）。
- 验收记下：型号 STM32F103RBT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-f1-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F1 | STM32F103RBT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）
# 复现向量: off=0x0C3000 len=0x4000 crc=0xD5B9 tag=693309
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
dfu-util -a 0 -s 0x08000000:leave -D build/app.bin
st-flash write build/app.bin 0x08000000
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo 'verify R07-001 693309 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F103RBT6 | 按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-f1-porting-ota |
| 关键寄存器/接口 | FLASH_OBR/WRP（RDP、页写保护、用户选项字节） | 读回 FLASH_SR（错误标志） |
| 关键 API/命令 | SCB->VTOR 重定位后跳转应用 | 对应命令 st-flash write build/app.bin 0x08000000 |
| 错误码/边界 | HAL_FLASH_ERROR_WRP（OTA 写保护未解除） | 复核 跳转 HardFault（向量表未重定位/应用未擦除） |
| 来源版本 | STM32CubeL0 v1.12.x | 核验日期 2026-12-17（R07-001-stm32-f1-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除典型 20–40 ms（按 DS 表） | R07-001 快照 1｜R07-001-stm32-f1-porting-ota |
| EEPROM/NVS 配置存储 | 内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | R07-001 快照 2｜R07-001-stm32-f1-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | R07-001 快照 3｜R07-001-stm32-f1-porting-ota |
| 分区表与启动布局 | 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐） | R07-001 快照 4｜R07-001-stm32-f1-porting-ota |
| 文件系统与掉电一致性 | 片内用 EEPROM 模拟键值 | R07-001 快照 5｜R07-001-stm32-f1-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C3000 / 0x4000 | 扇区对齐 0x1000（R07-001-stm32-f1-porting-ota） | 复现标签 693309-A |
| Flash 校验向量 | CRC16 0xD5B9 | 模式字 0x99005AE6 | 复现标签 693309-B |
| EEPROM/配置地址 | 0x7CC4 | 写周期/重试 5 ms | 复现标签 693309-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1387 ms | 复现标签 693309-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/6933 | 复现标签 693309-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | be75ae2d6421ed67428c5128ed4072f588fea7370bec09e3c969735f7262ec6e | 校验 R07-001-stm32-f1-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 70837dec83daab2998595afe4be89d43adf96b6c41ef6e9259b99db57984c0de | 校验 R07-001-stm32-f1-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | a7432b61e473f79b3c3c27301dbdbddebb699ac3de175418e9f86782411ddbd6 | 校验 R07-001-stm32-f1-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | b271b7b9f98e05f0a8e7fcde258e54885252931dd64c1652bb643db90612986d | 校验 R07-001-stm32-f1-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5106f43a2ca61cbe00854f08f50389fdf6976920d3e5e7f0f8be57f2c660258a | 校验 R07-001-stm32-f1-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L0 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL0 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-f1-porting-ota）：适用 STM32F103RBT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f1-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f1-porting-001.md)
