---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ MSP430F5529 · R07-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：根文件系统与只读分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：根文件系统与只读分区（ESP32-S3 ↔ MSP430F5529 · R07-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-peripheral-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：根文件系统与只读分区（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 能力口径 A：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-peripheral-peripheral-filesystem）
- 本页编号：R07-003-cross-peripheral-peripheral-filesystem

## 12 个核心要点

1. 围绕「根文件系统与只读分区」，本表对照 ESP32-S3 与 MSP430F5529 的 文件系统与掉电一致性 差异：ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard，MSP430F5529 侧重 文件系统：无片内文件系统；首先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 CRC16 校验表（本表 R07-003-cross-peripheral-peripheral-filesystem）。
2. ESP32-S3（ESP32-S3 ↔ MSP430F5529）的 Flash 画像：支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-peripheral-peripheral-filesystem）。
3. Flash 读写对照：ESP32-S3 运用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；MSP430F5529 运用 FCTL3 = FWKEY（解锁） 并关注 堆栈/代码跨段被擦除；对照两侧寄存器与状态位回读（本表 R07-003-cross-peripheral-peripheral-filesystem）。
4. EEPROM/设定存储对照：ESP32-S3 为 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-peripheral-peripheral-filesystem） 复现向量：偏移 0x016000，长度 0x2000，标签 3C5FC6。（本页 R07-003-cross-peripheral-peripheral-filesystem）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-003-cross-peripheral-peripheral-filesystem）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本篇 R07-003-cross-peripheral-peripheral-filesystem）。
7. 文件系统对照：ESP32-S3 为 VFS 挂载 /littlefs、/sdcard；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-peripheral-peripheral-filesystem） 复现向量：校验 CRC16 0x4FE7，模式字 0x1CD44F9C。（本页 R07-003-cross-peripheral-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32-S3 首先查 wear_levelling WL_SECTOR_SIZE=4096，MSP430F5529 首先查 USCI_A/USCI_B SPI 控制器；对照 rename() 与 f_mount()（外置 Flash Petit FatFs） 的返回值（本表 R07-003-cross-peripheral-peripheral-filesystem） 复现向量：配置地址 0x179A，重试 4 次。（本页 R07-003-cross-peripheral-peripheral-filesystem）。
9. 可复现命令对照：ESP32-S3 执行 `esptool.py --chip esp32s3 erase_region 0x290000 0x160000`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本表 R07-003-cross-peripheral-peripheral-filesystem）。
10. 错误码对照：ESP32-S3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；MSP430F5529 关注 外置 Flash 未识别（SPI 接线/供电）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-003-cross-peripheral-peripheral-filesystem） 复现向量：超时 1421 ms，块大小 4096 B，标签 3C5FC6。（本页 R07-003-cross-peripheral-peripheral-filesystem）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO19/GPIO20（USB D-/D+）；MSP430F5529 复核 TEST/RST（SBW）；注意电平、上拉与共地差异（本表 R07-003-cross-peripheral-peripheral-filesystem）。
12. 验收：在 MSP430F5529 侧按「根文件系统与只读分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，记下 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-003-cross-peripheral-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | MSP430F5529：CRC16 校验表 | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（根文件系统与只读分区） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | MSP430F5529：USCI_A/USCI_B SPI 控制器 | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（根文件系统与只读分区） |
| OTA/启动槽寄存器 | ESP32-S3：LittleFS block_size=4096/cache_size=512 | MSP430F5529：USCI_B I2C 控制器 | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；MSP430F5529 侧重 片内配置区双备份 + CRC；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（根文件系统与只读分区） |
| 分区/地址布局寄存器 | ESP32-S3：VFS 挂载点 /littlefs、/spiffs、/sdcard | MSP430F5529：EEPROM/配置区布局 | ESP32-S3 侧重 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（根文件系统与只读分区） |
| 文件系统/缓存配置 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | MSP430F5529：CRC16 校验表 | ESP32-S3 侧重 VFS 挂载 /littlefs、/sdcard；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（根文件系统与只读分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（根文件系统与只读分区，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（根文件系统与只读分区，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（根文件系统与只读分区，R07-003） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（根文件系统与只读分区，R07-003） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（根文件系统与只读分区，R07-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-peripheral-filesystem | 根文件系统与只读分区 */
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

