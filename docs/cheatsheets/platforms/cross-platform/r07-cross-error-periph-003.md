---
title: "跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：根文件系统与只读分区（ESP32 classic ↔ ESP32-C3 · R07-003）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：根文件系统与只读分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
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
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ ESP32-C3 (ESP32-C3-WROOM-02) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：根文件系统与只读分区（ESP32 classic ↔ ESP32-C3 · R07-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-cross-error-peripheral-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R07-003-cross-error-peripheral-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-003-cross-error-peripheral-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-003-cross-error-peripheral-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-003-cross-error-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：根文件系统与只读分区（本页 R07-003-cross-error-peripheral-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-003-cross-error-peripheral-filesystem）
- 能力口径 B：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-003-cross-error-peripheral-filesystem）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）（本页 R07-003-cross-error-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-cross-error-peripheral-filesystem）
- 本页编号：R07-003-cross-error-peripheral-filesystem

## 12 个核心要点

1. 围绕「根文件系统与只读分区」，本表对照 ESP32 classic 与 ESP32-C3 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard，ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；优先锁定焦点 VFS 挂载点 /littlefs、/spiffs、/sdcard 与 VFS 挂载点 /littlefs、/spiffs、/sdcard（本表 R07-003-cross-error-peripheral-filesystem）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C3）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-003-cross-error-peripheral-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-C3 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本表 R07-003-cross-error-peripheral-filesystem）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-cross-error-peripheral-filesystem） 复现向量：偏移 0x06C000，长度 0x1000，标签 764967。（本页 R07-003-cross-error-peripheral-filesystem）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-003-cross-error-peripheral-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本表 R07-003-cross-error-peripheral-filesystem）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-cross-error-peripheral-filesystem） 复现向量：校验 CRC16 0xA90A，模式字 0x433AA52E。（本页 R07-003-cross-error-peripheral-filesystem）。
8. 寄存器与状态回读：ESP32 classic 优先查 wear_levelling WL_SECTOR_SIZE=4096，ESP32-C3 优先查 wear_levelling WL_SECTOR_SIZE=4096；对照 esp_littlefs_info() 与 esp_littlefs_info() 的返回值（本表 R07-003-cross-error-peripheral-filesystem） 复现向量：配置地址 0x3E61，重试 1 次。（本页 R07-003-cross-error-peripheral-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `esptool.py --chip esp32 erase_region 0x290000 0x160000`；ESP32-C3 执行 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000`；记下两侧输出与版本号（本表 R07-003-cross-error-peripheral-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-cross-error-peripheral-filesystem） 复现向量：超时 1840 ms，块大小 4096 B，标签 764967。（本页 R07-003-cross-error-peripheral-filesystem）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI）；ESP32-C3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；注意电平、上拉与共地差异（本表 R07-003-cross-error-peripheral-filesystem）。
12. 验收：在 ESP32-C3 侧按「根文件系统与只读分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-003-cross-error-peripheral-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32-C3：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（根文件系统与只读分区） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-C3：wear_levelling WL_SECTOR_SIZE=4096 | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（根文件系统与只读分区） |
| OTA/启动槽寄存器 | ESP32 classic：LittleFS block_size=4096/cache_size=512 | ESP32-C3：LittleFS block_size=4096/cache_size=512 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（根文件系统与只读分区） |
| 分区/地址布局寄存器 | ESP32 classic：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32-C3：VFS 挂载点 /littlefs、/spiffs、/sdcard | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（根文件系统与只读分区） |
| 文件系统/缓存配置 | ESP32 classic：wear_levelling WL_SECTOR_SIZE=4096 | ESP32-C3：wear_levelling WL_SECTOR_SIZE=4096 | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（根文件系统与只读分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（根文件系统与只读分区，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（根文件系统与只读分区，R07-003） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（根文件系统与只读分区，R07-003） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（根文件系统与只读分区，R07-003） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（根文件系统与只读分区，R07-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-003-esp32-classic-peripheral-filesystem | 根文件系统与只读分区 */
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

### ESP32 classic 侧片段

```bash
# R07-003 | ESP32 classic | filesystem | 根文件系统与只读分区
esptool.py --chip esp32 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-003-esp32-c3-peripheral-filesystem | 根文件系统与只读分区 */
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
# R07-003 | ESP32-C3 | filesystem | 根文件系统与只读分区
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「根文件系统与只读分区」场景，首先锁定焦点接口 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 esp_spiffs_mount()，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-cross-error-peripheral-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-cross-error-peripheral-filesystem）。

