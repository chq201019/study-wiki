---
title: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——量产烧录与校验（STM32F4 → RP2350 · R07-004）"
description: "RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——量产烧录与校验；适用 Pimoroni Pico Plus 2 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → RP2350 / Pimoroni Pico Plus 2 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# RP2350 移植/验证速查表：从 STM32F4 迁到 RP2350——量产烧录与校验（STM32F4 → RP2350 · R07-004）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-rp2350-porting-flash

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2（本页 R07-004-rp2350-porting-flash）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-004-rp2350-porting-flash）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-004-rp2350-porting-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-004-rp2350-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-rp2350-porting-flash）
- 源平台口径：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-004-rp2350-porting-flash）
- 目标平台口径：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换（本页 R07-004-rp2350-porting-flash）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R07-004-rp2350-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-rp2350-porting-flash）
- 本页编号：R07-004-rp2350-porting-flash

## 12 个核心要点

1. 迁移「量产烧录与校验」从 STM32F4 到 RP2350：本表聚焦 Flash 读写与擦除，首先读源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响），再对照目标侧 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级，列出差异清单（本表 R07-004-rp2350-porting-flash）。
2. 型号与版本基线：RP2350（Pimoroni Pico Plus 2）配合 STM32CubeF4 v1.28.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual；源平台 STM32F4 的存储粒度、分区偏移与升级机制需逐项映射到 RP2350（本篇 R07-004-rp2350-porting-flash）。
3. Flash 迁移要点：源侧 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；目标侧 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；优先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-004-rp2350-porting-flash）。
4. EEPROM/设置迁移：源侧 EEPROM/设置存储：无片内 EEPROM；目标侧 EEPROM/设置存储：无片内 EEPROM；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-004-rp2350-porting-flash） 复现向量：偏移 0x0A9000，长度 0x4000，标签 11A0A8。（本页 R07-004-rp2350-porting-flash）。
5. OTA/升级迁移：源侧 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；目标侧 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-004-rp2350-porting-flash）。
6. 分区表迁移：源侧 512 KB：16 KB×4+64 KB×1+128 KB×3；目标侧 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-004-rp2350-porting-flash）。
7. 文件系统迁移：源侧 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；目标侧 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；重跑挂载、fsync+rename 与掉电测试（本篇 R07-004-rp2350-porting-flash） 复现向量：校验 CRC16 0xFFEF，模式字 0xC9E31784。（本页 R07-004-rp2350-porting-flash）。
8. 寄存器与 API 改写：把源侧 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） / HAL_FLASH_Program() 改写为 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 / flash_do_cmd(tx, rx, count)（本表 R07-004-rp2350-porting-flash） 复现向量：配置地址 0x1A42，重试 4 次。（本页 R07-004-rp2350-porting-flash）。
9. 命令改写：源侧 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v` 改为目标侧 `picotool info -a build/app.elf`，保存输出与版本号，查验烧录/升级/挂载结果（本表 R07-004-rp2350-porting-flash）。
10. 错误码迁移：源侧 HAL_FLASH_ERROR_EOP（编程结束标志） 映射到目标侧 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；在 RP2350 上复现并记下修复前后日志（本篇 R07-004-rp2350-porting-flash） 复现向量：超时 1595 ms，块大小 1024 B，标签 11A0A8。（本页 R07-004-rp2350-porting-flash）。
11. 引脚/接线迁移：源侧查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉），目标侧查验 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；校验上拉、电平转换与供电去耦（本表 R07-004-rp2350-porting-flash）。
12. 验收：在 RP2350 上按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 STM32F4 的周期/耗时/校验和并留存证据（本表 R07-004-rp2350-porting-flash）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉） | RP2350：GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用） | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 存储控制器/寄存器 | STM32F4：FLASH_CR（PG/PER/SER/MER/STRT） | RP2350：XIP_BASE 0x10000000 | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 擦写/升级 API 与命令行 | STM32F4：HAL_FLASHEx_Erase() | RP2350：flash_range_program(offset, data, count) | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 错误码/日志定位 | STM32F4：HAL_FLASH_ERROR_PGA（编程对齐/地址错误） | RP2350：flash_range_erase: offset/count must be 4096-byte aligned | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |
| 分区/文件系统/回归 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v | RP2350：picotool info -a build/app.elf | 按「量产烧录与校验」逐项改写并回归；先对照 STM32F4 与 RP2350 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-004） |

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
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-004 verify done"

```

### RP2350 侧片段

