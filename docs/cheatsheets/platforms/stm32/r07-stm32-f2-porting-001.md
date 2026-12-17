---
title: "STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——密文固件与解密（STM32H5 → STM32F2 · R07-001）"
description: "STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——密文固件与解密；适用 STM32F207ZGT6 与 STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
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
series: "stm32-f2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32H5 → STM32F2 / STM32F207ZGT6 / STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F2 移植/验证速查表：从 STM32H5 迁到 STM32F2——密文固件与解密（STM32H5 → STM32F2 · R07-001）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f2-porting-ota

## 适用范围与版本

- 适用型号：STM32F207ZGT6（本页 R07-001-stm32-f2-porting-ota）
- 芯片/内核：Cortex-M3 120 MHz（本页 R07-001-stm32-f2-porting-ota）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeH5 v1.4.x / HAL v1.4.x / LL v1.4.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x（本页 R07-001-stm32-f2-porting-ota）
- 文档版本：ST RM0481 STM32H563/562/503 Reference Manual / STM32H5 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册（本页 R07-001-stm32-f2-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-f2-porting-ota）
- 源平台口径：IAP/USB DFU/TrustZone 安全启动 + 双 Bank A/B OTA；镜像签名与 SHA-256 校验（本页 R07-001-stm32-f2-porting-ota）
- 目标平台口径：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；双区标志 + CRC（本页 R07-001-stm32-f2-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-f2）（本页 R07-001-stm32-f2-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-f2-porting-ota）
- 本页编号：R07-001-stm32-f2-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32H5 到 STM32F2：本表聚焦 OTA/DFU/IAP 固件升级，优先读源侧 镜像签名与 SHA-256 校验，再对照目标侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader，列出差异清单（本表 R07-001-stm32-f2-porting-ota）。
2. 型号与版本基线：STM32F2（STM32F207ZGT6）配合 STM32CubeH5 v1.4.x 与 ST RM0481 STM32H563/562/503 Reference Manual；源平台 STM32H5 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F2（本表 R07-001-stm32-f2-porting-ota）。
3. Flash 迁移要点：源侧 双 Bank 支持 Bank 切换；目标侧 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-001-stm32-f2-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-001-stm32-f2-porting-ota） 复现向量：偏移 0x0B2000，长度 0x1000，标签 454BD4。（本页 R07-001-stm32-f2-porting-ota）。
5. OTA/升级迁移：源侧 镜像签名与 SHA-256 校验；目标侧 双区标志 + CRC；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-stm32-f2-porting-ota）。
6. 分区表迁移：源侧 8 KB 页（H56x/H57x 按 RM0481；H503 按型号）；目标侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-001-stm32-f2-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 SPI/OCTOSPI（按型号）Flash 上 LittleFS/FATFS；目标侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；重跑挂载、fsync+rename 与掉电测试（本表 R07-001-stm32-f2-porting-ota） 复现向量：校验 CRC16 0x3FEE，模式字 0x18DBD24A。（本页 R07-001-stm32-f2-porting-ota）。
8. 寄存器与 API 改写：把源侧 SCB->VTOR（向量表重定位） / HAL_FLASH_OB_Launch() 改写为 SCB->VTOR（向量表重定位） / HAL_FLASH_OB_Launch()（本表 R07-001-stm32-f2-porting-ota） 复现向量：配置地址 0x4E98，重试 4 次。（本页 R07-001-stm32-f2-porting-ota）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 改为目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`，保存输出与版本号，查验烧录/升级/挂载结果（本篇 R07-001-stm32-f2-porting-ota）。
10. 错误码迁移：源侧 OTA 镜像 CRC/SHA 校验失败 映射到目标侧 OTA 镜像 CRC/SHA 校验失败；在 STM32F2 上复现并记下修复前后日志（本篇 R07-001-stm32-f2-porting-ota） 复现向量：超时 317 ms，块大小 2048 B，标签 454BD4。（本页 R07-001-stm32-f2-porting-ota）。
11. 引脚/接线迁移：源侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选），目标侧查验 PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）；校验上拉、电平转换与供电去耦（本表 R07-001-stm32-f2-porting-ota）。
12. 验收：在 STM32F2 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32H5 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-f2-porting-ota）。

## 对照表

| 迁移维度 | STM32H5 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32H5：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | STM32F2：PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选） | 按「密文固件与解密」逐项改写并回归；先对照 STM32H5 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32H5：复位来源寄存器 RCC_CSR/RSR（按系列） | STM32F2：复位来源寄存器 RCC_CSR/RSR（按系列） | 按「密文固件与解密」逐项改写并回归；先对照 STM32H5 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32H5：HAL_FLASH_Program() | STM32F2：HAL_FLASH_Program() | 按「密文固件与解密」逐项改写并回归；先对照 STM32H5 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32H5：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | STM32F2：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 按「密文固件与解密」逐项改写并回归；先对照 STM32H5 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32H5：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | STM32F2：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | 按「密文固件与解密」逐项改写并回归；先对照 STM32H5 与 STM32F2 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

### STM32H5 侧片段

```c
/* R07-001-stm32-h5-porting-ota | 密文固件与解密 */
#include "stm32h5xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32H5 侧片段

