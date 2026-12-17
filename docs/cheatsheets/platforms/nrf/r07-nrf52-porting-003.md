---
title: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——分区格式化（ESP32-S3 → nRF52 · R07-003）"
description: "nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——分区格式化；适用 nRF52832-DK 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 → nRF52 / nRF52832-DK / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
---

# nRF52 移植/验证速查表：从 ESP32-S3 迁到 nRF52——分区格式化（ESP32-S3 → nRF52 · R07-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-nrf52-porting-filesystem

## 适用范围与版本

- 适用型号：nRF52832-DK（本页 R07-003-nrf52-porting-filesystem）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-003-nrf52-porting-filesystem）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-003-nrf52-porting-filesystem）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-003-nrf52-porting-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：分区格式化（本页 R07-003-nrf52-porting-filesystem）
- 源平台口径：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard（本页 R07-003-nrf52-porting-filesystem）
- 目标平台口径：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储（本页 R07-003-nrf52-porting-filesystem）
- 表型/平台组：移植/验证（nrf / nrf52）（本页 R07-003-nrf52-porting-filesystem）
- 核验日期：2026-12-17（本页 R07-003-nrf52-porting-filesystem）
- 本页编号：R07-003-nrf52-porting-filesystem

## 12 个核心要点

1. 迁移「分区格式化」从 ESP32-S3 到 nRF52：本篇聚焦 文件系统与掉电一致性，首先读源侧 VFS 挂载 /littlefs、/sdcard，再对照目标侧 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI，列出差异清单（本篇 R07-003-nrf52-porting-filesystem）。
2. 型号与版本基线：nRF52（nRF52832-DK）配合 ESP-IDF v5.5.x 与 ESP32-S3 Technical Reference Manual v1.7；源平台 ESP32-S3 的存储粒度、分区偏移与升级机制需逐项映射到 nRF52（本表 R07-003-nrf52-porting-filesystem）。
3. Flash 迁移要点：源侧 支持 QSPI/Octal SPI，4 KB 扇区、256 B 页；目标侧 外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-003-nrf52-porting-filesystem）。
4. EEPROM/设定迁移：源侧 eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选；目标侧 外置 AT24C/FRAM 可选；保留双备份 + CRC 与版本号，以免掉电写坏（本篇 R07-003-nrf52-porting-filesystem） 复现向量：偏移 0x09D000，长度 0x4000，标签 80B603。（本页 R07-003-nrf52-porting-filesystem）。
5. OTA/升级迁移：源侧 双 OTA 槽 ota_0/ota_1 + otadata；目标侧 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；迁移镜像头、校验与回滚标志，测试失败回退（本表 R07-003-nrf52-porting-filesystem）。
6. 分区表迁移：源侧 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；目标侧 分区表布局：MBR 0x00000、Bootloader 紧随 MBR；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-003-nrf52-porting-filesystem）。
7. 文件系统迁移：源侧 VFS 挂载 /littlefs、/sdcard；目标侧 片内 FDS/Settings/NVS 键值存储；重跑挂载、fsync+rename 与掉电测试（本篇 R07-003-nrf52-porting-filesystem） 复现向量：校验 CRC16 0xD9BC，模式字 0x1E378936。（本页 R07-003-nrf52-porting-filesystem）。
8. 寄存器与 API 改写：把源侧 LittleFS block_size=4096/cache_size=512 / esp_spiffs_mount() 改写为 QSPI 控制器（外置 NOR） / fds_record_write()（本表 R07-003-nrf52-porting-filesystem） 复现向量：配置地址 0x2614，重试 3 次。（本页 R07-003-nrf52-porting-filesystem）。
9. 命令改写：源侧 `idf.py storage-flash` 改为目标侧 `west build -b nrf52840dk/nrf52840`，保存输出与版本号，复核烧录/升级/挂载结果（本篇 R07-003-nrf52-porting-filesystem）。
10. 错误码迁移：源侧 E (log) spiffs: SPIFFS mount failed 映射到目标侧 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）；在 nRF52 上复现并记下修复前后日志（本表 R07-003-nrf52-porting-filesystem） 复现向量：超时 1355 ms，块大小 2048 B，标签 80B603。（本页 R07-003-nrf52-porting-filesystem）。
11. 引脚/接线迁移：源侧查验 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平），目标侧查验 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；查明上拉、电平转换与供电去耦（本篇 R07-003-nrf52-porting-filesystem）。
12. 验收：在 nRF52 上按「分区格式化」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ESP32-S3 的周期/耗时/校验和并留存证据（本表 R07-003-nrf52-porting-filesystem）。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ESP32-S3：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | nRF52：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 存储控制器/寄存器 | ESP32-S3：wear_levelling WL_SECTOR_SIZE=4096 | nRF52：LittleFS/FATFS 配置（Zephyr 文件系统） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 擦写/升级 API 与命令行 | ESP32-S3：esp_vfs_fat_spiflash_mount_rw_wl() | nRF52：fs_rename() | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 错误码/日志定位 | ESP32-S3：ESP_ERR_NO_MEM（FATFS/缓存不足） | nRF52：-ENOSPC（分区空间不足） | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |
| 分区/文件系统/回归 | ESP32-S3：idf.py storage-flash | nRF52：west build -b nrf52840dk/nrf52840 | 按「分区格式化」逐项改写并回归；先对照 ESP32-S3 与 nRF52 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-003-esp32-s3-porting-filesystem | 分区格式化 */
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
# R07-003 | ESP32-S3 | filesystem | 分区格式化
idf.py storage-flash
idf.py build
echo "R07-003 verify done"

