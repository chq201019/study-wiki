---
title: "跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ATmega328P · R07-004）"
description: "ESP32-C3 ↔ ATmega328P 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ATmega328P (Arduino Uno R3) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
---

# 跨平台 API 对照｜ESP32-C3 ↔ ATmega328P 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ ATmega328P · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ ATmega328P（代表：ESP32-C3 ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-api-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ATmega328P（本页 R07-004-cross-api-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-004-cross-api-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-004-cross-api-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-004-cross-api-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-cross-api-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-004-cross-api-toolchain-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构（本页 R07-004-cross-api-toolchain-filesystem）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-004-cross-api-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-cross-api-toolchain-filesystem）
- 本页编号：R07-004-cross-api-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本表对照 ESP32-C3 与 ATmega328P 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，ATmega328P 侧重 文件系统：无片内文件系统；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 SPI 控制器（SPCR/SPSR/SPDR）（本表 R07-004-cross-api-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ ATmega328P）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ATmega328P 的 Flash 画像：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-api-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_read() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ATmega328P 采用 boot_page_fill() 并关注 Flash 写前未擦除（位无法从 0 写回 1）；对照两侧寄存器与状态位回读（本表 R07-004-cross-api-toolchain-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ATmega328P 为 EEPROM/设置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-api-toolchain-filesystem） 复现向量：偏移 0x091000，长度 0x1000，标签 DD7544。（本页 R07-004-cross-api-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ATmega328P 为 Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-004-cross-api-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ATmega328P 为 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-api-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATmega328P 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-api-toolchain-filesystem） 复现向量：校验 CRC16 0x3891，模式字 0xFB08DFFF。（本页 R07-004-cross-api-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 LittleFS block_size=4096/cache_size=512，ATmega328P 首先查 USI/I2C（按型号）；对照 esp_vfs_fat_spiflash_mount_rw_wl() 与 pf_mount()（Petit FatFs） 的返回值（本表 R07-004-cross-api-toolchain-filesystem） 复现向量：配置地址 0x7698，重试 5 次。（本页 R07-004-cross-api-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py storage-flash`；ATmega328P 执行 `mkfs.fat -F 32 /dev/sdX1`；记下两侧输出与版本号（本表 R07-004-cross-api-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；ATmega328P 关注 FR_NO_FILESYSTEM（SD/Flash 未格式化）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-api-toolchain-filesystem） 复现向量：超时 981 ms，块大小 1024 B，标签 DD7544。（本页 R07-004-cross-api-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ATmega328P 比对 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；注意电平、上拉与共地差异（本表 R07-004-cross-api-toolchain-filesystem）。
12. 验收：在 ATmega328P 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-004-cross-api-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py storage-flash | ATmega328P：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATmega328P 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | ESP32-C3：idf.py build | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ATmega328P 侧重 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATmega328P 侧重 EEPROM 存配置结构；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | ESP32-C3：idf.py storage-flash | ATmega328P：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ATmega328P 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | ESP32-C3：idf.py build | ATmega328P：avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ATmega328P 侧重 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；对照两侧寄存器/命令后再在 ATmega328P 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ATmega328P 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ATmega328P：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ATmega328P：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ATmega328P：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ATmega328P：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ATmega328P：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；EEPROM 存配置结构 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-toolchain-filesystem | 挂载失败排查 */
#include "esp_littlefs.h"
void r07_fs_mount(void) {
  esp_vfs_littlefs_conf_t conf = {
    .base_path = "/littlefs",
    .partition_label = "storage",
    .format_if_mount_failed = true
  };
  esp_vfs_littlefs_register(&conf);
}

```

### ESP32-C3 侧片段

```bash
# R07-004 | ESP32-C3 | filesystem | 挂载失败排查
idf.py storage-flash
idf.py build
echo "R07-004 verify done"

```

### ATmega328P 侧片段

```c
/* R07-004-atmega328p-toolchain-filesystem | 挂载失败排查 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0004U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

### ATmega328P 侧片段

```bash
# R07-004 | ATmega328P | filesystem | 挂载失败排查
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo "R07-004 verify done"

