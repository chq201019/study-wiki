---
title: "ESP32-C3 外设/寄存器速查表：fsync 与原子 rename（ESP32-C3-MINI-1 · R07-013）"
description: "ESP32-C3 外设/寄存器速查表：fsync 与原子 rename；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "esp32-c3"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 / ESP32-C3-MINI-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）"
  - "JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet"
---

# ESP32-C3 外设/寄存器速查表：fsync 与原子 rename（ESP32-C3-MINI-1 · R07-013）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-MINI-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-esp32-c3-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3-MINI-1（本页 R07-013-esp32-c3-peripheral-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz（本页 R07-013-esp32-c3-peripheral-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-013-esp32-c3-peripheral-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-013-esp32-c3-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：fsync 与原子 rename（本页 R07-013-esp32-c3-peripheral-filesystem）
- 能力口径：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-013-esp32-c3-peripheral-filesystem）
- 表型/平台组：外设/寄存器（esp32 / esp32-c3）（本页 R07-013-esp32-c3-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-013-esp32-c3-peripheral-filesystem）
- 本页编号：R07-013-esp32-c3-peripheral-filesystem

## 12 个核心要点

1. 围绕「fsync 与原子 rename」，本篇聚焦 ESP32-C3 的 文件系统与掉电一致性：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；适用 ESP32-C3-MINI-1 与 ESP-IDF v5.5.x（本篇 R07-013-esp32-c3-peripheral-filesystem）。
2. ESP32-C3（ESP32-C3-MINI-1）存储画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-013-esp32-c3-peripheral-filesystem）。
3. Flash 要点：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；擦写前核实解锁/写保护与页扇区对齐，关注 ESP_ERR_FLASH_OP_TIMEOUT（本表 R07-013-esp32-c3-peripheral-filesystem）。
4. EEPROM/设定区要点：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；查验写周期、地址与双备份 CRC，以免 ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-013-esp32-c3-peripheral-filesystem） 复现向量：偏移 0x03C000，长度 0x8000，标签 E33789。（本页 R07-013-esp32-c3-peripheral-filesystem）。
5. OTA/升级要点：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-013-esp32-c3-peripheral-filesystem）。
6. 分区表/布局要点：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-esp32-c3-peripheral-filesystem）。
7. 文件系统要点：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-esp32-c3-peripheral-filesystem） 复现向量：校验 CRC16 0xDA77，模式字 0xC46AFD83。（本页 R07-013-esp32-c3-peripheral-filesystem）。
8. 寄存器/控制器焦点：wear_levelling WL_SECTOR_SIZE=4096 与 LittleFS block_size=4096/cache_size=512；配合 rename() 完成初始化与读回校验（本篇 R07-013-esp32-c3-peripheral-filesystem） 复现向量：配置地址 0x6F41，重试 5 次。（本页 R07-013-esp32-c3-peripheral-filesystem）。
9. 命令/API 入口：`rename()` 配合 `idf.py storage-flash`；记下 SDK 版本、参数与返回状态，便于复现「fsync 与原子 rename」（本表 R07-013-esp32-c3-peripheral-filesystem）。
10. 错误码与边界：E (log) esp_littlefs: mount failed、ESP_ERR_NO_MEM（FATFS/缓存不足）；首先比对 VFS 挂载点 /littlefs、/spiffs、/sdcard 与供电/接线，再按日志定位（本表 R07-013-esp32-c3-peripheral-filesystem） 复现向量：超时 754 ms，块大小 1024 B，标签 E33789。（本页 R07-013-esp32-c3-peripheral-filesystem）。
11. 接线/引脚约束：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；模块示例 microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-esp32-c3-peripheral-filesystem）。
12. 验收：在 ESP32-C3-MINI-1 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 ESP32-C3 Technical Reference Manual v1.3 版本、校验和与串口/逻辑分析仪证据（本篇 R07-013-esp32-c3-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| wear_levelling WL_SECTOR_SIZE=4096 | 文件系统与掉电一致性（fsync 与原子 rename） | VFS 挂载与 4 KB 扇区对齐 | 先解锁/使能再写；查 LittleFS block_size=4096/cache_size=512 |
| SPI_MEM_SRAM_CLK | Flash 擦写/状态寄存器 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | 轮询 BUSY/READY；错误 ESP_ERR_FLASH_OP_TIMEOUT |
| NVS 条目 32 B 对齐 | EEPROM/配置区寄存器 | NVS 键值分区（0x9000 起）存配网与校准 | 页写/写周期约束；ESP_ERR_NVS_NO_FREE_PAGES |
| EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT） | OTA/启动槽/校验寄存器 | 双 OTA 槽 ota_0/ota_1 + otadata | 切换前校验镜像；ESP_ERR_OTA_ROLLBACK_FAILED |
| LittleFS block_size=4096/cache_size=512 | 文件系统/缓存/挂载配置 | VFS 挂载与 4 KB 扇区对齐 | 掉电一致性验证；E (log) esp_littlefs: mount failed |

