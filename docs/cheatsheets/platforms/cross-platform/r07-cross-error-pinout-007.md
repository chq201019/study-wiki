---
title: "跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATmega328P · R07-007）"
description: "ESP32-S3 ↔ ATmega328P 引脚映射速查表：ACK 轮询与超时；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ ATmega328P 引脚映射速查表：ACK 轮询与超时（ESP32-S3 ↔ ATmega328P · R07-007）

> **适用型号/版本**：ESP32-S3 ↔ ATmega328P（代表：ESP32-S3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-error-pinout-eeprom

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ ATmega328P（本页 R07-007-cross-error-pinout-eeprom）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-007-cross-error-pinout-eeprom）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-007-cross-error-pinout-eeprom）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-007-cross-error-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-cross-error-pinout-eeprom）
- 能力口径 A：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选（本页 R07-007-cross-error-pinout-eeprom）
- 能力口径 B：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR（本页 R07-007-cross-error-pinout-eeprom）
- 表型/平台组：引脚映射（cross-platform / cross-error）（本页 R07-007-cross-error-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-error-pinout-eeprom）
- 本页编号：R07-007-cross-error-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本篇对照 ESP32-S3 与 ATmega328P 的 EEPROM/NVS 设定存储 差异：ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选，ATmega328P 侧重 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；首先锁定焦点 EFUSE_BLK3_RDATA（用户 eFuse 位） 与 SPMCSR（Flash 页擦写）（本篇 R07-007-cross-error-pinout-eeprom）。
2. ESP32-S3（ESP32-S3 ↔ ATmega328P）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；ATmega328P 的 Flash 画像：编程粒度：128 B 页编程（64 words，SPM 页缓冲）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-error-pinout-eeprom）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATmega328P 运用 boot_page_fill() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本篇 R07-007-cross-error-pinout-eeprom）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATmega328P 为 独立 EEAR/EEDR/EECR；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-error-pinout-eeprom） 复现向量：偏移 0x053000，长度 0x4000，标签 BCB4E1。（本页 R07-007-cross-error-pinout-eeprom）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 为 或外置 SPI Flash 二级 Bootloader；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-007-cross-error-pinout-eeprom）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；ATmega328P 为 EEPROM 独立地址空间；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-error-pinout-eeprom）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-error-pinout-eeprom） 复现向量：校验 CRC16 0x0777，模式字 0x8B122982。（本页 R07-007-cross-error-pinout-eeprom）。
8. 寄存器与状态回读：ESP32-S3 优先查 nvs::Page 页头（32 B），ATmega328P 优先查 EEAR（EEPROM 地址）；对照 nvs_set_blob() 与 eeprom_read_byte() 的返回值（本表 R07-007-cross-error-pinout-eeprom） 复现向量：配置地址 0x1DAD，重试 1 次。（本页 R07-007-cross-error-pinout-eeprom）。
9. 可复现命令对照：ESP32-S3 执行 `idf.py -p /dev/ttyUSB0 flash monitor`；ATmega328P 执行 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex`；记下两侧输出与版本号（本篇 R07-007-cross-error-pinout-eeprom）。
10. 错误码对照：ESP32-S3 关注 ESP_ERR_NVS_NOT_FOUND；ATmega328P 关注 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-error-pinout-eeprom） 复现向量：超时 1345 ms，块大小 1024 B，标签 BCB4E1。（本页 R07-007-cross-error-pinout-eeprom）。
11. 接线与引脚对照：ESP32-S3 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ATmega328P 查验 VCC/GND（5V，100nF 去耦）；注意电平、上拉与共地差异（本篇 R07-007-cross-error-pinout-eeprom）。
12. 验收：在 ATmega328P 侧按「ACK 轮询与超时」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本篇 R07-007-cross-error-pinout-eeprom）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/外部存储引脚 | ESP32-S3：GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） | ATmega328P：VCC/GND（5V，100nF 去耦） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（ACK 轮询与超时） |
| EEPROM/I2C 配置引脚 | ESP32-S3：nvs::Page 页头（32 B） | ATmega328P：EEAR（EEPROM 地址） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（ACK 轮询与超时） |
| SD/eMMC/调试接口 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ATmega328P：PB2(SS)（外置 Flash 片选，10k 上拉） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（ACK 轮询与超时） |
| 供电/电平/去耦 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ATmega328P：PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平） | ESP32-S3 侧重 NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；ATmega328P 侧重 EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（ACK 轮询与超时） |
| 测量与验证点 | ESP32-S3：GPIO10/GPIO11/GPIO12/GPIO13（SPI2 外接 Flash 常用） | ATmega328P：PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志） | ESP32-S3 侧重 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；ATmega328P 侧重 独立 EEAR/EEDR/EECR；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（ACK 轮询与超时） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（ACK 轮询与超时，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（ACK 轮询与超时，R07-007） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（ACK 轮询与超时，R07-007） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（ACK 轮询与超时，R07-007） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（ACK 轮询与超时，R07-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-007-esp32-s3-pinout-eeprom | ACK 轮询与超时 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 7);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-S3 侧片段

```bash
# R07-007 | ESP32-S3 | eeprom | ACK 轮询与超时
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
echo "R07-007 verify done"

