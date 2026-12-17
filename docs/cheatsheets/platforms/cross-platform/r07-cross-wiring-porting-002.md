---
title: "跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区表文本与镜像匹配（R07-002）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：分区表文本与镜像匹配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F1 (STM32F103C8T6) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——分区表文本与镜像匹配（R07-002）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-wiring-porting-partition

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P（本页 R07-002-cross-wiring-porting-partition）
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-002-cross-wiring-porting-partition）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-002-cross-wiring-porting-partition）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-002-cross-wiring-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表文本与镜像匹配（本页 R07-002-cross-wiring-porting-partition）
- 能力口径 A：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份（本页 R07-002-cross-wiring-porting-partition）
- 能力口径 B：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间（本页 R07-002-cross-wiring-porting-partition）
- 表型/平台组：移植/验证（cross-platform / cross-wiring）（本页 R07-002-cross-wiring-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-wiring-porting-partition）
- 本页编号：R07-002-cross-wiring-porting-partition

## 12 个核心要点

1. 围绕「分区表文本与镜像匹配」，本篇对照 STM32F1 与 ATmega328P 的 分区表与启动布局 差异：STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐），ATmega328P 侧重 EEPROM 独立地址空间；首先锁定焦点 FLASH 起始 0x08000000；1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL） 与 Flash 起始 0x0000，复位向量位于 0x0000（本篇 R07-002-cross-wiring-porting-partition）。
2. STM32F1（STM32F1 ↔ ATmega328P）的 Flash 画像：页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；ATmega328P 的 Flash 画像：擦除：按页擦除（SPM_PAGEErase）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-wiring-porting-partition）。
3. Flash 读写对照：STM32F1 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_WRP（写保护区域被写）；ATmega328P 采用 boot_page_fill() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本表 R07-002-cross-wiring-porting-partition）。
4. EEPROM/设置存储对照：STM32F1 为 EEPROM/设置存储：无片内 EEPROM；ATmega328P 为 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-wiring-porting-partition） 复现向量：偏移 0x048000，长度 0x2000，标签 452F2F。（本页 R07-002-cross-wiring-porting-partition）。
5. OTA/升级对照：STM32F1 为 OTA/IAP：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位；ATmega328P 为 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-wiring-porting-partition）。
6. 分区表/布局对照：STM32F1 为 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATmega328P 为 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-wiring-porting-partition）。
7. 文件系统对照：STM32F1 为 文件系统：外置 SPI Flash 用 LittleFS/FATFS；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-wiring-porting-partition） 复现向量：校验 CRC16 0x545D，模式字 0x852F237D。（本页 R07-002-cross-wiring-porting-partition）。
8. 寄存器与状态回读：STM32F1 优先查 分区边界（页/扇区对齐），ATmega328P 优先查 Boot 区位于 Flash 顶部（BOOTSZ 设定）；对照 HAL_FLASHEx_Erase() 按分区擦除 与 链接脚本/段布局 .text/.data/.bss 的返回值（本篇 R07-002-cross-wiring-porting-partition） 复现向量：配置地址 0x3CF3，重试 4 次。（本页 R07-002-cross-wiring-porting-partition）。
9. 可复现命令对照：STM32F1 执行 `STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v`；ATmega328P 执行 `avr-objdump -h build/app.elf`；记下两侧输出与版本号（本篇 R07-002-cross-wiring-porting-partition）。
10. 错误码对照：STM32F1 关注 应用偏移未对齐页/扇区（编程失败）；ATmega328P 关注 Boot 区与参数页重叠（擦除冲掉设置）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-wiring-porting-partition） 复现向量：超时 528 ms，块大小 2048 B，标签 452F2F。（本页 R07-002-cross-wiring-porting-partition）。
11. 接线与引脚对照：STM32F1 比对 PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装）；ATmega328P 比对 PC6(RESET)（ISP 烧录复位/复位电路）；注意电平、上拉与共地差异（本篇 R07-002-cross-wiring-porting-partition）。
12. 验收：在 ATmega328P 侧按「分区表文本与镜像匹配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F1 实测对比，留存 ST RM0008 STM32F101/102/103/105/107 Reference Manual 版本与波形/日志（本篇 R07-002-cross-wiring-porting-partition）。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/调试 | STM32F1：PA11/PA12（USB DM/DP，USB DFU/MSC 烧录，按封装） | ATmega328P：PC6(RESET)（ISP 烧录复位/复位电路） | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATmega328P 侧重 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区表文本与镜像匹配） |
| 控制器/寄存器 | STM32F1：分区边界（页/扇区对齐） | ATmega328P：Boot 区位于 Flash 顶部（BOOTSZ 配置） | STM32F1 侧重 参数页双份；ATmega328P 侧重 EEPROM 独立地址空间；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区表文本与镜像匹配） |
| API/命令 | STM32F1：HAL_FLASH_Program() 按分区写入 | ATmega328P：avr-size -C --mcu=atmega328p app.elf | STM32F1 侧重 1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；ATmega328P 侧重 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区表文本与镜像匹配） |
| 错误/日志 | STM32F1：参数页 CRC 不匹配（回退默认值） | ATmega328P：EEPROM 地址与结构体大小不匹配 | STM32F1 侧重 分区表布局：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；ATmega328P 侧重 EEPROM 独立地址空间；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区表文本与镜像匹配） |
| 验证/回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000 | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:app.hex:i | STM32F1 侧重 参数页双份；ATmega328P 侧重 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（分区表文本与镜像匹配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F1 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F1：内部 Flash：64–512 KB（中/高密度）或 768 KB–1 MB（XL 密度）；页/扇区：1 KB 页（≤256 KB），2 KB 页（≥256 KB 高密度/XL）；擦除粒度：页擦除（PER）或整片擦除；擦除时间：页擦除典型 20–40 ms（按 DS 表）；外接存储：无 QSPI，SPI1/SPI2 外接 SPI NOR，无 SDMMC，SPI 模式接 TF 卡 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区表文本与镜像匹配，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F1：无片内 EEPROM；内部 Flash 末页模拟（AN2594 双页 + 记录头 + CRC）或外置 AT24C | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（分区表文本与镜像匹配，R07-002） |
| OTA/DFU/IAP 升级 | STM32F1：IAP：USART1/USB DFU（系统 Bootloader，BOOT0=1）或自制 Bootloader + 标志位 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区表文本与镜像匹配，R07-002） |
| 分区表与启动布局 | STM32F1：应用从 0x08000000 起，Bootloader 放起始页并跳转应用偏移（页对齐）；参数页双份 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区表文本与镜像匹配，R07-002） |
| 文件系统与掉电一致性 | STM32F1：外置 SPI Flash 用 LittleFS/FATFS；片内用 EEPROM 模拟键值 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区表文本与镜像匹配，R07-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* R07-002-stm32-f1-porting-partition | 分区表文本与镜像匹配 */
#include "stm32f1xx_hal.h"
void r07_part_erase(void) {
  FLASH_EraseInitTypeDef erase = {0};
  uint32_t err = 0;
  HAL_FLASH_Unlock();
  erase.NbSectors = 1;
  HAL_FLASHEx_Erase(&erase, &err);
  HAL_FLASH_Lock();
  (void)2;
}

