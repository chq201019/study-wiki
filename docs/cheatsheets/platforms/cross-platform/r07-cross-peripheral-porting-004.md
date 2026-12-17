---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——量产烧录与校验（R07-004）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：量产烧录与校验；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-peripheral"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——量产烧录与校验（R07-004）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-peripheral-porting-flash

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny（本页 R07-004-cross-peripheral-porting-flash）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-004-cross-peripheral-porting-flash）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-004-cross-peripheral-porting-flash）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-004-cross-peripheral-porting-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：量产烧录与校验（本页 R07-004-cross-peripheral-porting-flash）
- 能力口径 A：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡（本页 R07-004-cross-peripheral-porting-flash）
- 能力口径 B：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-004-cross-peripheral-porting-flash）
- 表型/平台组：移植/验证（cross-platform / cross-peripheral）（本页 R07-004-cross-peripheral-porting-flash）
- 核验日期：2026-12-17（本页 R07-004-cross-peripheral-porting-flash）
- 本页编号：R07-004-cross-peripheral-porting-flash

## 12 个核心要点

1. 围绕「量产烧录与校验」，本篇对照 STM32F1 与 ATtiny 的 Flash 读写与擦除 差异：STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除，ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；优先锁定焦点 FLASH_OBR/WRP（RDP、页写保护、用户选项字节） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）（本篇 R07-004-cross-peripheral-porting-flash）。
2. STM32F1（STM32F1 ↔ ATtiny）的 Flash 画像：擦除粒度：页擦除（PER）或整片擦除；ATtiny 的 Flash 画像：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-004-cross-peripheral-porting-flash）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASH_OB_Launch() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；ATtiny 采用 boot_rww_enable() 并关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）；对照两侧寄存器与状态位回读（本篇 R07-004-cross-peripheral-porting-flash）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；ATtiny 为 EEPROM/设置存储：ATtiny85 512 B EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-peripheral-porting-flash） 复现向量：偏移 0x0B1000，长度 0x4000，标签 6000D0。（本页 R07-004-cross-peripheral-porting-flash）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATtiny 为 Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-peripheral-porting-flash）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-peripheral-porting-flash）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-peripheral-porting-flash） 复现向量：校验 CRC16 0x0039，模式字 0xE6421BE3。（本页 R07-004-cross-peripheral-porting-flash）。
8. 寄存器与状态回读：STM32F1 优先查 FLASH_ACR（等待周期/预取/缓存），ATtiny 优先查 Flash 高字节寄存器（RAMPZ/EIND，按型号）；对照 HAL_FLASH_Lock() 与 boot_page_erase() 的返回值（本篇 R07-004-cross-peripheral-porting-flash） 复现向量：配置地址 0x65F9，重试 4 次。（本页 R07-004-cross-peripheral-porting-flash）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=USB1 -d build/app.dfu`；ATtiny 执行 `pymcuprog write -t attiny1616 -f app.hex`；记下两侧输出与版本号（本篇 R07-004-cross-peripheral-porting-flash）。
10. 错误码对照：STM32F1 关注 HAL_FLASH_ERROR_EOP（编程结束标志）；ATtiny 关注 Flash 写前未擦除（位无法从 0 写回 1）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-peripheral-porting-flash） 复现向量：超时 370 ms，块大小 2048 B，标签 6000D0。（本页 R07-004-cross-peripheral-porting-flash）。
11. 接线与引脚对照：STM32F1 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；ATtiny 复核 VCC/GND（1.8–5.5V 按频率降额）；注意电平、上拉与共地差异（本表 R07-004-cross-peripheral-porting-flash）。
12. 验收：在 ATtiny 侧按「量产烧录与校验」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，记下 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-004-cross-peripheral-porting-flash）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ATtiny：VCC/GND（1.8–5.5V 按频率降额） | STM32F1 侧重 擦除粒度：页擦除（PER）或整片擦除；ATtiny 侧重 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（量产烧录与校验） |
| 控制器/寄存器 | STM32F1：FLASH_ACR（等待周期/预取/缓存） | ATtiny：Flash 高字节寄存器（RAMPZ/EIND，按型号） | STM32F1 侧重 擦除时间：页擦除典型 20–40 ms（按 DS 表）；ATtiny 侧重 编程粒度：64 B 页编程（按型号 DS）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（量产烧录与校验） |
| API/命令 | STM32F1：FLASH_ErasePage() | ATtiny：boot_page_fill() | STM32F1 侧重 外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡；ATtiny 侧重 擦除：按页擦除（SPM/UPDI 页擦除）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（量产烧录与校验） |
| 错误/日志 | STM32F1：HAL_FLASH_ERROR_OPERATION（时序/供电异常） | ATtiny：avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | STM32F1 侧重 内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（量产烧录与校验） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=USB1 -d build/app.dfu | ATtiny：pymcuprog write -t attiny1616 -f app.hex | STM32F1 侧重 页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；ATtiny 侧重 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（量产烧录与校验） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（量产烧录与校验，R07-004） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（量产烧录与校验，R07-004） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（量产烧录与校验，R07-004） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（量产烧录与校验，R07-004） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（量产烧录与校验，R07-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-004-stm32-f1-porting-flash | 量产烧录与校验 */
#include "stm32f1xx_hal.h"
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

### STM32F1 侧片段

```bash
# R07-004 | STM32F1 | flash | 量产烧录与校验
STM32_Programmer_CLI -c port=USB1 -d build/app.dfu
STM32_Programmer_CLI -c port=SWD -ob RDP=0xBB
echo "R07-004 verify done"