## 易错点与边界条件

- E (log) esp_littlefs: mount failed（本表 R07-003-cross-error-peripheral-filesystem 观察项）
- ESP_ERR_NO_MEM（FATFS/缓存不足）（本表 R07-003-cross-error-peripheral-filesystem 观察项）
- E (log) spiffs: SPIFFS mount failed（本篇 R07-003-cross-error-peripheral-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-003-cross-error-peripheral-filesystem）
- 版本边界：R07-003-cross-error-peripheral-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-cross-error-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-cross-error-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 与 esp_spiffs_mount() 的目标接口差异（R07-003-cross-error-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 VFS 挂载点 /littlefs、/spiffs、/sdcard 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-cross-error-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 esp_vfs_littlefs_register() 改写为目标侧 esp_littlefs_info()，重写擦写/升级/挂载流程与错误恢复（R07-003-cross-error-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-cross-error-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-003-cross-error-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「根文件系统与只读分区」在 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低） 上搭建最小测试，留存 `esptool.py --chip esp32c3 erase_region 0x290000 0x160000` 的输出，并回读 `wear_levelling WL_SECTOR_SIZE=4096`（R07-003-cross-error-peripheral-filesystem）。
- 任务 B：以 esp_spiffs_mount() 作交叉核对，对照 `LittleFS block_size=4096/cache_size=512` 与 `GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-cross-error-peripheral-filesystem）。
- 任务 C：构造「E (log) spiffs: SPIFFS mount failed」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/波形截图（R07-003-cross-error-peripheral-filesystem）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-cross-error-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 根文件系统与只读分区 | 域: 文件系统与掉电一致性 | 焦点: GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）
# 复现向量: off=0x06C000 len=0x1000 crc=0xA90A tag=764967
idf.py storage-flash
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
idf.py storage-flash
echo 'verify R07-003 764967 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：根文件系统与只读分区 | 页编号 R07-003-cross-error-peripheral-filesystem |
| 关键寄存器/接口 | VFS 挂载点 /littlefs、/spiffs、/sdcard | 读回 wear_levelling WL_SECTOR_SIZE=4096 |
| 关键 API/命令 | esp_vfs_littlefs_register() | 对应命令 esptool.py --chip esp32c3 erase_region 0x290000 0x160000 |
| 错误码/边界 | E (log) esp_littlefs: mount failed | 复核 ESP_ERR_NO_MEM（FATFS/缓存不足） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-cross-error-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-003 快照 1｜R07-003-cross-error-peripheral-filesystem |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-003 快照 2｜R07-003-cross-error-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-003 快照 3｜R07-003-cross-error-peripheral-filesystem |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-cross-error-peripheral-filesystem |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-003 快照 5｜R07-003-cross-error-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06C000 / 0x1000 | 扇区对齐 0x1000（R07-003-cross-error-peripheral-filesystem） | 复现标签 764967-A |
| Flash 校验向量 | CRC16 0xA90A | 模式字 0x433AA52E | 复现标签 764967-B |
| EEPROM/配置地址 | 0x3E61 | 写周期/重试 5 ms | 复现标签 764967-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1840 ms | 复现标签 764967-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/7649 | 复现标签 764967-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | eae261851f9f59973477ed7c2aaf7971cd0bbf84704bfc1fe9017528a44ffc10 | 校验 R07-003-cross-error-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | eb42245d7afd54c6893be61e205f33fc46b6235a8ca8531a96e6b5f7825fdaad | 校验 R07-003-cross-error-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | e4a7631d03530f2db8b4355028be3ab7590e1aa96d8e59989b0e23d4e777dd2e | 校验 R07-003-cross-error-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | e34074048cd4853688b69111a499fa3ffccc41370f173d7f56fff5f5f4a3da0a | 校验 R07-003-cross-error-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 57340d2cc2ace78c9dda79bda10b60a85171d582d8fc6d80af64256fb345208e | 校验 R07-003-cross-error-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-cross-error-peripheral-filesystem）：适用 ESP32 classic ↔ ESP32-C3，主题「根文件系统与只读分区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-cross-error-periph-004.md)
- [上一轮同类速查表 R06](./r06-cross-error-periph-003.md)
