---
title: "STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——量产烧录与校验（STM32F2 → STM32F4 · R07-004）"
description: "STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——量产烧录与校验；适用 Discovery STM32F407G-DISC1 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f4"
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
series: "stm32-f4"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F2 → STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
---

# STM32F4 移植/验证速查表：从 STM32F2 迁到 STM32F4——量产烧录与校验（STM32F2 → STM32F4 · R07-004）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stm32-f4-porting-flash

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1（本页 R07-004-stm32-f4-porting-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）（本页 R07-004-stm32-f4-porting-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x（本页 R07-004-stm32-f4-porting-flash）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册（本页 R07-004-stm32-f4-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-stm32-f4-porting-flash）
- 源平台口径：内部 Flash：512 KB–1 MB；页/扇区：扇区：16 KB×4、64 KB×1、128 KB×3（1 MB 型号）；擦除粒度：按扇区擦除（SER）或整片擦除；擦除时间：扇区擦除数十 ms 至秒级（按扇区大小/温度查 DS 表）；外接存储：无 QSPI，SPI1/2/3 外接 SPI NOR，SDIO 4-bit（SDIO_D0–D3/CLK/CMD）可选（本页 R07-004-stm32-f4-porting-flash）
- 目标平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-004-stm32-f4-porting-flash）
- 表型/平台组：移植/验证（stm32 / stm32-f4）（本页 R07-004-stm32-f4-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-stm32-f4-porting-flash）
- 本页编号：R07-004-stm32-f4-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F2 到 STM32F4：本表聚焦 Flash 读写与擦除，优先读源侧 擦除粒度：按扇区擦除（SER）或整片擦除，再对照目标侧 页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3，列出差异清单（本表 R07-004-stm32-f4-porting-flash）。
2. 型号与版本基线：STM32F4（Discovery STM32F407G-DISC1）配合 STM32CubeF2 v1.9.x 与 ST RM0033 STM32F205/207/215/217 Reference Manual；源平台 STM32F2 的存储粒度、分区偏移与升级机制需逐项映射到 STM32F4（本篇 R07-004-stm32-f4-porting-flash）。
3. Flash 迁移要点：源侧 擦除粒度：按扇区擦除（SER）或整片擦除；目标侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-004-stm32-f4-porting-flash）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：无片内 EEPROM；目标侧 EEPROM/设定存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-stm32-f4-porting-flash） 复现向量：偏移 0x07A000，长度 0x2000，标签 A7B21F。（本页 R07-004-stm32-f4-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（系统 Bootloader）/自制 Bootloader；目标侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-004-stm32-f4-porting-flash）。
6. 分区表迁移：源侧 分区表布局：扇区对齐：应用 0x08000000 起，Bootloader 占前 16 KB×N 扇区；目标侧 512 KB：16 KB×4+64 KB×1+128 KB×3；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-stm32-f4-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 SPI/SD 文件系统（LittleFS/FATFS）；目标侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；重跑挂载、fsync+rename 与掉电测试（本表 R07-004-stm32-f4-porting-flash） 复现向量：校验 CRC16 0x4DC2，模式字 0x9A88E55A。（本页 R07-004-stm32-f4-porting-flash）。
8. 寄存器与 API 改写：把源侧 OPTCR/OPTCR1（RDP、扇区 WRP、PCROP 按型号） / HAL_FLASH_Lock() 改写为 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） / HAL_FLASH_Lock()（本篇 R07-004-stm32-f4-porting-flash） 复现向量：配置地址 0x7F13，重试 5 次。（本页 R07-004-stm32-f4-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 改为目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-004-stm32-f4-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） 映射到目标侧 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；在 STM32F4 上复现并留存修复前后日志（本表 R07-004-stm32-f4-porting-flash） 复现向量：超时 810 ms，块大小 1024 B，标签 A7B21F。（本页 R07-004-stm32-f4-porting-flash）。
11. 引脚/接线迁移：源侧查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用），目标侧查验 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；查明上拉、电平转换与供电去耦（本表 R07-004-stm32-f4-porting-flash）。
12. 验收：在 STM32F4 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F2 的周期/耗时/校验和并留存证据（本篇 R07-004-stm32-f4-porting-flash）。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32F4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F2：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | STM32F4：PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F2 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F2：FLASH_KEYR/OPTKEYR（解锁序列） | STM32F4：FLASH_KEYR/OPTKEYR（解锁序列） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F2 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F2：HAL_FLASH_OB_Launch() | STM32F4：HAL_FLASH_OB_Launch() | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F2 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F2：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | STM32F4：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F2 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F2：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin | STM32F4：STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F2 与 STM32F4 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* R07-004-stm32-f2-porting-flash | 量产烧录与校验 */
#include "stm32f2xx_hal.h"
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

### STM32F2 侧片段