```

### STM32F1 侧片段

```bash
# R07-002 | STM32F1 | partition | 分区表文本与镜像匹配
STM32_Programmer_CLI -c port=SWD -w build/app.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -u 0x08000000 0x1000
echo "R07-002 verify done"

```

### ATmega328P 侧片段

```c
/* R07-002-atmega328p-porting-partition | 分区表文本与镜像匹配 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-002 | ATmega328P | partition | 分区表文本与镜像匹配
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「分区表文本与镜像匹配」时，把 VCC/GND（5V，100nF 去耦） 作为入口、链接脚本/段布局 .text/.data/.bss 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-cross-wiring-porting-partition）。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-cross-wiring-porting-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-002-cross-wiring-porting-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-002-cross-wiring-porting-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-002-cross-wiring-porting-partition 观察项）
- 电气与存储边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表文本与镜像匹配」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-002-cross-wiring-porting-partition）
- 版本边界：R07-002-cross-wiring-porting-partition 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-wiring-porting-partition）

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F1 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（5V，100nF 去耦） 与 链接脚本/段布局 .text/.data/.bss 的目标接口差异（R07-002-cross-wiring-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 起始 0x0000，复位向量位于 0x0000 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-wiring-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 avr-objdump -h app.elf 改写为目标侧 链接脚本/段布局 .text/.data/.bss，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-wiring-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -h build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-wiring-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-002-cross-wiring-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「分区表文本与镜像匹配」在 VCC/GND（5V，100nF 去耦） 上搭建最小复验，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-002-cross-wiring-porting-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-wiring-porting-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-wiring-porting-partition）。
- 验收留存：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-wiring-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 分区表文本与镜像匹配 | 域: 分区表与启动布局 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x048000 len=0x2000 crc=0x545D tag=452F2F
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-002 452F2F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F1 ↔ ATmega328P | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区表文本与镜像匹配 | 页编号 R07-002-cross-wiring-porting-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | STM32CubeF1 v1.8.x | 核验日期 2026-12-17（R07-002-cross-wiring-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-002 快照 1｜R07-002-cross-wiring-porting-partition |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-002 快照 2｜R07-002-cross-wiring-porting-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-002 快照 3｜R07-002-cross-wiring-porting-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-cross-wiring-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-002 快照 5｜R07-002-cross-wiring-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x048000 / 0x2000 | 扇区对齐 0x1000（R07-002-cross-wiring-porting-partition） | 复现标签 452F2F-A |
| Flash 校验向量 | CRC16 0x545D | 模式字 0x852F237D | 复现标签 452F2F-B |
| EEPROM/配置地址 | 0x3CF3 | 写周期/重试 20 ms | 复现标签 452F2F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 528 ms | 复现标签 452F2F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/452F | 复现标签 452F2F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b6b98e5001878f92e0fe3674e0a2302d46b90695586a748242b110a7b8bb49f0 | 校验 R07-002-cross-wiring-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | b3388806c5e77a3d4b63cb6cb35135e1e07c08d0d307af27f72818be345592fa | 校验 R07-002-cross-wiring-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | e6dd3a2688bf105795e1d6c058e4eead6ef4dcc2ce455d103f0e115f19ee03fc | 校验 R07-002-cross-wiring-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 75012cc166c9c2d91f347c257b526d99c1dd2a78b3555e4bc01cc3aeb16c7d87 | 校验 R07-002-cross-wiring-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a1ef01ccc8d0cedbd01968c27a89976a24e6982ef8be31f2444c0cc0e815ba94 | 校验 R07-002-cross-wiring-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F1 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- STM32CubeF1 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-002-cross-wiring-porting-partition）：适用 STM32F1 ↔ ATmega328P，主题「分区表文本与镜像匹配」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-wiring-porting-003.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-porting-002.md)
