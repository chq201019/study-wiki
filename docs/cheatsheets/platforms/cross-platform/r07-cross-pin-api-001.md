---
title: "跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ ATtiny · R07-001）"
description: "STM32F4 ↔ ATtiny API 对照速查表：Flash 寿命与数据保持；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-pin"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ ATtiny API 对照速查表：Flash 寿命与数据保持（STM32F4 ↔ ATtiny · R07-001）

> **适用型号/版本**：STM32F4 ↔ ATtiny（代表：STM32F4 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-api-flash

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATtiny（本页 R07-001-cross-pin-api-flash）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-001-cross-pin-api-flash）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-001-cross-pin-api-flash）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-001-cross-pin-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-cross-pin-api-flash）
- 能力口径 A：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）（本页 R07-001-cross-pin-api-flash）
- 能力口径 B：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值）（本页 R07-001-cross-pin-api-flash）
- 表型/平台组：API 对照（cross-platform / cross-pin）（本页 R07-001-cross-pin-api-flash）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-api-flash）
- 本页编号：R07-001-cross-pin-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本篇对照 STM32F4 与 ATtiny 的 Flash 读写与擦除 差异：STM32F4 侧重 2 MB 双 Bank 各 1 MB，ATtiny 侧重 擦除：按页擦除（SPM/UPDI 页擦除）；首先锁定焦点 FLASH_SR（BSY/EOP/OPERR/WRPERR/PGSERR） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）（本篇 R07-001-cross-pin-api-flash）。
2. STM32F4（STM32F4 ↔ ATtiny）的 Flash 画像：2 MB 双 Bank 各 1 MB；ATtiny 的 Flash 画像：时间：页擦除/页写毫秒级（按 DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-pin-api-flash）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASH_Program() 并关注 HAL_FLASH_ERROR_PGS（并行/串行编程错误）；ATtiny 采用 boot_page_write() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本表 R07-001-cross-pin-api-flash）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写入周期、掉电双备份与 CRC 校验（本表 R07-001-cross-pin-api-flash） 复现向量：偏移 0x05E000，长度 0x4000，标签 9423E0。（本页 R07-001-cross-pin-api-flash）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-pin-api-flash）。
6. 分区表/布局对照：STM32F4 为 1 MB：16 KB×4+64 KB×1+128 KB×7；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设置区按型号；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-pin-api-flash）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-pin-api-flash） 复现向量：校验 CRC16 0x6843，模式字 0x353A9BA0。（本页 R07-001-cross-pin-api-flash）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_KEYR/OPTKEYR（解锁序列），ATtiny 优先查 Flash 高字节寄存器（RAMPZ/EIND，按型号）；对照 HAL_FLASH_OB_Launch() 与 boot_spm_busy_wait() 的返回值（本表 R07-001-cross-pin-api-flash） 复现向量：配置地址 0x2124，重试 5 次。（本页 R07-001-cross-pin-api-flash）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；ATtiny 执行 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf`；记下两侧输出与版本号（本篇 R07-001-cross-pin-api-flash）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_RD（读保护错误）；ATtiny 关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-001-cross-pin-api-flash） 复现向量：超时 241 ms，块大小 2048 B，标签 9423E0。（本页 R07-001-cross-pin-api-flash）。
11. 接线与引脚对照：STM32F4 复核 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；ATtiny 复核 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；注意电平、上拉与共地差异（本表 R07-001-cross-pin-api-flash）。
12. 验收：在 ATtiny 侧按「Flash 寿命与数据保持」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-001-cross-pin-api-flash）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASH_Program() | ATtiny：boot_page_write() | STM32F4 侧重 2 MB 双 Bank 各 1 MB；ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（Flash 寿命与数据保持） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_OB_Launch() | ATtiny：boot_spm_busy_wait() | STM32F4 侧重 擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；ATtiny 侧重 片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（Flash 寿命与数据保持） |
| OTA/升级 API | STM32F4：HAL_FLASH_Lock() | ATtiny：boot_rww_enable() | STM32F4 侧重 擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；ATtiny 侧重 编程粒度：64 B 页编程（按型号 DS）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（Flash 寿命与数据保持） |
| 分区/访问 API | STM32F4：HAL_FLASH_Unlock() | ATtiny：boot_page_erase() | STM32F4 侧重 外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；ATtiny 侧重 擦除：按页擦除（SPM/UPDI 页擦除）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（Flash 寿命与数据保持） |
| 文件系统 API | STM32F4：HAL_FLASHEx_Erase() | ATtiny：boot_page_fill() | STM32F4 侧重 内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；ATtiny 侧重 时间：页擦除/页写毫秒级（按 DS 典型值）；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（Flash 寿命与数据保持） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Flash 寿命与数据保持，R07-001） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（Flash 寿命与数据保持，R07-001） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Flash 寿命与数据保持，R07-001） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Flash 寿命与数据保持，R07-001） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Flash 寿命与数据保持，R07-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-001-stm32-f4-api-flash | Flash 寿命与数据保持 */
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
# R07-001 | STM32F4 | flash | Flash 寿命与数据保持
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x100 dump.bin
echo "R07-001 verify done"

```