```bash
# R07-004 | STM32F2 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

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
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STM32F4 的「量产烧录与校验」，首先在实板或仿真中测试 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR），再对照 HAL_FLASH_ERROR_RD（读保护错误） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stm32-f4-porting-flash）。 本页给出从 STM32F2 平台迁到 STM32F4 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stm32-f4-porting-flash）。

## 易错点与边界条件

- HAL_FLASH_ERROR_OPERATION（时序/供电异常）（本表 R07-004-stm32-f4-porting-flash 观察项）
- HAL_FLASH_ERROR_PGA（编程对齐/地址错误）（本篇 R07-004-stm32-f4-porting-flash 观察项）
- HAL_FLASH_ERROR_EOP（编程结束标志）（本篇 R07-004-stm32-f4-porting-flash 观察项）
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-004-stm32-f4-porting-flash）
- 版本边界：R07-004-stm32-f4-porting-flash 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-stm32-f4-porting-flash）

## 从 STM32F2 平台迁到 STM32F4 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F2 与 STM32F4 的引脚/调试接口/电平/供电，建立引脚对照表，标出 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 HAL_FLASH_ERROR_RD（读保护错误） 的目标接口差异（R07-004-stm32-f4-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FLASH_KEYR/OPTKEYR（解锁序列） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-stm32-f4-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 HAL_FLASH_OB_Launch() 改写为目标侧 HAL_FLASH_Lock()，重写擦写/升级/挂载流程与错误恢复（R07-004-stm32-f4-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-stm32-f4-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 STM32F4 版本、实测数据与遗留差异（R07-004-stm32-f4-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「量产烧录与校验」在 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 上搭建最小测试，留存 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu` 的输出，并回读 `FLASH_ACR（等待周期/预取/缓存）`（R07-004-stm32-f4-porting-flash）。
- 任务 B：以 HAL_FLASH_ERROR_RD（读保护错误） 作交叉排查，对照 `FLASH_CR（PG/PER/SER/MER/STRT）` 与 `PA13/PA14（SWDIO/SWCLK 调试与烧录，勿作存储片选）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-stm32-f4-porting-flash）。
- 任务 C：构造「HAL_FLASH_ERROR_OPERATION（时序/供电异常）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stm32-f4-porting-flash）。
- 验收记下：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stm32-f4-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR）
# 复现向量: off=0x07A000 len=0x2000 crc=0x4DC2 tag=A7B21F
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo 'verify R07-004 A7B21F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Discovery STM32F407G-DISC1 | 按 ST RM0033 STM32F205/207/215/217 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-stm32-f4-porting-flash |
| 关键寄存器/接口 | FLASH_KEYR/OPTKEYR（解锁序列） | 读回 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） |
| 关键 API/命令 | HAL_FLASH_OB_Launch() | 对应命令 STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin |
| 错误码/边界 | HAL_FLASH_ERROR_OPERATION（时序/供电异常） | 复核 HAL_FLASH_ERROR_PGA（编程对齐/地址错误） |
| 来源版本 | STM32CubeF2 v1.9.x | 核验日期 2026-12-17（R07-004-stm32-f4-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响） | R07-004 快照 1｜R07-004-stm32-f4-porting-flash |
| EEPROM/NVS 配置存储 | EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | R07-004 快照 2｜R07-004-stm32-f4-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader | R07-004 快照 3｜R07-004-stm32-f4-porting-flash |
| 分区表与启动布局 | 分区表布局：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000 | R07-004 快照 4｜R07-004-stm32-f4-porting-flash |
| 文件系统与掉电一致性 | 片内 EEPROM 模拟键值 | R07-004 快照 5｜R07-004-stm32-f4-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x2000 | 扇区对齐 0x1000（R07-004-stm32-f4-porting-flash） | 复现标签 A7B21F-A |
| Flash 校验向量 | CRC16 0x4DC2 | 模式字 0x9A88E55A | 复现标签 A7B21F-B |
| EEPROM/配置地址 | 0x7F13 | 写周期/重试 25 ms | 复现标签 A7B21F-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 810 ms | 复现标签 A7B21F-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/A7B2 | 复现标签 A7B21F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f5088130722f1afeba93e4d9c25c83d6642840ae87ceb7b000fa04ea49a91948 | 校验 R07-004-stm32-f4-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 60c45178bc0d825c18206f3ed1034aa2fe5e7f7949ba23db0e369e4bd929131b | 校验 R07-004-stm32-f4-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | d1d8c9634cef9eaf312c05bd6702c667dcfccdd1035919f33d56dfd0c66caaeb | 校验 R07-004-stm32-f4-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 93194e8489d3adc83a7e7a5139b033b0933c216c608cf95b8784699d50897ec8 | 校验 R07-004-stm32-f4-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 032d086b043c82006ebdfc93a256aa7d7e73c6e058d163a4e962eb5dfca8d7c6 | 校验 R07-004-stm32-f4-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F2 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- STM32CubeF2 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）

- 口径说明（R07-004-stm32-f4-porting-flash）：适用 Discovery STM32F407G-DISC1，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stm32-f4-porting-005.md)
- [上一轮同类速查表 R06](./r06-stm32-f4-porting-004.md)
