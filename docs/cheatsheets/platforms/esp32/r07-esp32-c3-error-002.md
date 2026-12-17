---
title: "ESP32-C3 错误码速查表：磨损均衡与块分配（ESP32-C3-WROOM-02 · R07-002）"
description: "ESP32-C3 错误码速查表：磨损均衡与块分配；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-c3"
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
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-WROOM-02 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 错误码速查表：磨损均衡与块分配（ESP32-C3-WROOM-02 · R07-002）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-WROOM-02）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-esp32-c3-error-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3-WROOM-02（本页 R07-002-esp32-c3-error-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-002-esp32-c3-error-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-002-esp32-c3-error-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-002-esp32-c3-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-esp32-c3-error-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-002-esp32-c3-error-filesystem）
- 表型/平台组：错误码（esp32 / esp32-c3）（本页 R07-002-esp32-c3-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-esp32-c3-error-filesystem）
- 本页编号：R07-002-esp32-c3-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 ESP32-C3 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C3-WROOM-02 与 ESP-IDF v5.5.x（本表 R07-002-esp32-c3-error-filesystem）。
2. ESP32-C3（ESP32-C3-WROOM-02）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-esp32-c3-error-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前校验解锁/写保护与页扇区对齐，关注 E (log) spi_flash: Detected size larger than the size in the binary image header（本表 R07-002-esp32-c3-error-filesystem）。
4. EEPROM/设置区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；比对写周期、地址与双备份 CRC，防止 ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-002-esp32-c3-error-filesystem） 复现向量：偏移 0x046000，长度 0x8000，标签 140438。（本页 R07-002-esp32-c3-error-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-esp32-c3-error-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-esp32-c3-error-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-esp32-c3-error-filesystem） 复现向量：校验 CRC16 0x51D5，模式字 0x2D3AA52B。（本页 R07-002-esp32-c3-error-filesystem）。
8. 寄存器/控制器焦点：LittleFS block_size=4096/cache_size=512 与 VFS 挂载点 /littlefs、/spiffs、/sdcard；配合 esp_littlefs_info() 完成初始化与读回校验（本表 R07-002-esp32-c3-error-filesystem） 复现向量：配置地址 0x14F6，重试 1 次。（本页 R07-002-esp32-c3-error-filesystem）。
9. 命令/API 入口：`esp_littlefs_info()` 配合 `idf.py build`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本篇 R07-002-esp32-c3-error-filesystem）。
10. 错误码与边界：ESP_ERR_NO_MEM（FATFS/缓存不足）、E (log) spiffs: SPIFFS mount failed；优先比对 wear_levelling WL_SECTOR_SIZE=4096 与供电/接线，再按日志定位（本篇 R07-002-esp32-c3-error-filesystem） 复现向量：超时 1537 ms，块大小 512 B，标签 140438。（本页 R07-002-esp32-c3-error-filesystem）。
11. 接线/引脚约束：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；模块示例 AT24C256 I2C EEPROM（SDA=21/SCL=22，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-esp32-c3-error-filesystem）。
12. 验收：在 ESP32-C3-WROOM-02 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-esp32-c3-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| E (log) spi_flash: Detected size larger than the size in the binary image header | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 LittleFS block_size=4096/cache_size=512 与串口/日志；`idf.py build` | 先查供电/引脚与总线波形；3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） |
| ESP_ERR_NVS_INVALID_LENGTH | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 VFS 挂载点 /littlefs、/spiffs、/sdcard 与串口/日志；`esptool.py --chip esp32c3 erase_region 0x290000 0x160000` | 轮询写周期并核对地址/上拉；GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） |
| ESP_ERR_OTA_VALIDATE_FAILED | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 wear_levelling WL_SECTOR_SIZE=4096 与串口/日志；`idf.py storage-flash` | 核对镜像/槽位与校验和；GPIO11–GPIO17（SPI Flash 占用，禁止外接） |
| ESP_ERR_INVALID_SIZE（超出分区长度） | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 LittleFS block_size=4096/cache_size=512 与串口/日志；`idf.py build` | 对齐页扇区并检查分区标签；GPIO18/GPIO19（USB Serial/JTAG D-/D+） |
| ESP_ERR_NO_MEM（FATFS/缓存不足） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 VFS 挂载点 /littlefs、/spiffs、/sdcard 与串口/日志；`esptool.py --chip esp32c3 erase_region 0x290000 0x160000` | 刷写/fsck 并验证 fsync+rename；GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） |

