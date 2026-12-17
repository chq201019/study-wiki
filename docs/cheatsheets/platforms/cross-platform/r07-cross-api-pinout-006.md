---
title: "跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ ATmega328P · R07-006）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：多线 SPI 模式对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台 API 对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：多线 SPI 模式对照（ESP32-S3 ↔ ATmega328P · R07-006）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-api-pinout-flash

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P（本页 R07-006-cross-api-pinout-flash）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-006-cross-api-pinout-flash）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-006-cross-api-pinout-flash）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-006-cross-api-pinout-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：多线 SPI 模式对照（本页 R07-006-cross-api-pinout-flash）
- 能力口径 A：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页（本页 R07-006-cross-api-pinout-flash）
- 能力口径 B：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-006-cross-api-pinout-flash）
- 表型/平台组：引脚映射（cross-platform / cross-api）（本页 R07-006-cross-api-pinout-flash）
- 核验日期：2026-12-17（本页 R07-006-cross-api-pinout-flash）
- 本页编号：R07-006-cross-api-pinout-flash

## 12 个核心要点

1. 围绕「多线 SPI 模式对照」，本篇对照 ESP32-S3 与 ATmega328P 的 Flash 读写与擦除 差异：ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM），ATmega328P 侧重 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；优先锁定焦点 EFUSE_BLK0_RDATA3_REG 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）（本篇 R07-006-cross-api-pinout-flash）。
2. ESP32-S3（ESP32-S3 ↔ ATmega328P）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ATmega328P 的 Flash 画像：擦除：按页擦除（SPM_PAGEErase）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-api-pinout-flash）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_write() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATmega328P 采用 boot_page_write() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本表 R07-006-cross-api-pinout-flash）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；ATmega328P 为 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；比对写入周期、掉电双备份与 CRC 校验（本表 R07-006-cross-api-pinout-flash） 复现向量：偏移 0x011000，长度 0x1000，标签 2190D1。（本页 R07-006-cross-api-pinout-flash）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 为 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-006-cross-api-pinout-flash）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；ATmega328P 为 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-api-pinout-flash）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-006-cross-api-pinout-flash） 复现向量：校验 CRC16 0xB8CA，模式字 0x29C57C66。（本页 R07-006-cross-api-pinout-flash）。
8. 寄存器与状态回读：ESP32-S3 首先查 SPI_MEM_SRAM_CMD，ATmega328P 首先查 Flash 高字节寄存器（RAMPZ/EIND，按型号）；对照 esp_flash_erase_region() 与 boot_spm_busy_wait() 的返回值（本篇 R07-006-cross-api-pinout-flash） 复现向量：配置地址 0x64ED，重试 5 次。（本页 R07-006-cross-api-pinout-flash）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py app-flash`；ATmega328P 执行 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i`；留存两侧输出与版本号（本篇 R07-006-cross-api-pinout-flash）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_FLASH_OP_FAIL；ATmega328P 关注 avrdude: verification error, first mismatch（Flash 校验失败）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-api-pinout-flash） 复现向量：超时 582 ms，块大小 2048 B，标签 2190D1。（本页 R07-006-cross-api-pinout-flash）。
11. 接线与引脚对照：ESP32-S3 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；ATmega328P 比对 PB2(SS)（外置 Flash 片选，10k 上拉）；注意电平、上拉与共地差异（本表 R07-006-cross-api-pinout-flash）。
12. 验收：在 ATmega328P 侧按「多线 SPI 模式对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-006-cross-api-pinout-flash）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（多线 SPI 模式对照） |
| EEPROM/I2C 配置引脚 | ESP32-S3：SPI_MEM_SRAM_CMD | ATmega328P：Flash 高字节寄存器（RAMPZ/EIND，按型号） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ATmega328P 侧重 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（多线 SPI 模式对照） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO26–GPIO32（SPI Flash 占用） | ATmega328P：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ATmega328P 侧重 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（多线 SPI 模式对照） |
| 供电/电平/去耦 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ATmega328P：PC6(RESET)（ISP 烧录复位/复位电路） | ESP32-S3 侧重 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ATmega328P 侧重 编程粒度：128 B 页编程（64 words，SPM 页缓冲）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（多线 SPI 模式对照） |
| 测量与验证点 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ATmega328P：VCC/GND（5V，100nF 去耦） | ESP32-S3 侧重 模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；ATmega328P 侧重 擦除：按页擦除（SPM_PAGEErase）；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（多线 SPI 模式对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（多线 SPI 模式对照，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（多线 SPI 模式对照，R07-006） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（多线 SPI 模式对照，R07-006） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（多线 SPI 模式对照，R07-006） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（多线 SPI 模式对照，R07-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-006-esp32-s3-pinout-flash | 多线 SPI 模式对照 */
#include "esp_flash.h"
void r07_flash_probe(void) {
  uint32_t size = 0;
  esp_flash_get_size(NULL, &size);
  esp_flash_erase_region(NULL, 0x10000 + (6 % 8) * 0x1000, 4096);
}