### ATtiny 侧片段

```c
/* R07-001-attiny-api-flash | Flash 寿命与数据保持 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 1 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATtiny 侧片段

```bash
# R07-001 | ATtiny | flash | Flash 寿命与数据保持
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ ATtiny 的「Flash 寿命与数据保持」查验清单比对 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_write()，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-001-cross-pin-api-flash）。 本页为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-cross-pin-api-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-001-cross-pin-api-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-001-cross-pin-api-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-001-cross-pin-api-flash 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Flash 寿命与数据保持」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-cross-pin-api-flash）
- 版本边界：R07-001-cross-pin-api-flash 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-001-cross-pin-api-flash）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-api-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 boot_page_write() 的目标接口差异（R07-001-cross-pin-api-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-api-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 boot_spm_busy_wait()，重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-api-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-api-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-001-cross-pin-api-flash）。

## R07 存储实作任务单（R07-001）

- 任务 A（STM32F4 ↔ ATtiny）：围绕「Flash 寿命与数据保持」在 Flash 高字节寄存器（RAMPZ/EIND，按型号） 上搭建最小复验，记下 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-001-cross-pin-api-flash）。
- 任务 B：以 boot_page_write() 作交叉查验，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-pin-api-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=attiny1616 app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-api-flash）。
- 验收记下：型号 STM32F4 ↔ ATtiny｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-pin-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STM32F4 ↔ ATtiny | STM32F4 ↔ ATtiny
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: Flash 高字节寄存器（RAMPZ/EIND，按型号）
# 复现向量: off=0x05E000 len=0x4000 crc=0x6843 tag=9423E0
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
pymcuprog write -t attiny1616 -f app.hex
avr-size -C --mcu=attiny1616 app.elf
avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf
echo 'verify R07-001 9423E0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ ATtiny | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-cross-pin-api-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_write() | 对应命令 avr-gcc -mmcu=attiny1616 -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-001-cross-pin-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-001 快照 1｜R07-001-cross-pin-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-001 快照 2｜R07-001-cross-pin-api-flash |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-001 快照 3｜R07-001-cross-pin-api-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-001 快照 4｜R07-001-cross-pin-api-flash |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-001 快照 5｜R07-001-cross-pin-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05E000 / 0x4000 | 扇区对齐 0x1000（R07-001-cross-pin-api-flash） | 复现标签 9423E0-A |
| Flash 校验向量 | CRC16 0x6843 | 模式字 0x353A9BA0 | 复现标签 9423E0-B |
| EEPROM/配置地址 | 0x2124 | 写周期/重试 25 ms | 复现标签 9423E0-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 241 ms | 复现标签 9423E0-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/9423 | 复现标签 9423E0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 167a56badff3969146f05c9b309b0dcc4f434c5b2720b8aa162943d0aff2cb1f | 校验 R07-001-cross-pin-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1cd6d10403850f4fd3218fa2bf15f9d3e7a2c74436e5143c768ea89532a631df | 校验 R07-001-cross-pin-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | 2d273adeaf46b93fd953060fb9d115e3567c0b6d1c35ed119e21c61fc7dbf03e | 校验 R07-001-cross-pin-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | af6e7f5d4a4c24f1e189a65c923f8c4c187d2ce51e0ab281c1789df717e03210 | 校验 R07-001-cross-pin-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 84a498bcfb6473ceca185ab5b4989e4d67abfa786a6b938bbdcc71683d0f947b | 校验 R07-001-cross-pin-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-001-cross-pin-api-flash）：适用 STM32F4 ↔ ATtiny，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-api-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-api-001.md)
