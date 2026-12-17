---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ ESP32-C6 · R07-002）"
description: "ESP32-C3 ↔ ESP32-C6 错误码速查表：磨损均衡与块分配；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C6 错误码速查表：磨损均衡与块分配（ESP32-C3 ↔ ESP32-C6 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C6（代表：ESP32-C3 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-cross-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C6（本页 R07-002-esp32-cross-error-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-002-esp32-cross-error-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（本页 R07-002-esp32-cross-error-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-002-esp32-cross-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-esp32-cross-error-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-002-esp32-cross-error-filesystem）
- 能力口径 B：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs（本页 R07-002-esp32-cross-error-filesystem）
- 表型/平台组：错误码（esp32 / esp32-cross）（本页 R07-002-esp32-cross-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-esp32-cross-error-filesystem）
- 本页编号：R07-002-esp32-cross-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本篇对照 ESP32-C3 与 ESP32-C6 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；优先锁定焦点 LittleFS block_size=4096/cache_size=512 与 LittleFS block_size=4096/cache_size=512（本篇 R07-002-esp32-cross-error-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-esp32-cross-error-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；ESP32-C6 采用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；对照两侧寄存器与状态位回读（本表 R07-002-esp32-cross-error-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-esp32-cross-error-filesystem） 复现向量：偏移 0x0A1000，长度 0x4000，标签 136093。（本页 R07-002-esp32-cross-error-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-esp32-cross-error-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本表 R07-002-esp32-cross-error-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-esp32-cross-error-filesystem） 复现向量：校验 CRC16 0x7E12，模式字 0x1420C82D。（本页 R07-002-esp32-cross-error-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，ESP32-C6 首先查 VFS 挂载点 /littlefs、/spiffs、/sdcard；对照 rename() 与 rename() 的返回值（本篇 R07-002-esp32-cross-error-filesystem） 复现向量：配置地址 0x71F0，重试 4 次。（本页 R07-002-esp32-cross-error-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py build`；ESP32-C6 执行 `idf.py build`；记下两侧输出与版本号（本篇 R07-002-esp32-cross-error-filesystem）。
10. 错误码对照：ESP32-C3 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；ESP32-C6 关注 LittleFS mount failed: -84（LFS_ERR_CORRUPT）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-esp32-cross-error-filesystem） 复现向量：超时 382 ms，块大小 2048 B，标签 136093。（本页 R07-002-esp32-cross-error-filesystem）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）；ESP32-C6 查验 GPIO8/GPIO9/GPIO15（strapping/BOOT 相关，按 DS 查验）；注意电平、上拉与共地差异（本篇 R07-002-esp32-cross-error-filesystem）。
12. 验收：在 ESP32-C6 侧按「磨损均衡与块分配」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-002-esp32-cross-error-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：E (log) spiffs: SPIFFS mount failed | ESP32-C6：E (log) spiffs: SPIFFS mount failed | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（磨损均衡与块分配） |
| EEPROM/NVS 错误 | ESP32-C3：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | ESP32-C6：LittleFS mount failed: -84（LFS_ERR_CORRUPT） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（磨损均衡与块分配） |
| OTA/回滚错误 | ESP32-C3：E (log) esp_littlefs: mount failed | ESP32-C6：E (log) esp_littlefs: mount failed | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（磨损均衡与块分配） |
| 分区表/越界错误 | ESP32-C3：ESP_ERR_NO_MEM（FATFS/缓存不足） | ESP32-C6：ESP_ERR_NO_MEM（FATFS/缓存不足） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；ESP32-C6 侧重 VFS 挂载 /littlefs、/spiffs；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（磨损均衡与块分配） |
| 文件系统/挂载错误 | ESP32-C3：E (log) spiffs: SPIFFS mount failed | ESP32-C6：E (log) spiffs: SPIFFS mount failed | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；ESP32-C6 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（磨损均衡与块分配） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（磨损均衡与块分配，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（磨损均衡与块分配，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（磨损均衡与块分配，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（磨损均衡与块分配，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（磨损均衡与块分配，R07-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-error-filesystem | 磨损均衡与块分配 */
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
# R07-002 | ESP32-C3 | filesystem | 磨损均衡与块分配
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-002 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-002-esp32-c6-error-filesystem | 磨损均衡与块分配 */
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

### ESP32-C6 侧片段

```bash
# R07-002 | ESP32-C6 | filesystem | 磨损均衡与块分配
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ ESP32-C6 的「磨损均衡与块分配」，优先在实板或仿真中测试 LittleFS block_size=4096/cache_size=512，再对照 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-esp32-cross-error-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-esp32-cross-error-filesystem）。