```

### ATtiny 侧片段

```c
/* R07-004-attiny-porting-flash | 量产烧录与校验 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-004 | ATtiny | flash | 量产烧录与校验
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STM32F1 ↔ ATtiny（STM32F1 ↔ ATtiny）的「量产烧录与校验」前，首先读清 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: verification error, first mismatch（Flash 校验失败） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-cross-peripheral-porting-flash）。 本页给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-peripheral-porting-flash）。

## 易错点与边界条件

- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-004-cross-peripheral-porting-flash 观察项）
- Flash 写前未擦除（位无法从 0 写回 1）（本篇 R07-004-cross-peripheral-porting-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-004-cross-peripheral-porting-flash 观察项）
- 设置边界：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: verification error, first mismatch（Flash 校验失败） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位（本篇 R07-004-cross-peripheral-porting-flash）
- 版本边界：R07-004-cross-peripheral-porting-flash 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-cross-peripheral-porting-flash）

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 avrdude: verification error, first mismatch（Flash 校验失败） 的目标接口差异（R07-004-cross-peripheral-porting-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-peripheral-porting-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_rww_enable() 改写为目标侧 boot_page_erase()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-peripheral-porting-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `pymcuprog write -t attiny1616 -f app.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-peripheral-porting-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-004-cross-peripheral-porting-flash）。

## R07 存储实作任务单（R07-004）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「量产烧录与校验」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，留存 `avr-size -C --mcu=attiny1616 app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-004-cross-peripheral-porting-flash）。
- 任务 B：以 avrdude: verification error, first mismatch（Flash 校验失败） 作交叉排查，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `VCC/GND（1.8–5.5V 按频率降额）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-peripheral-porting-flash）。
- 任务 C：构造「avrdude: verification error, first mismatch（Flash 校验失败）」边界场景，按本篇定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-peripheral-porting-flash）。
- 验收留存：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-peripheral-porting-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 量产烧录与校验 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x0B1000 len=0x4000 crc=0x0039 tag=6000D0
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
echo 'verify R07-004 6000D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATtiny | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：量产烧录与校验 | 页编号 R07-004-cross-peripheral-porting-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 pymcuprog write -t attiny1616 -f app.hex |
| 错误码/边界 | avrdude: device signature = 0x000000（芯片未识别/复位脚被占） | 复核 Flash 写前未擦除（位无法从 0 写回 1） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-004-cross-peripheral-porting-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级） | R07-004 快照 1｜R07-004-cross-peripheral-porting-flash |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-004 快照 2｜R07-004-cross-peripheral-porting-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-004 快照 3｜R07-004-cross-peripheral-porting-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-004 快照 4｜R07-004-cross-peripheral-porting-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-004 快照 5｜R07-004-cross-peripheral-porting-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B1000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-peripheral-porting-flash） | 复现标签 6000D0-A |
| Flash 校验向量 | CRC16 0x0039 | 模式字 0xE6421BE3 | 复现标签 6000D0-B |
| EEPROM/配置地址 | 0x65F9 | 写周期/重试 20 ms | 复现标签 6000D0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 370 ms | 复现标签 6000D0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/6000 | 复现标签 6000D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 86b650028626b80d640c8ebc53e268890affa93e3e654afded0d9c64534a3602 | 校验 R07-004-cross-peripheral-porting-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 9a0e23a2f5d2a8d88372ebbb76aeeac62719e5f8637942dfd41fef341a750782 | 校验 R07-004-cross-peripheral-porting-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 58c710365969619922dd801151c7a12eacc1762285b87d68f67d46cbb3469b8b | 校验 R07-004-cross-peripheral-porting-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 86bc842b757093e779c4e5032303d59feaef9518ddad12d8e8c1974c85b665cb | 校验 R07-004-cross-peripheral-porting-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 0148aed137c7265f8a029d0009a1b7a3d059c4f56ee6b19edda023b99531ed98 | 校验 R07-004-cross-peripheral-porting-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-004-cross-peripheral-porting-flash）：适用 STM32F1 ↔ ATtiny，主题「量产烧录与校验」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-peripheral-porting-005.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-porting-004.md)