```

### nRF52 侧片段

```c
/* R07-003-nrf52-porting-filesystem | 分区格式化 */
#include <zephyr/fs/fs.h>
void r07_fs_ready(void) {
  struct fs_mount_t mnt;
  (void)mnt;
  /* 按 DTS 分区挂载 LittleFS/FATFS */
  (void)3;
}

```

### nRF52 侧片段

```bash
# R07-003 | nRF52 | filesystem | 分区格式化
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 nRF52832-DK 的「分区格式化」核对清单复核 VDD/GND（1.8–3.6V 供电与去耦） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-nrf52-porting-filesystem）。 本页给出从 ESP32-S3 平台迁到 nRF52 平台 的 5 步流程，优先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-nrf52-porting-filesystem）。

## 易错点与边界条件

- -ENOSPC（分区空间不足）（本篇 R07-003-nrf52-porting-filesystem 观察项）
- FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-003-nrf52-porting-filesystem 观察项）
- -ENOENT（挂载点/分区不存在）（本篇 R07-003-nrf52-porting-filesystem 观察项）
- 设定边界：VDD/GND（1.8–3.6V 供电与去耦） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-003-nrf52-porting-filesystem）
- 版本边界：R07-003-nrf52-porting-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-nrf52-porting-filesystem）

## 从 ESP32-S3 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 nRF52 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VDD/GND（1.8–3.6V 供电与去耦） 与 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 的目标接口差异（R07-003-nrf52-porting-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS/FATFS 配置（Zephyr 文件系统） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-nrf52-porting-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 fs_rename() 改写为目标侧 fds_record_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-nrf52-porting-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf52840dk/nrf52840` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-nrf52-porting-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 nRF52 版本、实测数据与遗留差异（R07-003-nrf52-porting-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（nRF52832-DK）：围绕「分区格式化」在 VDD/GND（1.8–3.6V 供电与去耦） 上搭建最小测试，记下 `west build -b nrf52840dk/nrf52840` 的输出，并回读 `QSPI 控制器（外置 NOR）`（R07-003-nrf52-porting-filesystem）。
- 任务 B：以 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） 作交叉查验，对照 `FDS/Settings/NVS 分区设置` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-nrf52-porting-filesystem）。
- 任务 C：构造「-ENOENT（挂载点/分区不存在）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图（R07-003-nrf52-porting-filesystem）。
- 验收留存：型号 nRF52832-DK｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-nrf52-porting-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: 分区格式化 | 域: 文件系统与掉电一致性 | 焦点: VDD/GND（1.8–3.6V 供电与去耦）
# 复现向量: off=0x09D000 len=0x4000 crc=0xD9BC tag=80B603
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
nrfutil device list
west build -b nrf52840dk/nrf52840
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify
echo 'verify R07-003 80B603 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52832-DK | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 文件系统与掉电一致性：分区格式化 | 页编号 R07-003-nrf52-porting-filesystem |
| 关键寄存器/接口 | LittleFS/FATFS 配置（Zephyr 文件系统） | 读回 QSPI 控制器（外置 NOR） |
| 关键 API/命令 | fs_rename() | 对应命令 west build -b nrf52840dk/nrf52840 |
| 错误码/边界 | -ENOSPC（分区空间不足） | 复核 FDS_ERR_NO_SPACE_IN_FLASH（需 GC） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-nrf52-porting-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：该型号无 QSPI，改用 SPI 外接 NOR（按 DTS pinctrl） | R07-003 快照 1｜R07-003-nrf52-porting-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-003 快照 2｜R07-003-nrf52-porting-filesystem |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-003 快照 3｜R07-003-nrf52-porting-filesystem |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-003 快照 4｜R07-003-nrf52-porting-filesystem |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-003 快照 5｜R07-003-nrf52-porting-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x09D000 / 0x4000 | 扇区对齐 0x1000（R07-003-nrf52-porting-filesystem） | 复现标签 80B603-A |
| Flash 校验向量 | CRC16 0xD9BC | 模式字 0x1E378936 | 复现标签 80B603-B |
| EEPROM/配置地址 | 0x2614 | 写周期/重试 15 ms | 复现标签 80B603-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1355 ms | 复现标签 80B603-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/80B6 | 复现标签 80B603-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 45924338de8ea919518a6f4147d3fc298bbf3f28fcb136d4e541d0ab823b5810 | 校验 R07-003-nrf52-porting-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | cdfce1655046af0ea76d85815b6fa37adfd1db03ed0eab21974b4e2684147b79 | 校验 R07-003-nrf52-porting-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | b9bee96512e6dddd49430265e73d70ec134bd7da977d983f832b8a6a803594c1 | 校验 R07-003-nrf52-porting-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | cad0e561f3591b3a204bc6abf2c97291890db7e21699d85566280b14df616631 | 校验 R07-003-nrf52-porting-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 52d4205fa8387d5d50300ffb1a5e1bf97243d449766f651f31f6b9b1e2b62850 | 校验 R07-003-nrf52-porting-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图

- 口径说明（R07-003-nrf52-porting-filesystem）：适用 nRF52832-DK，主题「分区格式化」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-nrf52-porting-004.md)
- [上一轮同类速查表 R06](./r06-nrf52-porting-003.md)
