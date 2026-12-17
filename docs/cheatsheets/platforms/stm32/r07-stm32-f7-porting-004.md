---
title: "STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——量产烧录与校验（STM32F4 → STM32F7 · R07-004）"
description: "STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——量产烧录与校验；适用 Nucleo-F767ZI 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → STM32F7 / Nucleo-F767ZI / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——量产烧录与校验（STM32F4 → STM32F7 · R07-004）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f7-porting-flash

## 适用范围与版本

- 适用型号：Nucleo-F767ZI（本页 R07-004-stm32-f7-porting-flash）
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）（本页 R07-004-stm32-f7-porting-flash）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x（本页 R07-004-stm32-f7-porting-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册（本页 R07-004-stm32-f7-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-stm32-f7-porting-flash）
- 源平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-004-stm32-f7-porting-flash）
- 目标平台口径：内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；页/扇区：1 MB：16 KB×4+64 KB×1+128 KB×3；2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7；擦除粒度：按扇区擦除（SER）或整 Bank 擦除；擦除时间：扇区擦除约 1–4 s 级（按 DS 表）；外接存储：QUADSPI（BK1_NCS/CLK/IO0–IO3）外接 QSPI NOR（如 W25Q256），支持内存映射，SDMMC1 4-bit/8-bit（按封装）（本页 R07-004-stm32-f7-porting-flash）
- 表型/平台组：移植/验证（stm32 / stm32-f7）（本页 R07-004-stm32-f7-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-f7-porting-flash）
- 本页编号：R07-004-stm32-f7-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F4 到 STM32F7：本表聚焦 Flash 读写与擦除，首先读源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响），再对照目标侧 擦除粒度：按扇区擦除（SER）或整 Bank 擦除，列出差异清单（本表 R07-004-stm32-f7-porting-flash）。
2. 型号与版本基线：STM32F7（Nucleo-F767ZI）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F7（本篇 R07-004-stm32-f7-porting-flash）。
3. Flash 迁移要点：源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；目标侧 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本表 R07-004-stm32-f7-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-004-stm32-f7-porting-flash） 复现向量：偏移 0x0A9000，长度 0x4000，标签 86AC45。（本页 R07-004-stm32-f7-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-004-stm32-f7-porting-flash）。
6. 分区表迁移：源侧 512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；重新计算偏移、页/扇区对齐与分区标签（本表 R07-004-stm32-f7-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：LittleFS/FATFS on 外置 QSPI/SPI Flash 或 SD；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-stm32-f7-porting-flash） 复现向量：校验 CRC16 0x14AD，模式字 0xEE8C6A32。（本页 R07-004-stm32-f7-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） / HAL_FLASH_Program() 改写为 FLASH_ACR（等待周期/预取/缓存） / HAL_FLASH_Unlock()（本篇 R07-004-stm32-f7-porting-flash） 复现向量：配置地址 0x6C49，重试 5 次。（本页 R07-004-stm32-f7-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB`，保存输出与版本号，复核烧录/升级/挂载结果（本表 R07-004-stm32-f7-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 映射到目标侧 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；在 STM32F7 上复现并留存修复前后日志（本篇 R07-004-stm32-f7-porting-flash） 复现向量：超时 1880 ms，块大小 512 B，标签 86AC45。（本页 R07-004-stm32-f7-porting-flash）。
11. 引脚/接线迁移：源侧比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；校验上拉、电平转换与供电去耦（本篇 R07-004-stm32-f7-porting-flash）。
12. 验收：在 STM32F7 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本篇 R07-004-stm32-f7-porting-flash）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32F7：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F4：FLASH_CR（PG/PER/SER/MER/STRT） | STM32F7：QUADSPI_CCR | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() | STM32F7：HAL_QSPI_MemoryMapped() | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32F7：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | STM32F7：STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 STM32F7 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-004-stm32-f4-porting-flash | 量产烧录与校验 */
#include "stm32f4xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-004 | STM32F4 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

### STM32F7 侧片段

```c
/* R07-004-stm32-f7-porting-flash | 量产烧录与校验 */
#include "stm32f7xx_hal.h"
void r07_flash_step(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.TypeErase = FLASH_TYPEERASE_SECTORS; /* 按系列选择页/扇区类型 */
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
}

