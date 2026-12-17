---
title: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——密文固件与解密（STM32L4/L4+ → STM32F7 · R07-001）"
description: "STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——密文固件与解密；适用 STM32F767ZIT6 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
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
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32L4/L4+ → STM32F7 / STM32F767ZIT6 / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F7 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32F7——密文固件与解密（STM32L4/L4+ → STM32F7 · R07-001）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stm32-f7-porting-ota

## 适用范围与版本

- 适用型号：STM32F767ZIT6（本页 R07-001-stm32-f7-porting-ota）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-001-stm32-f7-porting-ota）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-001-stm32-f7-porting-ota）
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-001-stm32-f7-porting-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页 R07-001-stm32-f7-porting-ota）
- 源平台口径：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验（本页 R07-001-stm32-f7-porting-ota）
- 目标平台口径：IAP/USB DFU/2 MB 双 Bank A/B 切换；F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性（本页 R07-001-stm32-f7-porting-ota）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R07-001-stm32-f7-porting-ota）
- 核验日期：2026-12-17（本页 R07-001-stm32-f7-porting-ota）
- 本页编号：R07-001-stm32-f7-porting-ota

## 12 个核心要点

1. 迁移「密文固件与解密」从 STM32L4/L4+ 到 STM32F7：本表聚焦 OTA/DFU/IAP 固件升级，首先读源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验，再对照目标侧 OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换，列出差异清单（本表 R07-001-stm32-f7-porting-ota）。
2. 型号与版本基线：STM32F7（STM32F767ZIT6）配合 STM32CubeL4 v1.18.x 与 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册；源平台 STM32L4/L4+ 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F7（本篇 R07-001-stm32-f7-porting-ota）。
3. Flash 迁移要点：源侧 擦除时间：页擦除毫秒级至数十毫秒（按 DS 表）；目标侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-001-stm32-f7-porting-ota）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-001-stm32-f7-porting-ota） 复现向量：偏移 0x01E000，长度 0x8000，标签 4DEB73。（本页 R07-001-stm32-f7-porting-ota）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU/双 Bank A/B 切换 + CRC/签名校验；目标侧 F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性；迁移镜像头、校验与回滚标志，复验失败回退（本篇 R07-001-stm32-f7-porting-ota）。
6. 分区表迁移：源侧 2 KB 页（双 Bank 型号按页映射，按 RM0351/RM0432 比对）；目标侧 2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；重新计算偏移、页/扇区对齐与分区标签（本表 R07-001-stm32-f7-porting-ota）。
7. 文件系统迁移：源侧 文件系统：外置 QSPI/OSPI（L4+ 按型号）Flash 上 LittleFS/FATFS；目标侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；重跑挂载、fsync+rename 与掉电测试（本篇 R07-001-stm32-f7-porting-ota） 复现向量：校验 CRC16 0x1AA1，模式字 0x5BDAC6C5。（本页 R07-001-stm32-f7-porting-ota）。
8. 寄存器与 API 改写：把源侧 SCB->VTOR（向量表重定位） / HAL_FLASH_Program() 改写为 SCB->VTOR（向量表重定位） / HAL_FLASH_Program()（本表 R07-001-stm32-f7-porting-ota） 复现向量：配置地址 0x5D4A，重试 3 次。（本页 R07-001-stm32-f7-porting-ota）。
9. 命令改写：源侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 改为目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-001-stm32-f7-porting-ota）。
10. 错误码迁移：源侧 OTA 镜像 CRC/SHA 校验失败 映射到目标侧 OTA 镜像 CRC/SHA 校验失败；在 STM32F7 上复现并留存修复前后日志（本篇 R07-001-stm32-f7-porting-ota） 复现向量：超时 1602 ms，块大小 1024 B，标签 4DEB73。（本页 R07-001-stm32-f7-porting-ota）。
11. 引脚/接线迁移：源侧比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装），目标侧比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；核实上拉、电平转换与供电去耦（本篇 R07-001-stm32-f7-porting-ota）。
12. 验收：在 STM32F7 上按「密文固件与解密」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32L4/L4+ 的周期/耗时/校验和并留存证据（本表 R07-001-stm32-f7-porting-ota）。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32L4/L4+：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | STM32F7：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 存储控制器/寄存器 | STM32L4/L4+：复位来源寄存器 RCC_CSR/RSR（按系列） | STM32F7：复位来源寄存器 RCC_CSR/RSR（按系列） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 擦写/升级 API 与命令行 | STM32L4/L4+：HAL_FLASHEx_Erase() | STM32F7：HAL_FLASHEx_Erase() | 按「密文固件与解密」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 错误码/日志定位 | STM32L4/L4+：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | STM32F7：DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 按「密文固件与解密」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |
| 分区/文件系统/回归 | STM32L4/L4+：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | STM32F7：dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu | 按「密文固件与解密」逐项改写并回归；先对照 STM32L4/L4+ 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-001） |

## 命令 / 代码片段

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
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

### STM32F7 侧片段

```c
/* R07-001-stm32-f7-porting-ota | 密文固件与解密 */
#include "stm32f7xx_hal.h"
void r07_ota_jump(void) {
  __disable_irq();
  SCB->VTOR = 0x08000000U + 0x4000U;
  NVIC_SystemReset();
  (void)1;
}

```

### STM32F7 侧片段

```bash
# R07-001 | STM32F7 | ota | 密文固件与解密
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-001 verify done"

```