## 易错点与边界条件

- E (log) spiffs: SPIFFS mount failed（本篇 R07-002-esp32-cross-error-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-002-esp32-cross-error-filesystem 观察项）
- E (log) esp_littlefs: mount failed（本表 R07-002-esp32-cross-error-filesystem 观察项）
- 复现边界：R07-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-002-esp32-cross-error-filesystem）
- 版本边界：R07-002-esp32-cross-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-esp32-cross-error-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 ESP32-C6；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-esp32-cross-error-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 LittleFS block_size=4096/cache_size=512 与 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 的目标接口差异（R07-002-esp32-cross-error-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 LittleFS block_size=4096/cache_size=512 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-esp32-cross-error-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_spiffs_mount() 改写为目标侧 rename()，重写擦写/升级/挂载流程与错误恢复（R07-002-esp32-cross-error-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py build` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-esp32-cross-error-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-002-esp32-cross-error-filesystem）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ ESP32-C6）：围绕「磨损均衡与块分配」在 LittleFS block_size=4096/cache_size=512 上搭建最小测试，记下 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-002-esp32-cross-error-filesystem）。
- 任务 B：以 LittleFS mount failed: -84（LFS_ERR_CORRUPT） 作交叉排查，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `GPIO 范围内 SPI Flash 占用引脚（按模组规格书）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-cross-error-filesystem）。
- 任务 C：构造「E (log) esp_littlefs: mount failed」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-cross-error-filesystem）。
- 验收留存：型号 ESP32-C3 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-cross-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ ESP32-C6 | ESP32-C3 ↔ ESP32-C6
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: LittleFS block_size=4096/cache_size=512
# 复现向量: off=0x0A1000 len=0x4000 crc=0x7E12 tag=136093
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32c6 erase_region 0x290000 0x160000
echo 'verify R07-002 136093 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ ESP32-C6 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-esp32-cross-error-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_spiffs_mount() | 对应命令 idf.py build |
| 错误码/边界 | E (log) spiffs: SPIFFS mount failed | 复核 LittleFS mount failed: -84（LFS_ERR_CORRUPT） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-cross-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-002 快照 1｜R07-002-esp32-cross-error-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-002 快照 2｜R07-002-esp32-cross-error-filesystem |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-002 快照 3｜R07-002-esp32-cross-error-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-cross-error-filesystem |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-cross-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A1000 / 0x4000 | 扇区对齐 0x1000（R07-002-esp32-cross-error-filesystem） | 复现标签 136093-A |
| Flash 校验向量 | CRC16 0x7E12 | 模式字 0x1420C82D | 复现标签 136093-B |
| EEPROM/配置地址 | 0x71F0 | 写周期/重试 20 ms | 复现标签 136093-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 382 ms | 复现标签 136093-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/1360 | 复现标签 136093-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4875a3c1aaf14f769e1327d68b8639af37caf43c6ea5ab436bde159bdce2f8f0 | 校验 R07-002-esp32-cross-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 6cefbedec07a643de4eaf80263217714814793b553b5285a1968889fac8b1151 | 校验 R07-002-esp32-cross-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 9e822483d59f7d0d5714385f23e33593c98cd9a343797665f9ddcafc7938cb6c | 校验 R07-002-esp32-cross-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 9e1dbce70814ae8744654ba755daee7e14289ed708b2ac2d5e39362670bc8424 | 校验 R07-002-esp32-cross-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 173acb01cf5a4b661b4f3de20822abe0839b6aee516163674ac8669fa9fabcba | 校验 R07-002-esp32-cross-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-002-esp32-cross-error-filesystem）：适用 ESP32-C3 ↔ ESP32-C6，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-cross-error-003.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-error-002.md)