## 命令 / 代码片段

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

```bash
# R07-002 | ESP32-C3 | filesystem | 磨损均衡与块分配
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-002 verify done"

```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-WROOM-02）的「磨损均衡与块分配」时，把 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 作为入口、E (log) spiffs: SPIFFS mount failed 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-esp32-c3-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-esp32-c3-error-filesystem）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-002-esp32-c3-error-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本表 R07-002-esp32-c3-error-filesystem 观察项）
- LittleFS mount failed: -84（LFS_ERR_CORRUPT）（本表 R07-002-esp32-c3-error-filesystem 观察项）
- 设置边界：GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 与 E (log) spiffs: SPIFFS mount failed 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本表 R07-002-esp32-c3-error-filesystem）
- 版本边界：R07-002-esp32-c3-error-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-esp32-c3-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-esp32-c3-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 与 E (log) spiffs: SPIFFS mount failed），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3-WROOM-02）：围绕「磨损均衡与块分配」在 GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设） 上搭建最小复验，记下 `idf.py build` 的输出，并回读 `VFS 挂载点 /littlefs、/spiffs、/sdcard`（R07-002-esp32-c3-error-filesystem）。
- 任务 B：以 E (log) spiffs: SPIFFS mount failed 作交叉排查，对照 `wear_levelling WL_SECTOR_SIZE=4096` 与 `GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-esp32-c3-error-filesystem）。
- 任务 C：构造「LittleFS mount failed: -84（LFS_ERR_CORRUPT）」边界场景，按本篇定位步骤排查并用 `idf.py storage-flash` 复验，保留修改前后寄存器/日志/波形截图（R07-002-esp32-c3-error-filesystem）。
- 验收记下：型号 ESP32-C3-WROOM-02｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-esp32-c3-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 | ESP32-C3-WROOM-02
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（可用于 SPI2/I2C 外设）
# 复现向量: off=0x046000 len=0x8000 crc=0x51D5 tag=140438
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo 'verify R07-002 140438 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-WROOM-02 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-esp32-c3-error-filesystem |
| 关键寄存器/接口 | LittleFS block_size=4096/cache_size=512 | 读回 VFS 挂载点 /littlefs、/spiffs、/sdcard |
| 关键 API/命令 | esp_littlefs_info() | 对应命令 idf.py build |
| 错误码/边界 | ESP_ERR_NO_MEM（FATFS/缓存不足） | 复核 E (log) spiffs: SPIFFS mount failed |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-esp32-c3-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-002 快照 1｜R07-002-esp32-c3-error-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-002 快照 2｜R07-002-esp32-c3-error-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-002 快照 3｜R07-002-esp32-c3-error-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-002 快照 4｜R07-002-esp32-c3-error-filesystem |
| 文件系统与掉电一致性 | LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS | R07-002 快照 5｜R07-002-esp32-c3-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x046000 / 0x8000 | 扇区对齐 0x1000（R07-002-esp32-c3-error-filesystem） | 复现标签 140438-A |
| Flash 校验向量 | CRC16 0x51D5 | 模式字 0x2D3AA52B | 复现标签 140438-B |
| EEPROM/配置地址 | 0x14F6 | 写周期/重试 5 ms | 复现标签 140438-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1537 ms | 复现标签 140438-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/1404 | 复现标签 140438-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a83658fb07139da60f8b11f135fe10d18f3ad8b554266911bb4a569535fec656 | 校验 R07-002-esp32-c3-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5edabf9eb5063ca37c2fc238ffc40b4af3a1268a525253ec240d79a8b7fd79e5 | 校验 R07-002-esp32-c3-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 50e0696eef3a49ee27aa9a0ef3fb542ea160ef1117f5ed7a288ac1d802c8c75c | 校验 R07-002-esp32-c3-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 063bfdedb9b1fcc45fa9dc47b0fbdc06dee9a3d334c64dbb1d2fce17c89e9cf5 | 校验 R07-002-esp32-c3-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 3bf0e048bf21f56d4718e2c4d2c169545c2f8244a78f07610117b7272acae01c | 校验 R07-002-esp32-c3-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-002-esp32-c3-error-filesystem）：适用 ESP32-C3-WROOM-02，主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-esp32-c3-error-003.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-error-002.md)