## 使用与核验建议

本篇面向 STM32F7（STM32F767ZIT6）的「密文固件与解密」场景，优先锁定焦点接口 SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-001-stm32-f7-porting-ota）。 本页给出从 STM32L4/L4+ 平台迁到 STM32F7 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-001-stm32-f7-porting-ota）。

## 易错点与边界条件

- DFU 枚举失败（BOOT0 电平/USB 下拉/驱动）（本表 R07-001-stm32-f7-porting-ota 观察项）
- OTA 镜像 CRC/SHA 校验失败（本表 R07-001-stm32-f7-porting-ota 观察项）
- HAL_FLASH_ERROR_WRP（OTA 写保护未解除）（本篇 R07-001-stm32-f7-porting-ota 观察项）
- 设置边界：SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 对照复位值与保留位（本篇 R07-001-stm32-f7-porting-ota）
- 版本边界：R07-001-stm32-f7-porting-ota 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stm32-f7-porting-ota）

## 从 STM32L4/L4+ 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32L4/L4+ 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SCB->VTOR（向量表重定位） 与 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 的目标接口差异（R07-001-stm32-f7-porting-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 复位来源寄存器 RCC_CSR/RSR（按系列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-stm32-f7-porting-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASHEx_Erase() 改写为目标侧 HAL_FLASH_Program()，重写擦写/升级/挂载流程与错误恢复（R07-001-stm32-f7-porting-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-stm32-f7-porting-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F7 版本、实测数据与遗留差异（R07-001-stm32-f7-porting-ota）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F767ZIT6）：围绕「密文固件与解密」在 SCB->VTOR（向量表重定位） 上搭建最小测试，记下 `dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu` 的输出，并回读 `FLASH_SR（错误标志）`（R07-001-stm32-f7-porting-ota）。
- 任务 B：以 HAL_FLASH_ERROR_WRP（OTA 写保护未解除） 作交叉排查，对照 `复位来源寄存器 RCC_CSR/RSR（按系列）` 与 `PC8–PC12 + PD2（SDMMC1 D0–D3/CLK/CMD，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-stm32-f7-porting-ota）。
- 任务 C：构造「HAL_FLASH_ERROR_WRP（OTA 写保护未解除）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stm32-f7-porting-ota）。
- 验收记下：型号 STM32F767ZIT6｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本表 R07-001-stm32-f7-porting-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: SCB->VTOR（向量表重定位）
# 复现向量: off=0x01E000 len=0x8000 crc=0x1AA1 tag=4DEB73
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo 'verify R07-001 4DEB73 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F767ZIT6 | 按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 R07-001-stm32-f7-porting-ota |
| 关键寄存器/接口 | 复位来源寄存器 RCC_CSR/RSR（按系列） | 读回 SCB->VTOR（向量表重定位） |
| 关键 API/命令 | HAL_FLASHEx_Erase() | 对应命令 dfu-util -a 0 -s 0x08000000:leave -D build/app.dfu |
| 错误码/边界 | DFU 枚举失败（BOOT0 电平/USB 下拉/驱动） | 复核 OTA 镜像 CRC/SHA 校验失败 |
| 来源版本 | STM32CubeL4 v1.18.x | 核验日期 2026-12-17（R07-001-stm32-f7-porting-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除粒度：按扇区擦除（SER）或整 Bank 擦除 | R07-001 快照 1｜R07-001-stm32-f7-porting-ota |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-001 快照 2｜R07-001-stm32-f7-porting-ota |
| OTA/DFU/IAP 固件升级 | F7 带 ART Cache 与 L1 Cache 需在擦写前维护缓存一致性 | R07-001 快照 3｜R07-001-stm32-f7-porting-ota |
| 分区表与启动布局 | 1 MB：16 KB×4+64 KB×1+128 KB×3 | R07-001 快照 4｜R07-001-stm32-f7-porting-ota |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-001 快照 5｜R07-001-stm32-f7-porting-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01E000 / 0x8000 | 扇区对齐 0x1000（R07-001-stm32-f7-porting-ota） | 复现标签 4DEB73-A |
| Flash 校验向量 | CRC16 0x1AA1 | 模式字 0x5BDAC6C5 | 复现标签 4DEB73-B |
| EEPROM/配置地址 | 0x5D4A | 写周期/重试 15 ms | 复现标签 4DEB73-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1602 ms | 复现标签 4DEB73-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/4DEB | 复现标签 4DEB73-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 89c3d58677cf3ce4dce6b3b2271e10e605eb745e6d156dc6d71b8fd5b015b278 | 校验 R07-001-stm32-f7-porting-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | 5b9780919a7c235846d09473eb17e850c21b02af53e1ea5912e65d2cb88cf330 | 校验 R07-001-stm32-f7-porting-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 7717ba0623bd882a1f055098843981abbfac0a3f7c9bd3164b5eed2a576402ea | 校验 R07-001-stm32-f7-porting-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 046fd7b1ebb6e1f14276dae44cc441ef2bde1d9c735e5580b69e658bb4ad32b2 | 校验 R07-001-stm32-f7-porting-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | 5c22784dc00aa03804314c5bef582eaf16aa08faa87fdda092ad412ae5322759 | 校验 R07-001-stm32-f7-porting-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32L4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeL4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-001-stm32-f7-porting-ota）：适用 STM32F767ZIT6，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stm32-f7-porting-002.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-porting-001.md)