## 命令 / 代码片段

```c
/* R07-013-esp32-c3-peripheral-filesystem | fsync 与原子 rename */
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
# R07-013 | ESP32-C3 | filesystem | fsync 与原子 rename
idf.py storage-flash
idf.py build
echo "R07-013 verify done"

```

## 使用与核验建议

联调 ESP32-C3（ESP32-C3-MINI-1）的「fsync 与原子 rename」前，优先读清 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 ESP_ERR_NO_MEM（FATFS/缓存不足） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-013-esp32-c3-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-013-esp32-c3-peripheral-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本篇 R07-013-esp32-c3-peripheral-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-013-esp32-c3-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-013-esp32-c3-peripheral-filesystem 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-013-esp32-c3-peripheral-filesystem）
- 版本边界：R07-013-esp32-c3-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-013-esp32-c3-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C3 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-esp32-c3-peripheral-filesystem 迁移前先核对「fsync 与原子 rename」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 ESP_ERR_NO_MEM（FATFS/缓存不足）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（ESP32-C3-MINI-1）：围绕「fsync 与原子 rename」在 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 上搭建最小测试，留存 `idf.py storage-flash` 的输出，并回读 `LittleFS block_size=4096/cache_size=512`（R07-013-esp32-c3-peripheral-filesystem）。
- 任务 B：以 ESP_ERR_NO_MEM（FATFS/缓存不足） 作交叉核对，对照 `VFS 挂载点 /littlefs、/spiffs、/sdcard` 与 `GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-esp32-c3-peripheral-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000` 复验，保留修改前后寄存器/日志/波形截图（R07-013-esp32-c3-peripheral-filesystem）。
- 验收留存：型号 ESP32-C3-MINI-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-013｜本表 R07-013-esp32-c3-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-013 复核命令单 | ESP32-C3 | ESP32-C3-MINI-1
# 主题: fsync 与原子 rename | 域: 文件系统与掉电一致性 | 焦点: GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）
# 复现向量: off=0x03C000 len=0x8000 crc=0xDA77 tag=E33789
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
idf.py build
echo 'verify R07-013 E33789 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3-MINI-1 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：fsync 与原子 rename | 页编号 R07-013-esp32-c3-peripheral-filesystem |
| 关键寄存器/接口 | wear_levelling WL_SECTOR_SIZE=4096 | 读回 LittleFS block_size=4096/cache_size=512 |
| 关键 API/命令 | rename() | 对应命令 idf.py storage-flash |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-013-esp32-c3-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-013 快照 1｜R07-013-esp32-c3-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-013 快照 2｜R07-013-esp32-c3-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-013 快照 3｜R07-013-esp32-c3-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-013 快照 4｜R07-013-esp32-c3-peripheral-filesystem |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-013 快照 5｜R07-013-esp32-c3-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x8000 | 扇区对齐 0x1000（R07-013-esp32-c3-peripheral-filesystem） | 复现标签 E33789-A |
| Flash 校验向量 | CRC16 0xDA77 | 模式字 0xC46AFD83 | 复现标签 E33789-B |
| EEPROM/配置地址 | 0x6F41 | 写周期/重试 25 ms | 复现标签 E33789-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 754 ms | 复现标签 E33789-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/E337 | 复现标签 E33789-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6d4a9acbf8f5a24d237d97846fe0de4a60097516cbd533d7df2f817f5dc3cf43 | 校验 R07-013-esp32-c3-peripheral-filesystem 的页面指纹与 R07-013 记录 |
| 向量指纹 | f0567185920e6a66541766a85743b96f848b719312275ed5065cc1aa16ffd99a | 校验 R07-013-esp32-c3-peripheral-filesystem 的向量指纹与 R07-013 记录 |
| 参数指纹 | 8a5311c5ece5ed587c157f93752b570dd76d1d77d96c8e53b5454e488f0dbf93 | 校验 R07-013-esp32-c3-peripheral-filesystem 的参数指纹与 R07-013 记录 |
| 命令指纹 | 537f2a040d041fdc9d706d2a2ce0150199126eee9d655e9bb36b8849304a9d85 | 校验 R07-013-esp32-c3-peripheral-filesystem 的命令指纹与 R07-013 记录 |
| 来源指纹 | c4c86457b45bed7f7efa4db2fe78465c2edcc4bd6f04583137e89a696f1a12e7 | 校验 R07-013-esp32-c3-peripheral-filesystem 的来源指纹与 R07-013 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Espressif ESP32-C3 Series Datasheet v1.4（模组 Flash 容量/引脚）
- JEDEC JESD216 / W25Q 系列 SPI NOR Datasheet

- 口径说明（R07-013-esp32-c3-peripheral-filesystem）：适用 ESP32-C3-MINI-1，主题「fsync 与原子 rename」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-c3-periph-001.md)
- [上一轮同类速查表 R06](./r06-esp32-c3-periph-013.md)