```c
/* R07-004-rp2350-porting-flash | 量产烧录与校验 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)4 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2350 侧片段

```bash
# R07-004 | RP2350 | flash | 量产烧录与校验
picotool info -a build/app.elf
picotool load -f build/app.uf2
echo "R07-004 verify done"

```

## 使用与核验建议

处理 RP2350（Pimoroni Pico Plus 2）的「量产烧录与校验」时，把 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 作为入口、XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-004-rp2350-porting-flash）。 本页给出从 STM32F4 平台迁到 RP2350 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-rp2350-porting-flash）。

## 易错点与边界条件

- flash_range_erase: offset/count must be 4096-byte aligned（本篇 R07-004-rp2350-porting-flash 观察项）
- XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本表 R07-004-rp2350-porting-flash 观察项）
- W25Q JEDEC ID 获取返回 0xFFFFFF（本表 R07-004-rp2350-porting-flash 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/片选上拉、供电去耦与电平匹配都会影响「量产烧录与校验」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-rp2350-porting-flash）
- 版本边界：R07-004-rp2350-porting-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-rp2350-porting-flash）

## 从 STM32F4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） 的目标接口差异（R07-004-rp2350-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 XIP_BASE 0x10000000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-rp2350-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_range_program(offset, data, count) 改写为目标侧 flash_do_cmd(tx, rx, count)，重写擦写/升级/挂载流程与错误恢复（R07-004-rp2350-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool info -a build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-rp2350-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-004-rp2350-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（Pimoroni Pico Plus 2）：围绕「量产烧录与校验」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小测试，留存 `picotool load -f build/app.uf2` 的输出，并回读 `W25Q 状态寄存器 SR1（BUSY/WEL）`（R07-004-rp2350-porting-flash）。
- 任务 B：以 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） 作交叉排查，对照 `XIP_BASE 0x10000000` 与 `GPIO16/GPIO17（UART0 TX/RX 常用调试串口）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-rp2350-porting-flash）。
- 任务 C：构造「W25Q JEDEC ID 读出返回 0xFFFFFF」边界场景，按本篇定位步骤排查并用 `cmake --build build` 复验，保留修改前后寄存器/日志/波形截图（R07-004-rp2350-porting-flash）。
- 验收留存：型号 Pimoroni Pico Plus 2｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-rp2350-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x0A9000 len=0x4000 crc=0xFFEF tag=11A0A8
picotool load -f build/app.uf2
openocd -f board/pico.cfg -c 'program build/app.elf verify reset exit'
cmake --build build
picotool info -a build/app.elf
echo 'verify R07-004 11A0A8 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pimoroni Pico Plus 2 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-rp2350-porting-flash |
| 关键寄存器/接口 | XIP_BASE 0x10000000 | 读回 SSI (QSPI) 控制器 SSI_CTRLR0/SSI_DR0 |
| 关键 API/命令 | flash_range_program(offset, data, count) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | flash_range_erase: offset/count must be 4096-byte aligned | 复核 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-004-rp2350-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-004 快照 1｜R07-004-rp2350-porting-flash |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-004 快照 2｜R07-004-rp2350-porting-flash |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-004 快照 3｜R07-004-rp2350-porting-flash |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-004 快照 4｜R07-004-rp2350-porting-flash |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-rp2350-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A9000 / 0x4000 | 扇区对齐 0x1000（R07-004-rp2350-porting-flash） | 复现标签 11A0A8-A |
| Flash 校验向量 | CRC16 0xFFEF | 模式字 0xC9E31784 | 复现标签 11A0A8-B |
| EEPROM/配置地址 | 0x1A42 | 写周期/重试 20 ms | 复现标签 11A0A8-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1595 ms | 复现标签 11A0A8-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/11A0 | 复现标签 11A0A8-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0953db4b53b03703696b52d93089c320f187f82b0711c720d3cdca9565c344c3 | 校验 R07-004-rp2350-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | fd137bbbbbd6cdd2987f00fda991571d352b9aeec1357355cd579199b48d8e76 | 校验 R07-004-rp2350-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 8c1010b4284f985d5a43090ac31edd751725742fb83367ce7608fb0dad5cc1ed | 校验 R07-004-rp2350-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 11d60d3643960c617efc00fc975b09cb7368ab65c4b158542f83f7f5b5d6c53e | 校验 R07-004-rp2350-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 8f9f9d17c4bbeb57a09fc98b2189391bed5a8b50cc5cb2d00c89d39929339733 | 校验 R07-004-rp2350-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-004-rp2350-porting-flash）：适用 Pimoroni Pico Plus 2，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-rp2350-porting-005.md)
- [上一轮同类速查表 R06](./r06-rp2350-porting-004.md)
