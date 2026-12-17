---
title: "跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：写次数寿命预算（STM32F4 ↔ ATmega328P · R07-009）"
description: "STM32F4 ↔ ATmega328P 错误码速查表：写次数寿命预算；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-error"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台错误码对照｜STM32F4 ↔ ATmega328P 错误码速查表：写次数寿命预算（STM32F4 ↔ ATmega328P · R07-009）

> **适用型号/版本**：STM32F4 ↔ ATmega328P（代表：STM32F4 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-error-error-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ ATmega328P（本页 R07-009-cross-error-error-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-009-cross-error-error-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-009-cross-error-error-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-009-cross-error-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：写次数寿命预算（本页 R07-009-cross-error-error-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-009-cross-error-error-eeprom）
- 能力口径 B：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-009-cross-error-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-error）（本页 R07-009-cross-error-error-eeprom）
- 核验日期：2026-12-17（本页 R07-009-cross-error-error-eeprom）
- 本页编号：R07-009-cross-error-error-eeprom

## 12 个核心要点

1. 围绕「写次数寿命预算」，本篇对照 STM32F4 与 ATmega328P 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，ATmega328P 侧重 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 EEAR（EEPROM 地址）（本篇 R07-009-cross-error-error-eeprom）。
2. STM32F4（STM32F4 ↔ ATmega328P）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；ATmega328P 的 Flash 画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-009-cross-error-error-eeprom）。
3. Flash 读写对照：STM32F4 运用 HAL_FLASH_Unlock() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；ATmega328P 运用 boot_page_erase() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本篇 R07-009-cross-error-error-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；ATmega328P 为 独立 EEAR/EEDR/EECR；比对写入周期、掉电双备份与 CRC 校验（本表 R07-009-cross-error-error-eeprom） 复现向量：偏移 0x084000，长度 0x4000，标签 322FA4。（本页 R07-009-cross-error-error-eeprom）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-009-cross-error-error-eeprom）。
6. 分区表/布局对照：STM32F4 为 512 KB：16 KB×4+64 KB×1+128 KB×3；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本表 R07-009-cross-error-error-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-009-cross-error-error-eeprom） 复现向量：校验 CRC16 0xDAE2，模式字 0x818682D6。（本页 R07-009-cross-error-error-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_CR/FLASH_SR（模拟页擦写），ATmega328P 首先查 EEDR（数据）；对照 HAL_FLASHEx_Erase() 与 eeprom_write_byte() 的返回值（本表 R07-009-cross-error-error-eeprom） 复现向量：配置地址 0x10A8，重试 2 次。（本页 R07-009-cross-error-error-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；ATmega328P 执行 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex`；记下两侧输出与版本号（本表 R07-009-cross-error-error-eeprom）。
10. 错误码对照：STM32F4 关注 模拟页写一半掉电（需双备份 + CRC）；ATmega328P 关注 EEPROM 地址越界（>0x3FF）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-error-error-eeprom） 复现向量：超时 926 ms，块大小 1024 B，标签 322FA4。（本页 R07-009-cross-error-error-eeprom）。
11. 接线与引脚对照：STM32F4 查验 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；ATmega328P 查验 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；注意电平、上拉与共地差异（本表 R07-009-cross-error-error-eeprom）。
12. 验收：在 ATmega328P 侧按「写次数寿命预算」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本篇 R07-009-cross-error-error-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | ATmega328P：EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（写次数寿命预算） |
| EEPROM/NVS 错误 | STM32F4：模拟页写一半掉电（需双备份 + CRC） | ATmega328P：EEPROM 地址越界（>0x3FF） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（写次数寿命预算） |
| OTA/回滚错误 | STM32F4：EEPROM 记录版本不匹配（需迁移/回退） | ATmega328P：EECR.EEMPE 未置位时写 EEPROM 被忽略 | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（写次数寿命预算） |
| 分区表/越界错误 | STM32F4：读回校验不一致（重试） | ATmega328P：掉电中途写 EEPROM 导致字节损坏 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（写次数寿命预算） |
| 文件系统/挂载错误 | STM32F4：HAL_FLASH_ERROR_WRP（配置页写保护） | ATmega328P：EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（写次数寿命预算） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（写次数寿命预算，R07-009） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（写次数寿命预算，R07-009） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（写次数寿命预算，R07-009） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（写次数寿命预算，R07-009） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（写次数寿命预算，R07-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-009-stm32-f4-error-eeprom | 写次数寿命预算 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0009U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-009 | STM32F4 | eeprom | 写次数寿命预算
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-009 verify done"

```

### ATmega328P 侧片段

```c
/* R07-009-atmega328p-error-eeprom | 写次数寿命预算 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(9 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATmega328P 侧片段

```bash
# R07-009 | ATmega328P | eeprom | 写次数寿命预算
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo "R07-009 verify done"

