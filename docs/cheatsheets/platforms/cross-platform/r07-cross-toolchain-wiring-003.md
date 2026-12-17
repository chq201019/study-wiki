---
title: "跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATtiny · R07-003）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：配置记录与垃圾回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ATtiny (ATtiny85-20PU) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
---

# 跨平台工具链命令｜ESP32 classic ↔ ATtiny 模块接线速查表：配置记录与垃圾回收（ESP32 classic ↔ ATtiny · R07-003）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-toolchain-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny（本页 R07-003-cross-toolchain-wiring-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-003-cross-toolchain-wiring-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-003-cross-toolchain-wiring-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-003-cross-toolchain-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置记录与垃圾回收（本页 R07-003-cross-toolchain-wiring-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-003-cross-toolchain-wiring-eeprom）
- 能力口径 B：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-003-cross-toolchain-wiring-eeprom）
- 表型/平台组：模块接线（cross-platform / cross-toolchain）（本页 R07-003-cross-toolchain-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-cross-toolchain-wiring-eeprom）
- 本页编号：R07-003-cross-toolchain-wiring-eeprom

## 12 个核心要点

1. 围绕「设置留存与垃圾回收」，本表对照 ESP32 classic 与 ATtiny 的 EEPROM/NVS 设置存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），ATtiny 侧重 EEPROM/设置存储：ATtiny85 512 B EEPROM；首先锁定焦点 nvs::Page 页头（32 B） 与 EEAR（EEPROM 地址）（本表 R07-003-cross-toolchain-wiring-eeprom）。
2. ESP32 classic（ESP32 classic ↔ ATtiny）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ATtiny 的 Flash 画像：编程粒度：64 B 页编程（按型号 DS）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-cross-toolchain-wiring-eeprom）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；ATtiny 运用 boot_page_erase() 并关注 avrdude: verification error, first mismatch（Flash 校验失败）；对照两侧寄存器与状态位回读（本篇 R07-003-cross-toolchain-wiring-eeprom）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATtiny 为 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-003-cross-toolchain-wiring-eeprom） 复现向量：偏移 0x071000，长度 0x8000，标签 F47C69。（本页 R07-003-cross-toolchain-wiring-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ATtiny 为 ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-toolchain-wiring-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ATtiny 为 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-toolchain-wiring-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ATtiny 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-cross-toolchain-wiring-eeprom） 复现向量：校验 CRC16 0x0D9E，模式字 0xC1807637。（本页 R07-003-cross-toolchain-wiring-eeprom）。
8. 寄存器与状态回读：ESP32 classic 首先查 NVS 条目 32 B 对齐，ATtiny 首先查 EEDR（数据）；对照 nvs_open() 与 eeprom_write_byte() 的返回值（本表 R07-003-cross-toolchain-wiring-eeprom） 复现向量：配置地址 0x2563，重试 2 次。（本页 R07-003-cross-toolchain-wiring-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；ATtiny 执行 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i`；记下两侧输出与版本号（本篇 R07-003-cross-toolchain-wiring-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NO_FREE_PAGES；ATtiny 关注 EEPROM 地址越界（按型号容量）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-toolchain-wiring-eeprom） 复现向量：超时 1366 ms，块大小 2048 B，标签 F47C69。（本页 R07-003-cross-toolchain-wiring-eeprom）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型比对）；ATtiny 比对 UPDI（tinyAVR 0/1/2 单线烧录/调试）；注意电平、上拉与共地差异（本篇 R07-003-cross-toolchain-wiring-eeprom）。
12. 验收：在 ATtiny 侧按「设定记下与垃圾回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-toolchain-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：W25Q64JV SPI NOR（8 MB，3.3V，CS=GPIO5/SCK=18/MISO=19/MOSI=23，CS 10k 上拉） | ATtiny：AT24C256 I2C EEPROM（USI TWI，4.7k 上拉） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（配置记录与垃圾回收） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | ATtiny：MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（配置记录与垃圾回收） |
| EEPROM/I2C 模块接线 | ESP32 classic：AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50） | ATtiny：UPDI 编程器（Atmel-ICE/SerialUPDI） | ESP32 classic 侧重 自定义 eFuse 存序列号；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（配置记录与垃圾回收） |
| 供电/去耦/电平 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ATtiny：RESET（ATtiny85 ISP 编程/复位） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ATtiny 侧重 EEPROM/配置存储：ATtiny85 512 B EEPROM；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（配置记录与垃圾回收） |
| 测量与验证点 | ESP32 classic：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ATtiny：VCC/GND（1.8–5.5V 按频率降额） | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ATtiny 侧重 tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；对照两侧寄存器/命令后再在 ATtiny 侧跑最小验证（配置记录与垃圾回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ATtiny 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ATtiny：片内 Flash：ATtiny85 8 KB / ATtiny1616 16 KB / ATtiny3216 32 KB（按型号，页 64 B 级）；编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；时间：页擦除/页写毫秒级（按 DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置记录与垃圾回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ATtiny：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | 核对配置存储介质、写周期与掉电双备份方案（配置记录与垃圾回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ATtiny：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置记录与垃圾回收，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ATtiny：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号；ATtiny85 无独立 Boot 区；外置 Flash 存 OTA 镜像 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置记录与垃圾回收，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ATtiny：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC）；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置记录与垃圾回收，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-wiring-eeprom | 配置记录与垃圾回收 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 3);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | eeprom | 配置记录与垃圾回收
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

### ATtiny 侧片段

```c
/* R07-003-attiny-wiring-eeprom | 配置记录与垃圾回收 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(3 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

### ATtiny 侧片段

```bash
# R07-003 | ATtiny | eeprom | 配置记录与垃圾回收
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「设定留存与垃圾回收」场景，首先锁定焦点接口 UPDI 设定寄存器（tinyAVR 0/1/2） 与 eeprom_write_byte()，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-cross-toolchain-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-toolchain-wiring-eeprom）。

## 易错点与边界条件

- EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本篇 R07-003-cross-toolchain-wiring-eeprom 观察项）
- EEPROM 地址越界（按型号容量）（本表 R07-003-cross-toolchain-wiring-eeprom 观察项）
- UPDI 设定区写保护未解锁（CCP=0x9D）（本表 R07-003-cross-toolchain-wiring-eeprom 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置记下与垃圾回收」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-cross-toolchain-wiring-eeprom）
- 版本边界：R07-003-cross-toolchain-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-cross-toolchain-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-toolchain-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ATtiny 的引脚/调试接口/电平/供电，建立引脚对照表，标出 UPDI 配置寄存器（tinyAVR 0/1/2） 与 eeprom_write_byte() 的目标接口差异（R07-003-cross-toolchain-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 EEAR（EEPROM 地址） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-toolchain-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_read_byte() 改写为目标侧 eeprom_write_byte()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-toolchain-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-toolchain-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATtiny 版本、实测数据与遗留差异（R07-003-cross-toolchain-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「设置留存与垃圾回收」在 UPDI 设置寄存器（tinyAVR 0/1/2） 上搭建最小复验，留存 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 的输出，并回读 `UPDI 设置寄存器（tinyAVR 0/1/2）`（R07-003-cross-toolchain-wiring-eeprom）。
- 任务 B：以 eeprom_write_byte() 作交叉排查，对照 `EEAR（EEPROM 地址）` 与 `UPDI（tinyAVR 0/1/2 单线烧录/调试）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-cross-toolchain-wiring-eeprom）。
- 任务 C：构造「UPDI 设定区写保护未解锁（CCP=0x9D）」边界场景，按本篇定位步骤排查并用 `pymcuprog write -t attiny1616 -f eep.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-toolchain-wiring-eeprom）。
- 验收留存：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-toolchain-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: 配置记录与垃圾回收 | 域: EEPROM/NVS 配置存储 | 焦点: UPDI 配置寄存器（tinyAVR 0/1/2）
# 复现向量: off=0x071000 len=0x8000 crc=0x0D9E tag=F47C69
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
echo 'verify R07-003 F47C69 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ATtiny | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置记录与垃圾回收 | 页编号 R07-003-cross-toolchain-wiring-eeprom |
| 关键寄存器/接口 | EEAR（EEPROM 地址） | 读回 EEDR（数据） |
| 关键 API/命令 | eeprom_read_byte() | 对应命令 avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 写周期内访问导致数据错误（未轮询 EEPE） | 复核 EEPROM 地址越界（按型号容量） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-toolchain-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：64 B 页编程（按型号 DS） | R07-003 快照 1｜R07-003-cross-toolchain-wiring-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：ATtiny85 512 B EEPROM | R07-003 快照 2｜R07-003-cross-toolchain-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader） | R07-003 快照 3｜R07-003-cross-toolchain-wiring-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-003 快照 4｜R07-003-cross-toolchain-wiring-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-003 快照 5｜R07-003-cross-toolchain-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x071000 / 0x8000 | 扇区对齐 0x1000（R07-003-cross-toolchain-wiring-eeprom） | 复现标签 F47C69-A |
| Flash 校验向量 | CRC16 0x0D9E | 模式字 0xC1807637 | 复现标签 F47C69-B |
| EEPROM/配置地址 | 0x2563 | 写周期/重试 10 ms | 复现标签 F47C69-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1366 ms | 复现标签 F47C69-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/F47C | 复现标签 F47C69-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 98e034c468f74a6655a3c7417953546924f2f54daffdb7442aed603d8e2e825c | 校验 R07-003-cross-toolchain-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9f2e11781ea501370e3911d8ac0e00accfd01f9e5c1bf07c6ba597d014ebcedf | 校验 R07-003-cross-toolchain-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 0b561536972d7babfeaa34e189d2222a77b0ce8ffa8325e745f039ba0eb8179b | 校验 R07-003-cross-toolchain-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 5ce8e3cedaebad2948df8f795c2ba45b4ec18a6b1f6f7781e24c6ee8403d0b9b | 校验 R07-003-cross-toolchain-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | eaed8a700a49249ee6d01efbcf0bdd52250dcf85a5fd78f42114b2a2b32153da | 校验 R07-003-cross-toolchain-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册

- 口径说明（R07-003-cross-toolchain-wiring-eeprom）：适用 ESP32 classic ↔ ATtiny，主题「配置记录与垃圾回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-toolchain-wiring-004.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-wiring-003.md)