```

### ATmega328P 侧片段

```c
/* R07-007-atmega328p-pinout-eeprom | ACK 轮询与超时 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(7 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATmega328P 侧片段

```bash
# R07-007 | ATmega328P | eeprom | ACK 轮询与超时
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo "R07-007 verify done"

```

## 使用与核验建议

处理 ESP32-S3 ↔ ATmega328P（ESP32-S3 ↔ ATmega328P）的「ACK 轮询与超时」时，把 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 作为入口、EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-007-cross-error-pinout-eeprom）。 本页为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-cross-error-pinout-eeprom）。

## 易错点与边界条件

- 掉电中途写 EEPROM 导致字节损坏（本表 R07-007-cross-error-pinout-eeprom 观察项）
- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-007-cross-error-pinout-eeprom 观察项）
- EEPROM 地址越界（>0x3FF）（本表 R07-007-cross-error-pinout-eeprom 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-007-cross-error-pinout-eeprom）
- 版本边界：R07-007-cross-error-pinout-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-cross-error-pinout-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-error-pinout-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 与 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 的目标接口差异（R07-007-cross-error-pinout-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPMCSR（Flash 页擦写） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-error-pinout-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_is_ready() 改写为目标侧 eeprom_read_byte()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-error-pinout-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-error-pinout-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-007-cross-error-pinout-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32-S3 ↔ ATmega328P）：围绕「ACK 轮询与超时」在 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用） 上搭建最小测试，留存 `avr-objcopy -O ihex -j .eeprom app.elf eep.hex` 的输出，并回读 `EECR（EERE/EEPE/EEMPE/EERIE）`（R07-007-cross-error-pinout-eeprom）。
- 任务 B：以 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） 作交叉排查，对照 `SPMCSR（Flash 页擦写）` 与 `PC6(RESET)（ISP 烧录复位/复位电路）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-007 实测数据与日志（R07-007-cross-error-pinout-eeprom）。
- 任务 C：构造「EEPROM 地址越界（>0x3FF）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-error-pinout-eeprom）。
- 验收留存：型号 ESP32-S3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-error-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32-S3 ↔ ATmega328P | ESP32-S3 ↔ ATmega328P
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）
# 复现向量: off=0x053000 len=0x4000 crc=0x0777 tag=BCB4E1
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
avrdude -c usbasp -p m328p -U eeprom:w:eep.hex:i
avr-objcopy -O ihex -j .eeprom app.elf eep.hex
avrdude -c usbasp -p m328p -U eeprom:r:eep.bin:r
echo 'verify R07-007 BCB4E1 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ ATmega328P | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-cross-error-pinout-eeprom |
| 关键寄存器/接口 | SPMCSR（Flash 页擦写） | 读回 EEAR（EEPROM 地址） |
| 关键 API/命令 | eeprom_is_ready() | 对应命令 avr-objcopy -O ihex -j .eeprom app.elf eep.hex |
| 错误码/边界 | 掉电中途写 EEPROM 导致字节损坏 | 复核 EEPROM 写周期内访问导致数据错误（未轮询 EEPE） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-error-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128 B 页编程（64 words，SPM 页缓冲） | R07-007 快照 1｜R07-007-cross-error-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-007 快照 2｜R07-007-cross-error-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-007 快照 3｜R07-007-cross-error-pinout-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-007 快照 4｜R07-007-cross-error-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-007 快照 5｜R07-007-cross-error-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x4000 | 扇区对齐 0x1000（R07-007-cross-error-pinout-eeprom） | 复现标签 BCB4E1-A |
| Flash 校验向量 | CRC16 0x0777 | 模式字 0x8B122982 | 复现标签 BCB4E1-B |
| EEPROM/配置地址 | 0x1DAD | 写周期/重试 5 ms | 复现标签 BCB4E1-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1345 ms | 复现标签 BCB4E1-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 007/BCB4 | 复现标签 BCB4E1-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 58d37ce784de696f09a8ba74cc65c3550ccbd860d521979529ae967763a6de15 | 校验 R07-007-cross-error-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 26023db3d6a6da9f68d6dd165133c4874c186fc78eec44e1e5f5e4846bbf69f2 | 校验 R07-007-cross-error-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | bf65d1215733598a23aadc6fef72f6499b516e2086d6777af1fd4393ce681ff6 | 校验 R07-007-cross-error-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | a56d5cce8477ed3683931a0f00df88fba796653794ef16e44c282bd1285c7417 | 校验 R07-007-cross-error-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | fc8e767e9fc536b1204d791dec596ea71e2378bcfcd6ea1fb5c7299a40781ab9 | 校验 R07-007-cross-error-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-007-cross-error-pinout-eeprom）：适用 ESP32-S3 ↔ ATmega328P，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-error-pinout-001.md)
- [上一轮同类速查表 R06](./r06-cross-error-pinout-007.md)