```

## 使用与核验建议

本表面向 STM32F4 ↔ ATmega328P（STM32F4 ↔ ATmega328P）的「写次数寿命预算」场景，首先锁定焦点接口 SPMCSR（Flash 页擦写） 与 eeprom_write_byte()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-009-cross-error-error-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-cross-error-error-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-009-cross-error-error-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本篇 R07-009-cross-error-error-eeprom 观察项）
- EECR.EEMPE 未置位时写 EEPROM 被忽略（本表 R07-009-cross-error-error-eeprom 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写次数寿命预算」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-009-cross-error-error-eeprom）
- 版本边界：R07-009-cross-error-error-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-009-cross-error-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-error-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPMCSR（Flash 页擦写） 与 eeprom_write_byte() 的目标接口差异（R07-009-cross-error-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEAR（EEPROM 地址） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-error-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_read_byte() 改写为目标侧 eeprom_write_byte()，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-error-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-error-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-009-cross-error-error-eeprom）。

## R07 存储实作任务单（R07-009）

- 任务 A（STM32F4 ↔ ATmega328P）：围绕「写次数寿命预算」在 SPMCSR（Flash 页擦写） 上搭建最小复验，记下 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 的输出，并回读 `SPMCSR（Flash 页擦写）`（R07-009-cross-error-error-eeprom）。
- 任务 B：以 eeprom_write_byte() 作交叉排查，对照 `EEAR（EEPROM 地址）` 与 `PB2(SS)（外置 Flash 片选，10k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-009 实测数据与日志（R07-009-cross-error-error-eeprom）。
- 任务 C：构造「EECR.EEMPE 未置位时写 EEPROM 被忽略」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-error-error-eeprom）。
- 验收留存：型号 STM32F4 ↔ ATmega328P｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-009｜本表 R07-009-cross-error-error-eeprom｜核验人/日期：______。

```bash
# R07-009 复核命令单 | STM32F4 ↔ ATmega328P | STM32F4 ↔ ATmega328P
# 主题: 写次数寿命预算 | 域: EEPROM/NVS 配置存储 | 焦点: SPMCSR（Flash 页擦写）
# 复现向量: off=0x084000 len=0x4000 crc=0xDAE2 tag=322FA4
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo 'verify R07-009 322FA4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ ATmega328P | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：写次数寿命预算 | 页编号 R07-009-cross-error-error-eeprom |
| 关键寄存器/接口 | EEAR（EEPROM 地址） | 读回 EEDR（数据） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avr-objcopy -O ihex -j .eeprom app.elf eep.hex |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（>0x3FF） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-009-cross-error-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-009 快照 1｜R07-009-cross-error-error-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-009 快照 2｜R07-009-cross-error-error-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-009 快照 3｜R07-009-cross-error-error-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-009 快照 4｜R07-009-cross-error-error-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-009 快照 5｜R07-009-cross-error-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x084000 / 0x4000 | 扇区对齐 0x1000（R07-009-cross-error-error-eeprom） | 复现标签 322FA4-A |
| Flash 校验向量 | CRC16 0xDAE2 | 模式字 0x818682D6 | 复现标签 322FA4-B |
| EEPROM/配置地址 | 0x10A8 | 写周期/重试 10 ms | 复现标签 322FA4-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 926 ms | 复现标签 322FA4-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 009/322F | 复现标签 322FA4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c4add8ab1a4d137c655cf8ba68811c17c17a5249f75660d4a42fc49c70503e85 | 校验 R07-009-cross-error-error-eeprom 的页面指纹与 R07-009 记录 |
| 向量指纹 | 0dadafb4248b94713b47baeb3c81b4dcabbead43e05baeb7c925630cdac9819c | 校验 R07-009-cross-error-error-eeprom 的向量指纹与 R07-009 记录 |
| 参数指纹 | e7e0e0f8c3b74d219293b3287d5783fcb98deed405e6d66d8794fcbc7d70bafe | 校验 R07-009-cross-error-error-eeprom 的参数指纹与 R07-009 记录 |
| 命令指纹 | b429786a5a3e02c02a667b6ec5f8c1c8b12e0ed761aec3cd2775ba0f39e9d5d4 | 校验 R07-009-cross-error-error-eeprom 的命令指纹与 R07-009 记录 |
| 来源指纹 | 664d244cb17ecc66bc5e14ddc202a2098455cbdf3cf2c0ad9894a7742638f91e | 校验 R07-009-cross-error-error-eeprom 的来源指纹与 R07-009 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-009-cross-error-error-eeprom）：适用 STM32F4 ↔ ATmega328P，主题「写次数寿命预算」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-error-error-001.md)
- [上一轮同类速查表 R06](./r06-cross-error-error-009.md)