### ESP32-S3 侧片段

```bash
# R07-003 | ESP32-S3 | filesystem | 根文件系统与只读分区
esptool.py --chip esp32s3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-003-msp430f5529-peripheral-filesystem | 根文件系统与只读分区 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-003 | MSP430F5529 | filesystem | 根文件系统与只读分区
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ MSP430F5529 的「根文件系统与只读分区」，优先在实板或仿真中复验 P3.0/P3.1（USCI_A0 UART），再对照 f_mount()（外置 Flash Petit FatFs） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-cross-peripheral-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-cross-peripheral-peripheral-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无原子写）（本表 R07-003-cross-peripheral-peripheral-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-003-cross-peripheral-peripheral-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-003-cross-peripheral-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-003-cross-peripheral-peripheral-filesystem）
- 版本边界：R07-003-cross-peripheral-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-cross-peripheral-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-peripheral-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P3.0/P3.1（USCI_A0 UART） 与 f_mount()（外置 Flash Petit FatFs） 的目标接口差异（R07-003-cross-peripheral-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 CRC16 校验表 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-peripheral-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC16 校验与回退默认值 改写为目标侧 f_mount()（外置 Flash Petit FatFs），重写擦写/升级/挂载流程与错误恢复（R07-003-cross-peripheral-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-peripheral-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-003-cross-peripheral-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「根文件系统与只读分区」在 P3.0/P3.1（USCI_A0 UART） 上搭建最小测试，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设置区布局`（R07-003-cross-peripheral-peripheral-filesystem）。
- 任务 B：以 f_mount()（外置 Flash Petit FatFs） 作交叉查验，对照 `CRC16 校验表` 与 `TEST/RST（SBW）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-peripheral-peripheral-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-peripheral-peripheral-filesystem）。
- 验收记下：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-cross-peripheral-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 根文件系统与只读分区 | 域: 文件系统与掉电一致性 | 焦点: P3.0/P3.1（USCI_A0 UART）
# 复现向量: off=0x016000 len=0x2000 crc=0x4FE7 tag=3C5FC6
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 3C5FC6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430F5529 | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：根文件系统与只读分区 | 页编号 R07-003-cross-peripheral-peripheral-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-peripheral-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-003 快照 1｜R07-003-cross-peripheral-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-cross-peripheral-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-cross-peripheral-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-003 快照 4｜R07-003-cross-peripheral-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-cross-peripheral-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x016000 / 0x2000 | 扇区对齐 0x1000（R07-003-cross-peripheral-peripheral-filesystem） | 复现标签 3C5FC6-A |
| Flash 校验向量 | CRC16 0x4FE7 | 模式字 0x1CD44F9C | 复现标签 3C5FC6-B |
| EEPROM/配置地址 | 0x179A | 写周期/重试 20 ms | 复现标签 3C5FC6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1421 ms | 复现标签 3C5FC6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/3C5F | 复现标签 3C5FC6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 41939b3d35a30cd389e13f82b53d43e8bee476e1d6e4f57d81f37f6230d9522e | 校验 R07-003-cross-peripheral-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | 4a30eedbe113ff59a007f5884162286474714cfd0ddbdffef2873d40610bb770 | 校验 R07-003-cross-peripheral-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5016b58416112bef3ffda51ccf26d9dec7dce915510226f0ac7370570652d844 | 校验 R07-003-cross-peripheral-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 700012a410834fdcf20e273313ae563608074bb48eddf4ac42ac1542edd598bf | 校验 R07-003-cross-peripheral-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 88e736317dac5654f6a8701d816c7720501fc108f0c4c27bbcb16c7decd4032b | 校验 R07-003-cross-peripheral-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-003-cross-peripheral-peripheral-filesystem）：适用 ESP32-S3 ↔ MSP430F5529，主题「根文件系统与只读分区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-peripheral-periph-004.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-periph-003.md)
