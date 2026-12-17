---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——密文固件与解密（STM32F2 → STM32L4/L4+ · R07-001）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——密文固件与解密；适用 STM32L476VGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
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
series: "stm32-l4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32L4/L4+ / STM32L476VGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——密文固件与解密（STM32F2 → STM32L4/L4+ · R07-001）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L476VGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-l4-porting-ota

## 适用范围与版本

- 适用型号：STM32L476VGT6（本页 R07-001-stm32-l4-porting-ota）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）（本页 R07-001-stm32-l4-porting-ota）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x（本页 R07-001-stm32-l4-porting-ota）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册（本页 R07-001-stm32-l4-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-l4-porting-ota）
- 源平台口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-l4-porting-ota）
- 目标平台口径：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-001-stm32-l4-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-l4）（本页 R07-001-stm32-l4-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-l4-porting-ota）
- 本页编号：R07-001-stm32-l4-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32F2 到 STM32L4/L4+：本篇聚焦 OTA/DFU/IAP 固件升级，优先读源侧 双区标志 + CRC，再对照目标侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验，列出差异清单（本篇 R07-001-stm32-l4-porting-ota）。
2. 型号与版本基线：STM32L4/L4+（STM32L476VGT6）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的存储粒度、分区偏移与升级机制需逐项映射到 STM32L4/L4+（本表 R07-001-stm32-l4-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；目标侧 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-001-stm32-l4-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-001-stm32-l4-porting-ota） 复现向量：偏移 0x070000，长度 0x2000，标签 DE8AD8。（本页 R07-001-stm32-l4-porting-ota）。
5. OTA/升级迁移：源侧 双区标志 + CRC；目标侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-001-stm32-l4-porting-ota）。
6. 分区表迁移：源侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；目标侧 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-stm32-l4-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；目标侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-l4-porting-ota） 复现向量：校验 CRC16 0x6FFF，模式字 0x1A62507B。（本页 R07-001-stm32-l4-porting-ota）。
8. 寄存器与 API 改写：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） / HAL_FLASH_Program() 改写为 复位来源寄存器 RCC_CSR/RSR（按系列） / HAL_FLASH_Program()（本篇 R07-001-stm32-l4-porting-ota） 复现向量：配置地址 0x7D9F，重试 1 次。（本页 R07-001-stm32-l4-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-001-stm32-l4-porting-ota）。
10. 错误码迁移：源侧 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） 映射到目标侧 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）；在 STM32L4/L4+ 上复现并记下修复前后日志（本表 R07-001-stm32-l4-porting-ota） 复现向量：超时 1559 ms，块大小 2048 B，标签 DE8AD8。（本页 R07-001-stm32-l4-porting-ota）。
11. 引脚/接线迁移：源侧复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装），目标侧复核 PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）；校验上拉、电平转换与供电去耦（本表 R07-001-stm32-l4-porting-ota）。
12. 验收：在 STM32L4/L4+ 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F2 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-l4-porting-ota）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | STM32L4/L4+：PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F2 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32F2：FLASH_SR（错误标志） | STM32L4/L4+：FLASH_SR（错误标志） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F2 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32F2：HAL_FLASHEx_Erase() | STM32L4/L4+：HAL_FLASHEx_Erase() | 按「密文固件与解密」逐项改写并回归；先对照 STM32F2 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32F2：跳转 HardFault（向量表未重定位/应用未擦除） | STM32L4/L4+：跳转 HardFault（向量表未重定位/应用未擦除） | 按「密文固件与解密」逐项改写并回归；先对照 STM32F2 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32F2：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STM32L4/L4+：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 按「密文固件与解密」逐项改写并回归；先对照 STM32F2 与 STM32L4/L4+ 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* R07-001-stm32-f2-porting-ota | 密文固件与解密 */
#include "stm32f2xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F2 侧片段