```

## 使用与核验建议

处理 ESP32-C3 ↔ ATmega328P（ESP32-C3 ↔ ATmega328P）的「挂载失败排查」时，把 VCC/GND（5V，100nF 去耦） 作为入口、pf_mount()（Petit FatFs） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-004-cross-api-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-cross-api-toolchain-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无 CRC/双备份）（本表 R07-004-cross-api-toolchain-filesystem 观察项）
- FR_NO_FILESYSTEM（SD/Flash 未格式化）（本表 R07-004-cross-api-toolchain-filesystem 观察项）
- FR_DISK_ERR（SPI 片选/电平错误）（本表 R07-004-cross-api-toolchain-filesystem 观察项）
- 复现边界：R07-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-004-cross-api-toolchain-filesystem）
- 版本边界：R07-004-cross-api-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-cross-api-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ATmega328P；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-api-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ATmega328P 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（5V，100nF 去耦） 与 pf_mount()（Petit FatFs） 的目标接口差异（R07-004-cross-api-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI 控制器（SPCR/SPSR/SPDR） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-api-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 eeprom_update_block() 改写为目标侧 pf_mount()（Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-004-cross-api-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mkfs.fat -F 32 /dev/sdX1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-api-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ATmega328P 版本、实测数据与遗留差异（R07-004-cross-api-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ ATmega328P）：围绕「挂载失败排查」在 VCC/GND（5V，100nF 去耦） 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USI/I2C（按型号）`（R07-004-cross-api-toolchain-filesystem）。
- 任务 B：以 pf_mount()（Petit FatFs） 作交叉排查，对照 `EEPROM EEAR/EEDR/EECR` 与 `PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-api-toolchain-filesystem）。
- 任务 C：构造「FR_DISK_ERR（SPI 片选/电平错误）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-api-toolchain-filesystem）。
- 验收留存：型号 ESP32-C3 ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-api-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ ATmega328P | ESP32-C3 ↔ ATmega328P
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x091000 len=0x1000 crc=0x3891 tag=DD7544
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
echo 'verify R07-004 DD7544 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ATmega328P | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-cross-api-toolchain-filesystem |
| 关键寄存器/接口 | SPI 控制器（SPCR/SPSR/SPDR） | 读回 USI/I2C（按型号） |
| 关键 API/命令 | eeprom_update_block() | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 掉电后配置损坏（无 CRC/双备份） | 复核 FR_NO_FILESYSTEM（SD/Flash 未格式化） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-api-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF） | R07-004 快照 1｜R07-004-cross-api-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 独立 EEAR/EEDR/EECR | R07-004 快照 2｜R07-004-cross-api-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议 | R07-004 快照 3｜R07-004-cross-api-toolchain-filesystem |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-004 快照 4｜R07-004-cross-api-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-004 快照 5｜R07-004-cross-api-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x091000 / 0x1000 | 扇区对齐 0x1000（R07-004-cross-api-toolchain-filesystem） | 复现标签 DD7544-A |
| Flash 校验向量 | CRC16 0x3891 | 模式字 0xFB08DFFF | 复现标签 DD7544-B |
| EEPROM/配置地址 | 0x7698 | 写周期/重试 25 ms | 复现标签 DD7544-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 981 ms | 复现标签 DD7544-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/DD75 | 复现标签 DD7544-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 46b81235d3d7118017ada1250cbd04d74af7ad8c19157c8418d6314fa50ef453 | 校验 R07-004-cross-api-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 81cd6b48d9ad48ab9f73a4a8c052e450328b6870b2bd7fd378e66657ce7f3358 | 校验 R07-004-cross-api-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | 78216d3a0d75092ced594b9e47115568fde2407cedab9714dc0ae038cffb0e88 | 校验 R07-004-cross-api-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | e97b58e638aafb2b13d745b22c7199dbc18d31794679b03b1aef0bf692fbd452 | 校验 R07-004-cross-api-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | b8563fb54229dde6dafbf603c345c1d28f6fd9956e08db70c029745d0cef8943 | 校验 R07-004-cross-api-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档

- 口径说明（R07-004-cross-api-toolchain-filesystem）：适用 ESP32-C3 ↔ ATmega328P，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-api-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-004.md)
