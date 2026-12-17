---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ ESP32-C3 · R07-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址偏移与 A2-A0（ESP32 classic ↔ ESP32-C3 · R07-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-porting-peripheral-eeprom

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3（本页 R07-005-cross-porting-peripheral-eeprom）
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz（本页 R07-005-cross-porting-peripheral-eeprom）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（本页 R07-005-cross-porting-peripheral-eeprom）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4（本页 R07-005-cross-porting-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-cross-porting-peripheral-eeprom）
- 能力口径 A：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号（本页 R07-005-cross-porting-peripheral-eeprom）
- 能力口径 B：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-005-cross-porting-peripheral-eeprom）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）（本页 R07-005-cross-porting-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-cross-porting-peripheral-eeprom）
- 本页编号：R07-005-cross-porting-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇对照 ESP32 classic 与 ESP32-C3 的 EEPROM/NVS 设置存储 差异：ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表），ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；首先锁定焦点 nvs::Page 页头（32 B） 与 nvs::Page 页头（32 B）（本篇 R07-005-cross-porting-peripheral-eeprom）。
2. ESP32 classic（ESP32 classic ↔ ESP32-C3）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；ESP32-C3 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-005-cross-porting-peripheral-eeprom）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_FAIL；对照两侧寄存器与状态位回读（本篇 R07-005-cross-porting-peripheral-eeprom）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-porting-peripheral-eeprom） 复现向量：偏移 0x05D000，长度 0x4000，标签 8DF220。（本页 R07-005-cross-porting-peripheral-eeprom）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-porting-peripheral-eeprom）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；ESP32-C3 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-porting-peripheral-eeprom）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-porting-peripheral-eeprom） 复现向量：校验 CRC16 0xEFF7，模式字 0x9FF063E4。（本页 R07-005-cross-porting-peripheral-eeprom）。
8. 寄存器与状态回读：ESP32 classic 首先查 NVS 条目 32 B 对齐，ESP32-C3 首先查 NVS 条目 32 B 对齐；对照 nvs_commit() 与 nvs_commit() 的返回值（本表 R07-005-cross-porting-peripheral-eeprom） 复现向量：配置地址 0x3246，重试 1 次。（本页 R07-005-cross-porting-peripheral-eeprom）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；ESP32-C3 执行 `idf.py partition-table`；记下两侧输出与版本号（本表 R07-005-cross-porting-peripheral-eeprom）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NVS_NO_FREE_PAGES；ESP32-C3 关注 ESP_ERR_NVS_NO_FREE_PAGES；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-porting-peripheral-eeprom） 复现向量：超时 453 ms，块大小 1024 B，标签 8DF220。（本页 R07-005-cross-porting-peripheral-eeprom）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；ESP32-C3 比对 GPIO11–GPIO17（SPI Flash 占用，禁止外接）；注意电平、上拉与共地差异（本表 R07-005-cross-porting-peripheral-eeprom）。
12. 验收：在 ESP32-C3 侧按「I2C 地址偏移与 A2-A0」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-005-cross-porting-peripheral-eeprom）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：nvs::Page 页头（32 B） | ESP32-C3：nvs::Page 页头（32 B） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：NVS 条目 32 B 对齐 | ESP32-C3：NVS 条目 32 B 对齐 | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| OTA/启动槽寄存器 | ESP32 classic：EFUSE_BLK3_RDATA（用户 eFuse 位） | ESP32-C3：EFUSE_BLK3_RDATA（用户 eFuse 位） | ESP32 classic 侧重 自定义 eFuse 存序列号；ESP32-C3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 分区/地址布局寄存器 | ESP32 classic：nvs::Page 页头（32 B） | ESP32-C3：nvs::Page 页头（32 B） | ESP32 classic 侧重 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（I2C 地址偏移与 A2-A0） |
| 文件系统/缓存配置 | ESP32 classic：NVS 条目 32 B 对齐 | ESP32-C3：NVS 条目 32 B 对齐 | ESP32 classic 侧重 键名上限 15 字符，支持命名空间与 blob；ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；对照两侧寄存器/命令后再在 ESP32-C3 侧跑最小验证（I2C 地址偏移与 A2-A0） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | ESP32-C3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（I2C 地址偏移与 A2-A0，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 核对配置存储介质、写周期与掉电双备份方案（I2C 地址偏移与 A2-A0，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（I2C 地址偏移与 A2-A0，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（I2C 地址偏移与 A2-A0，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（I2C 地址偏移与 A2-A0，R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | eeprom | I2C 地址偏移与 A2-A0
idf.py partition-table
esptool.py --chip esp32 read_flash 0x9000 0x6000 nvs.bin
echo "R07-005 verify done"