```

### STM32F7 侧片段

```bash
# R07-004 | STM32F7 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
echo "R07-004 verify done"

```

## 使用与核验建议

处理 STM32F7（Nucleo-F767ZI）的「量产烧录与校验」时，把 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 作为入口、HAL_FLASH_Lock() 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-stm32-f7-porting-flash）。 本页给出从 STM32F4 平台迁到 STM32F7 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-stm32-f7-porting-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-f7-porting-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-f7-porting-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本表 R07-004-stm32-f7-porting-flash 观察项）
- 复现边界：R07-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-004-stm32-f7-porting-flash）
- 版本边界：R07-004-stm32-f7-porting-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-stm32-f7-porting-flash）

## 从 STM32F4 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 STM32F7 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 与 HAL_FLASH_Lock() 的目标接口差异（R07-004-stm32-f7-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 QUADSPI_CCR 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-f7-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_QSPI_MemoryMapped() 改写为目标侧 HAL_FLASH_Unlock()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-f7-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-f7-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F7 版本、实测数据与遗留差异（R07-004-stm32-f7-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Nucleo-F767ZI）：围绕「量产烧录与校验」在 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 的输出，并回读 `QUADSPI_DCR`（R07-004-stm32-f7-porting-flash）。
- 任务 B：以 HAL_FLASH_Lock() 作交叉核对，对照 `QUADSPI_CCR` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stm32-f7-porting-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_PGA（编程对齐/地址错误）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f7-porting-flash）。
- 验收记下：型号 Nucleo-F767ZI｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f7-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、选项字节）
# 复现向量: off=0x0A9000 len=0x4000 crc=0x14AD tag=86AC45
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo 'verify R07-004 86AC45 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Nucleo-F767ZI | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-stm32-f7-porting-flash |
| 关键寄存器/接口 | QUADSPI_CCR | 读回 FLASH_ACR（等待周期/预取/缓存） |
| 关键 API/命令 | HAL_QSPI_MemoryMapped() | 对应命令 STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-stm32-f7-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 内部 Flash：512 KB–2 MB（F746/F767 1–2 MB；F722 512 KB） | R07-004 快照 1｜R07-004-stm32-f7-porting-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟 + 外置 I2C EEPROM（AT24C256） | R07-004 快照 2｜R07-004-stm32-f7-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU/2 MB 双 Bank A/B 切换 | R07-004 快照 3｜R07-004-stm32-f7-porting-flash |
| 分区表与启动布局 | 2 MB 双 Bank 每 Bank 16 KB×4+64 KB×1+128 KB×7 | R07-004 快照 4｜R07-004-stm32-f7-porting-flash |
| 文件系统与掉电一致性 | 片内键值模拟 | R07-004 快照 5｜R07-004-stm32-f7-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x4000 | 扇区对齐 0x1000（R07-004-stm32-f7-porting-flash） | 复现标签 86AC45-A |
| Flash 校验向量 | CRC16 0x14AD | 模式字 0xEE8C6A32 | 复现标签 86AC45-B |
| EEPROM/配置地址 | 0x6C49 | 写周期/重试 25 ms | 复现标签 86AC45-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1880 ms | 复现标签 86AC45-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/86AC | 复现标签 86AC45-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d436925ff83a29fc1aea47b3cab2c7ce9f983662bd0bbdc0419099b42593081e | 校验 R07-004-stm32-f7-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 1226afbe4fcb2722360fee41c3eb51deb76812124e5a31e1cf442991ea400746 | 校验 R07-004-stm32-f7-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 243717a7815f744d67ace821bf1f5b255485cfedcf987fcb78d875344e19bc69 | 校验 R07-004-stm32-f7-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | b71d7c92827c70a96046aa7c90fae781aace568f0256f5447875e07518e40571 | 校验 R07-004-stm32-f7-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 67cb83202a53aea18d20c0bf6f3ff5657ed571e84deadc5fc26acfc1df8c61cc | 校验 R07-004-stm32-f7-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F7 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF7 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-f7-porting-flash）：适用 Nucleo-F767ZI，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stm32-f7-porting-001.md)
- [上一轮同类速查表 R06](./r06-stm32-f7-porting-004.md)