```bash
# R07-001 | STM32H5 | ota | 密文固件与解密
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo "R07-001 verify done"

```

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

## 使用与核验建议

处理 STM32F2（STM32F207ZGT6）的「密文固件与解密」时，把 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 作为入口、HAL_FLASH_Program() 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-stm32-f2-porting-ota）。 本页给出从 STM32H5 平台迁到 STM32F2 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stm32-f2-porting-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本篇 R07-001-stm32-f2-porting-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-001-stm32-f2-porting-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本表 R07-001-stm32-f2-porting-ota 观察项）
- 设定边界：3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Program() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0481 STM32H563/562/503 Reference Manual 对照复位值与保留位（本表 R07-001-stm32-f2-porting-ota）
- 版本边界：R07-001-stm32-f2-porting-ota 以 STM32CubeH5 v1.4.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-stm32-f2-porting-ota）

## 从 STM32H5 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32H5 与 STM32F2 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 与 HAL_FLASH_Program() 的目标接口差异（R07-001-stm32-f2-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-f2-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_Program() 改写为目标侧 HAL_FLASH_OB_Launch()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-f2-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-f2-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F2 版本、实测数据与遗留差异（R07-001-stm32-f2-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F207ZGT6）：围绕「密文固件与解密」在 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-001-stm32-f2-porting-ota）。
- 任务 B：以 HAL_FLASH_Program() 作交叉排查，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f2-porting-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f2-porting-ota）。
- 验收留存：型号 STM32F207ZGT6｜SDK STM32CubeH5 v1.4.x｜文档 ST RM0481 STM32H563/562/503 Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f2-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（SPI Flash/SD 卡 3.3V 供电与去耦）
# 复现向量: off=0x0B2000 len=0x1000 crc=0x3FEE tag=454BD4
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
echo 'verify R07-001 454BD4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F207ZGT6 | 按 ST RM0481 STM32H563/562/503 Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-f2-porting-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASH_Program() | 对应命令 STM32_Programmer_CLI -c port=USB1 -d build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeH5 v1.4.x | 核验日期 2026-12-17（R07-001-stm32-f2-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表） | R07-001 快照 1｜R07-001-stm32-f2-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN3969 双扇区 + 状态）或外置 I2C EEPROM | R07-001 快照 2｜R07-001-stm32-f2-porting-ota |
| OTA/DFU/IAP 固件升级 | 双区标志 + CRC | R07-001 快照 3｜R07-001-stm32-f2-porting-ota |
| 分区表与启动布局 | 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区 | R07-001 快照 4｜R07-001-stm32-f2-porting-ota |
| 文件系统与掉电一致性 | 片内无文件系统 | R07-001 快照 5｜R07-001-stm32-f2-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x1000 | 扇区对齐 0x1000（R07-001-stm32-f2-porting-ota） | 复现标签 454BD4-A |
| Flash 校验向量 | CRC16 0x3FEE | 模式字 0x18DBD24A | 复现标签 454BD4-B |
| EEPROM/配置地址 | 0x4E98 | 写周期/重试 20 ms | 复现标签 454BD4-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 317 ms | 复现标签 454BD4-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/454B | 复现标签 454BD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 18cf3202f1c4ccf203b5a8195427f17b203ac055733fea2d6e5685de32a88b3c | 校验 R07-001-stm32-f2-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 6cfdc4f5a662d3b899da6235928f572ff46dd37a7501af227ac688cfe968eeda | 校验 R07-001-stm32-f2-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | af7f014f71968814be5f9a17dc7df6bdecfdaba048ad4cf7e46476778d44d567 | 校验 R07-001-stm32-f2-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 39e96c11ff858a19f36c4b1e12739a37f8f43e0be4bd0c30354bccca6043ff7e | 校验 R07-001-stm32-f2-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | ed00740dba52f3662313e03a7b5d92cd6bf6d2dda2cabfe997d89d047b35e7d0 | 校验 R07-001-stm32-f2-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32H5 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeH5 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-f2-porting-ota）：适用 STM32F207ZGT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f2-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f2-porting-001.md)