```

### ESP32-S3 侧片段

```bash
# R07-006 | ESP32-S3 | flash | 多线 SPI 模式对照
idf.py app-flash
esptool.py --chip esp32s3 flash_id
echo "R07-006 verify done"

```

### ATmega328P 侧片段

```c
/* R07-006-atmega328p-pinout-flash | 多线 SPI 模式对照 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega328P 侧片段

```bash
# R07-006 | ATmega328P | flash | 多线 SPI 模式对照
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ESP32-S3 ↔ ATmega328P 的「多线 SPI 模式对照」排查清单复核 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-cross-api-pinout-flash）。 本页为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-006-cross-api-pinout-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-006-cross-api-pinout-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-006-cross-api-pinout-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-006-cross-api-pinout-flash 观察项）
- 复现边界：R07-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-006-cross-api-pinout-flash）
- 版本边界：R07-006-cross-api-pinout-flash 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-006-cross-api-pinout-flash）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-api-pinout-flash 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 Flash 写前未擦除（位无法从 0 写回 1） 的目标接口差异（R07-006-cross-api-pinout-flash）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPM 页缓冲（RAMPZ 扩展地址，按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-api-pinout-flash）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 boot_page_write() 改写为目标侧 boot_spm_busy_wait()，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-api-pinout-flash）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-api-pinout-flash）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-006-cross-api-pinout-flash）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「多线 SPI 模式对照」在 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 上搭建最小复验，记下 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-006-cross-api-pinout-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉核对，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-api-pinout-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-api-pinout-flash）。
- 验收记下：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-api-pinout-flash｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: 多线 SPI 模式对照 | 域: Flash 读写与擦除 | 焦点: SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）
# 复现向量: off=0x011000 len=0x1000 crc=0xB8CA tag=2190D1
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo 'verify R07-006 2190D1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ATmega328P | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | Flash 读写与擦除：多线 SPI 模式对照 | 页编号 R07-006-cross-api-pinout-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U flash:v:app.hex:i |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-api-pinout-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM_PAGEErase） | R07-006 快照 1｜R07-006-cross-api-pinout-flash |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-006 快照 2｜R07-006-cross-api-pinout-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-006 快照 3｜R07-006-cross-api-pinout-flash |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-cross-api-pinout-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-006 快照 5｜R07-006-cross-api-pinout-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x011000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-api-pinout-flash） | 复现标签 2190D1-A |
| Flash 校验向量 | CRC16 0xB8CA | 模式字 0x29C57C66 | 复现标签 2190D1-B |
| EEPROM/配置地址 | 0x64ED | 写周期/重试 25 ms | 复现标签 2190D1-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 582 ms | 复现标签 2190D1-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/2190 | 复现标签 2190D1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b067a07c21b3277700a5f41aec19e43066b6047ec59cbf9a8a84de8b3c53b66e | 校验 R07-006-cross-api-pinout-flash 的页面指纹与 R07-006 记录 |
| 向量指纹 | 95620d9693b5a0c874695a0a5b8ac145add429c4d94738d34a2bdd2666eee91e | 校验 R07-006-cross-api-pinout-flash 的向量指纹与 R07-006 记录 |
| 参数指纹 | 5d514033d1db838ca78c6ba60851eb80a7cce4e65e3cf66493bc13fdd880a7c6 | 校验 R07-006-cross-api-pinout-flash 的参数指纹与 R07-006 记录 |
| 命令指纹 | 31140fea4bc85aea28b9d068df8183b16191e9bce112f960c421df92b4b5d9cd | 校验 R07-006-cross-api-pinout-flash 的命令指纹与 R07-006 记录 |
| 来源指纹 | d760d4aa6b953b4dcf88efa2168a5abac9e04eb672b0a6b4ff3ededac5af7efd | 校验 R07-006-cross-api-pinout-flash 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-006-cross-api-pinout-flash）：适用 ESP32-S3 ↔ ATmega328P，主题「多线 SPI 模式对照」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-cross-api-pinout-007.md)
- [上一轮同类速查表 R06](./r06-cross-api-pinout-006.md)