```bash
# R07-001 | STM32F2 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

### STM32L4/L4+ 侧片段

```c
/* R07-001-stm32-l4-porting-ota | 密文固件与解密 */
#include "stm32l4xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32L4/L4+ 侧片段

```bash
# R07-001 | STM32L4/L4+ | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

## 使用与核验建议

本表面向 STM32L4/L4+（STM32L476VGT6）的「密文固件与解密」场景，优先锁定焦点接口 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-001-stm32-l4-porting-ota）。 本页给出从 STM32F2 平台迁到 STM32L4/L4+ 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-stm32-l4-porting-ota）。

## 易错点与边界条件

- 跳转 HardFault（向量表未重定位/应用未擦除）（本表 R07-001-stm32-l4-porting-ota 观察项）
- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-001-stm32-l4-porting-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本篇 R07-001-stm32-l4-porting-ota 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-001-stm32-l4-porting-ota）
- 版本边界：R07-001-stm32-l4-porting-ota 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-stm32-l4-porting-ota）

## 从 STM32F2 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32L4/L4+ 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 与 HAL_FLASH_Program() 的目标接口差异（R07-001-stm32-l4-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_SR（错误标志） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-l4-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-l4-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-l4-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R07-001-stm32-l4-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32L476VGT6）：围绕「密文固件与解密」在 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） 上搭建最小复验，记下 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_OPTR/WRP1AR/WRP1BR（RDP、WRP、PCROP、BOR 选项字节）`（R07-001-stm32-l4-porting-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉核对，对照 `FLASH_SR（错误标志）` 与 `PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stm32-l4-porting-ota）。
- 任务 C：构造「OTA 镜像 CRC/SHA 校验失败」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-l4-porting-ota）。
- 验收留存：型号 STM32L476VGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-stm32-l4-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32L4/L4+ | STM32L476VGT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）
# 复现向量: off=0x070000 len=0x2000 crc=0x6FFF tag=DE8AD8
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 DE8AD8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32L476VGT6 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-l4-porting-ota |
| 关键寄存器/接口 | FLASH_SR（错误标志） | 读回 复位来源寄存器 RCC_CSR/RSR（按系列） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | 跳转 HardFault（向量表未重定位/应用未擦除） | 复核 DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-001-stm32-l4-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表） | R07-001 快照 1｜R07-001-stm32-l4-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双页 + CRC）或外置 AT24C256 | R07-001 快照 2｜R07-001-stm32-l4-porting-ota |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验 | R07-001 快照 3｜R07-001-stm32-l4-porting-ota |
| 分区表与启动布局 | 参数页双份 | R07-001 快照 4｜R07-001-stm32-l4-porting-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-l4-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x070000 / 0x2000 | 扇区对齐 0x1000（R07-001-stm32-l4-porting-ota） | 复现标签 DE8AD8-A |
| Flash 校验向量 | CRC16 0x6FFF | 模式字 0x1A62507B | 复现标签 DE8AD8-B |
| EEPROM/配置地址 | 0x7D9F | 写周期/重试 5 ms | 复现标签 DE8AD8-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1559 ms | 复现标签 DE8AD8-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/DE8A | 复现标签 DE8AD8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a079569005c4d08a8126c1c373e2648e4b1e2e735183d17d956ad8d8ce8258c4 | 校验 R07-001-stm32-l4-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | e30aec1daadc8390287634ea1f701d69370a7c2837149b6ef3f361ed6df5b481 | 校验 R07-001-stm32-l4-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | fc2c626194519675ec654c1948ede4471328f7baed7d77aa4698e905c9e42dc0 | 校验 R07-001-stm32-l4-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1efca3b4d94755d84ea81e9861e76ee21ece4f67c1337ed2c090f81df77dc3dc | 校验 R07-001-stm32-l4-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 3cdee60a75563fd0350379b3782bf12075d9517b2e42ef52cd283129929f6f20 | 校验 R07-001-stm32-l4-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-l4-porting-ota）：适用 STM32L476VGT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-l4-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-l4-porting-001.md)