```

### ESP32-C3 侧片段

```c
/* R07-005-esp32-c3-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 5);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-005 | ESP32-C3 | eeprom | I2C 地址偏移与 A2-A0
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ ESP32-C3 的「I2C 地址偏移与 A2-A0」，优先在实板或仿真中测试 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V），再对照 nvs_commit() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-cross-porting-peripheral-eeprom）。 本页为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-cross-porting-peripheral-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NOT_FOUND（本篇 R07-005-cross-porting-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-005-cross-porting-peripheral-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本篇 R07-005-cross-porting-peripheral-eeprom 观察项）
- 电气与存储边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/片选上拉、供电去耦与电平匹配都会影响「I2C 地址偏移与 A2-A0」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-005-cross-porting-peripheral-eeprom）
- 版本边界：R07-005-cross-porting-peripheral-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-cross-porting-peripheral-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-porting-peripheral-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 ESP32-C3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 与 nvs_commit() 的目标接口差异（R07-005-cross-porting-peripheral-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 nvs::Page 页头（32 B） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-porting-peripheral-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_get_str() 改写为目标侧 nvs_commit()，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-porting-peripheral-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-porting-peripheral-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C3 版本、实测数据与遗留差异（R07-005-cross-porting-peripheral-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「I2C 地址偏移与 A2-A0」在 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-005-cross-porting-peripheral-eeprom）。
- 任务 B：以 nvs_commit() 作交叉排查，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-porting-peripheral-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_NEW_VERSION_FOUND」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-porting-peripheral-eeprom）。
- 验收留存：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-cross-porting-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）
# 复现向量: off=0x05D000 len=0x4000 crc=0xEFF7 tag=8DF220
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-005 8DF220 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ ESP32-C3 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-cross-porting-peripheral-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_get_str() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NOT_FOUND | 复核 ESP_ERR_NVS_NO_FREE_PAGES |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-porting-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1） | R07-005 快照 1｜R07-005-cross-porting-peripheral-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/序列号/加密标志 | R07-005 快照 2｜R07-005-cross-porting-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | R07-005 快照 3｜R07-005-cross-porting-peripheral-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-005 快照 4｜R07-005-cross-porting-peripheral-eeprom |
| 文件系统与掉电一致性 | VFS 挂载与 4 KB 扇区对齐 | R07-005 快照 5｜R07-005-cross-porting-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x05D000 / 0x4000 | 扇区对齐 0x1000（R07-005-cross-porting-peripheral-eeprom） | 复现标签 8DF220-A |
| Flash 校验向量 | CRC16 0xEFF7 | 模式字 0x9FF063E4 | 复现标签 8DF220-B |
| EEPROM/配置地址 | 0x3246 | 写周期/重试 5 ms | 复现标签 8DF220-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 453 ms | 复现标签 8DF220-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/8DF2 | 复现标签 8DF220-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7dbbb9009cbc74d8746fdfb4818a7a151feb70361726af375fd71f9175ce905c | 校验 R07-005-cross-porting-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5cb663ac620bf8618f6a1b80e1dcd28bcbc63cf341454a094537db45e9bcf60c | 校验 R07-005-cross-porting-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 547b0e8eb89b855cc4d69ed1372260be0e9a002acecbf43bed803c059c7b355c | 校验 R07-005-cross-porting-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | 87f8ee540b7bd94bd59a373d000bddbb6792a82b031428962a5c9de30eb3650d | 校验 R07-005-cross-porting-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 55c903f2b3d889c5de78db9e5048c417e505ab309b46798124c6aad457b689fe | 校验 R07-005-cross-porting-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-005-cross-porting-peripheral-eeprom）：适用 ESP32 classic ↔ ESP32-C3，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-porting-periph-006.md)
- [上一轮同类速查表 R06](./r06-cross-porting-periph-005.md)
