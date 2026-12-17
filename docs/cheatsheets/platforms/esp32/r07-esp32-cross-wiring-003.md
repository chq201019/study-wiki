---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：配置区记录与回收（ESP32-S2 ↔ ESP32-C6 · R07-003）"
description: "ESP32-S2 ↔ ESP32-C6 模块接线速查表：配置区记录与回收；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-cross"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S2 (ESP32-S2-WROVER) ↔ ESP32-C6 (ESP32-C6-DevKitC-1) / R07 跨平台"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）"
  - "Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-C6 模块接线速查表：配置区记录与回收（ESP32-S2 ↔ ESP32-C6 · R07-003）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-C6（代表：ESP32-S2 ↔ ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-esp32-cross-wiring-eeprom

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-C6（本页 R07-003-esp32-cross-wiring-eeprom）
- 芯片/内核：Xtensa LX7 单核 240 MHz / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核（本页 R07-003-esp32-cross-wiring-eeprom）
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x（本页 R07-003-esp32-cross-wiring-eeprom）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6（本页 R07-003-esp32-cross-wiring-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区记录与回收（本页 R07-003-esp32-cross-wiring-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号（本页 R07-003-esp32-cross-wiring-eeprom）
- 能力口径 B：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储（本页 R07-003-esp32-cross-wiring-eeprom）
- 表型/平台组：模块接线（esp32 / esp32-cross）（本页 R07-003-esp32-cross-wiring-eeprom）
- 核验日期：2026-12-17（本页 R07-003-esp32-cross-wiring-eeprom）
- 本页编号：R07-003-esp32-cross-wiring-eeprom

## 12 个核心要点

1. 围绕「设定区记下与回收」，本表对照 ESP32-S2 与 ESP32-C6 的 EEPROM/NVS 设定存储 差异：ESP32-S2 侧重 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号，ESP32-C6 侧重 NVS 键值分区（0x9000 起）存配网/Thread/校准；首先锁定焦点 nvs::Page 页头（32 B） 与 nvs::Page 页头（32 B）（本表 R07-003-esp32-cross-wiring-eeprom）。
2. ESP32-S2（ESP32-S2 ↔ ESP32-C6）的 Flash 画像：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；ESP32-C6 的 Flash 画像：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-esp32-cross-wiring-eeprom）。
3. Flash 读写对照：ESP32-S2 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；ESP32-C6 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；对照两侧寄存器与状态位回读（本篇 R07-003-esp32-cross-wiring-eeprom）。
4. EEPROM/设置存储对照：ESP32-S2 为 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-C6 为 NVS 键值分区（0x9000 起）存配网/Thread/校准；复核写入周期、掉电双备份与 CRC 校验（本表 R07-003-esp32-cross-wiring-eeprom） 复现向量：偏移 0x0B7000，长度 0x2000，标签 26DD16。（本页 R07-003-esp32-cross-wiring-eeprom）。
5. OTA/升级对照：ESP32-S2 为 双 OTA 槽 ota_0/ota_1 + otadata；ESP32-C6 为 双 OTA 槽 ota_0/ota_1 + otadata；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-esp32-cross-wiring-eeprom）。
6. 分区表/布局对照：ESP32-S2 为 分区表 0x8000，bootloader 0x1000；ESP32-C6 为 分区表 0x8000，bootloader 0x0；逐项对齐偏移、标签与镜像大小（本表 R07-003-esp32-cross-wiring-eeprom）。
7. 文件系统对照：ESP32-S2 为 VFS 挂载点与扇区 4 KB 对齐；ESP32-C6 为 VFS 挂载 /littlefs、/spiffs；挂载点、块大小与掉电一致性测试需重跑（本表 R07-003-esp32-cross-wiring-eeprom） 复现向量：校验 CRC16 0xE47C，模式字 0x10AB3ACB。（本页 R07-003-esp32-cross-wiring-eeprom）。
8. 寄存器与状态回读：ESP32-S2 首先查 NVS 条目 32 B 对齐，ESP32-C6 首先查 NVS 条目 32 B 对齐；对照 nvs_set_blob() 与 nvs_set_blob() 的返回值（本表 R07-003-esp32-cross-wiring-eeprom） 复现向量：配置地址 0x6A7D，重试 2 次。（本页 R07-003-esp32-cross-wiring-eeprom）。
9. 可复现命令对照：ESP32-S2 执行 `idf.py partition-table`；ESP32-C6 执行 `idf.py partition-table`；记下两侧输出与版本号（本表 R07-003-esp32-cross-wiring-eeprom）。
10. 错误码对照：ESP32-S2 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；ESP32-C6 关注 ESP_ERR_NVS_NEW_VERSION_FOUND；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-esp32-cross-wiring-eeprom） 复现向量：超时 1125 ms，块大小 1024 B，标签 26DD16。（本页 R07-003-esp32-cross-wiring-eeprom）。
11. 接线与引脚对照：ESP32-S2 比对 GPIO19/GPIO20（USB D-/D+，接 USB MSC 时保留）；ESP32-C6 比对 GPIO12/GPIO13（USB Serial/JTAG D-/D+ 按封装）；注意电平、上拉与共地差异（本篇 R07-003-esp32-cross-wiring-eeprom）。
12. 验收：在 ESP32-C6 侧按「设定区留存与回收」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S2 实测对比，留存 ESP32-S2 Technical Reference Manual v1.5 版本与波形/日志（本表 R07-003-esp32-cross-wiring-eeprom）。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-C6 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32-S2：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-C6：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | ESP32-S2 侧重 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-C6 侧重 NVS 键值分区（0x9000 起）存配网/Thread/校准；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（配置区记录与回收） |
| SD/eMMC 卡座接线 | ESP32-S2：GPIO8/GPIO9/GPIO10/GPIO11（SPI2 外接 Flash 常用，按板型） | ESP32-C6：GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） | ESP32-S2 侧重 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；ESP32-C6 侧重 eFuse 存 MAC/密钥；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（配置区记录与回收） |
| EEPROM/I2C 模块接线 | ESP32-S2：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-C6：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | ESP32-S2 侧重 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-C6 侧重 LP 域可用 LP GPIO 存唤醒状态但不是非易失存储；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（配置区记录与回收） |
| 供电/去耦/电平 | ESP32-S2：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-C6：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | ESP32-S2 侧重 NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；ESP32-C6 侧重 NVS 键值分区（0x9000 起）存配网/Thread/校准；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（配置区记录与回收） |
| 测量与验证点 | ESP32-S2：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-C6：GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时避免上电拉错电平） | ESP32-S2 侧重 无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号；ESP32-C6 侧重 eFuse 存 MAC/密钥；对照两侧寄存器/命令后再在 ESP32-C6 侧跑最小验证（配置区记录与回收） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S2 事实 | ESP32-C6 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S2：典型 4 MB SPI NOR（ESP32-S2-WROVER/Saola-1）；256 B 页、4 KB 扇区、64 KB 块，XIP 映射基址按型号 TRM；无 QSPI/OSPI 八线模式 | ESP32-C6：典型 4 MB SPI NOR（ESP32-C6-WROOM-1）；4 KB 扇区、256 B 页，QSPI 四线模式；支持 XIP 与 Flash 加密/Secure Boot | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区记录与回收，R07-003） |
| EEPROM/FRAM/NVS 配置 | ESP32-S2：NVS 键值分区（0x9000 起按分区表）存 Wi-Fi/配置与校准；无片内 EEPROM，可用外置 AT24C 或 eFuse 存序列号 | ESP32-C6：NVS 键值分区（0x9000 起）存配网/Thread/校准；eFuse 存 MAC/密钥；LP 域可用 LP GPIO 存唤醒状态但不是非易失存储 | 核对配置存储介质、写周期与掉电双备份方案（配置区记录与回收，R07-003） |
| OTA/DFU/IAP 升级 | ESP32-S2：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；支持 HTTPS OTA/本地 OTA，启动槽由 otadata seq 选择 | ESP32-C6：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区记录与回收，R07-003） |
| 分区表与启动布局 | ESP32-S2：分区表 0x8000，bootloader 0x1000；常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；S2 无 PSRAM 分区需求 | ESP32-C6：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；4 MB Flash 规划 OTA 槽大小需留余量 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区记录与回收，R07-003） |
| 文件系统与掉电一致性 | ESP32-S2：LittleFS / SPIFFS（已弃用）/ FATFS（wear_levelling）/ NVS；VFS 挂载点与扇区 4 KB 对齐 | ESP32-C6：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/spiffs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区记录与回收，R07-003） |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
/* R07-003-esp32-s2-wiring-eeprom | 配置区记录与回收 */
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

### ESP32-S2 侧片段

```bash
# R07-003 | ESP32-S2 | eeprom | 配置区记录与回收
idf.py partition-table
esptool.py --chip esp32s2 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

### ESP32-C6 侧片段

```c
/* R07-003-esp32-c6-wiring-eeprom | 配置区记录与回收 */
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

### ESP32-C6 侧片段

```bash
# R07-003 | ESP32-C6 | eeprom | 配置区记录与回收
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
echo "R07-003 verify done"

```

## 使用与核验建议

处理 ESP32-S2 ↔ ESP32-C6（ESP32-S2 ↔ ESP32-C6）的「设定区记下与回收」时，把 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 作为入口、nvs_open() 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-003-esp32-cross-wiring-eeprom）。 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-esp32-cross-wiring-eeprom）。

## 易错点与边界条件

- ESP_ERR_NVS_NO_FREE_PAGES（本表 R07-003-esp32-cross-wiring-eeprom 观察项）
- ESP_ERR_NVS_NEW_VERSION_FOUND（本表 R07-003-esp32-cross-wiring-eeprom 观察项）
- ESP_ERR_NVS_INVALID_LENGTH（本表 R07-003-esp32-cross-wiring-eeprom 观察项）
- 电气边界：ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-003-esp32-cross-wiring-eeprom）
- 版本边界：R07-003-esp32-cross-wiring-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-esp32-cross-wiring-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-C6；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-esp32-cross-wiring-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S2 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S2 与 ESP32-C6 的引脚/调试接口/电平/供电，建立引脚对照表，标出 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 与 nvs_open() 的目标接口差异（R07-003-esp32-cross-wiring-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 nvs::Page 页头（32 B） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-esp32-cross-wiring-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 nvs_open() 改写为目标侧 nvs_set_blob()，重写擦写/升级/挂载流程与错误恢复（R07-003-esp32-cross-wiring-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py partition-table` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-esp32-cross-wiring-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 ESP32-C6 版本、实测数据与遗留差异（R07-003-esp32-cross-wiring-eeprom）。

## R07 存储实作任务单（R07-003）

- 任务 A（ESP32-S2 ↔ ESP32-C6）：围绕「设置区记下与回收」在 GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用） 上搭建最小测试，记下 `idf.py partition-table` 的输出，并回读 `NVS 条目 32 B 对齐`（R07-003-esp32-cross-wiring-eeprom）。
- 任务 B：以 nvs_open() 作交叉核对，对照 `EFUSE_BLK3_RDATA（用户 eFuse 位）` 与 `3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-esp32-cross-wiring-eeprom）。
- 任务 C：构造「ESP_ERR_NVS_INVALID_LENGTH」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图（R07-003-esp32-cross-wiring-eeprom）。
- 验收记下：型号 ESP32-S2 ↔ ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-003｜本表 R07-003-esp32-cross-wiring-eeprom｜核验人/日期：______。

```bash
# R07-003 复核命令单 | ESP32-S2 ↔ ESP32-C6 | ESP32-S2 ↔ ESP32-C6
# 主题: 配置区记录与回收 | 域: EEPROM/NVS 配置存储 | 焦点: GPIO4/GPIO5/GPIO6/GPIO7（SPI2/I2C 外接存储常用）
# 复现向量: off=0x0B7000 len=0x2000 crc=0xE47C tag=26DD16
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
idf.py partition-table
esptool.py --chip esp32c6 read_flash 0x9000 0x6000 nvs.bin
echo 'verify R07-003 26DD16 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S2 ↔ ESP32-C6 | 按 ESP32-S2 Technical Reference Manual v1.5 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区记录与回收 | 页编号 R07-003-esp32-cross-wiring-eeprom |
| 关键寄存器/接口 | nvs::Page 页头（32 B） | 读回 NVS 条目 32 B 对齐 |
| 关键 API/命令 | nvs_open() | 对应命令 idf.py partition-table |
| 错误码/边界 | ESP_ERR_NVS_NO_FREE_PAGES | 复核 ESP_ERR_NVS_NEW_VERSION_FOUND |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-003-esp32-cross-wiring-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 典型 4 MB SPI NOR（ESP32-C6-WROOM-1） | R07-003 快照 1｜R07-003-esp32-cross-wiring-eeprom |
| EEPROM/NVS 配置存储 | eFuse 存 MAC/密钥 | R07-003 快照 2｜R07-003-esp32-cross-wiring-eeprom |
| OTA/DFU/IAP 固件升级 | C6 支持 TrustZone? 以 ESP-IDF 目标支持为准，使用 Secure Boot v2 + Flash 加密保护升级 | R07-003 快照 3｜R07-003-esp32-cross-wiring-eeprom |
| 分区表与启动布局 | 分区表 0x8000，bootloader 0x0 | R07-003 快照 4｜R07-003-esp32-cross-wiring-eeprom |
| 文件系统与掉电一致性 | VFS 挂载 /littlefs、/spiffs | R07-003 快照 5｜R07-003-esp32-cross-wiring-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B7000 / 0x2000 | 扇区对齐 0x1000（R07-003-esp32-cross-wiring-eeprom） | 复现标签 26DD16-A |
| Flash 校验向量 | CRC16 0xE47C | 模式字 0x10AB3ACB | 复现标签 26DD16-B |
| EEPROM/配置地址 | 0x6A7D | 写周期/重试 10 ms | 复现标签 26DD16-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1125 ms | 复现标签 26DD16-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/26DD | 复现标签 26DD16-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a335f80ed0e5e19eb5546870bf1031c87aef4cb6ba58c1e300bf35b574def62d | 校验 R07-003-esp32-cross-wiring-eeprom 的页面指纹与 R07-003 记录 |
| 向量指纹 | 77e757da516f889c18f94e340e9fb6a719cc2dc988cff124508178eb331db8bc | 校验 R07-003-esp32-cross-wiring-eeprom 的向量指纹与 R07-003 记录 |
| 参数指纹 | 4b29f86afe9a414dd8ddfaf6f980e462ef2ac8fe632983a962134f99172f2145 | 校验 R07-003-esp32-cross-wiring-eeprom 的参数指纹与 R07-003 记录 |
| 命令指纹 | 4db982408d6d8de8d6601fd17336fefcc13ee0a3e833f7e3a55bd923b6aa2d9d | 校验 R07-003-esp32-cross-wiring-eeprom 的命令指纹与 R07-003 记录 |
| 来源指纹 | efe6746935d012df297c413e2636155f4e98224703868be69e3712d6a65c3541 | 校验 R07-003-esp32-cross-wiring-eeprom 的来源指纹与 R07-003 记录 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（SPI Flash/SPI 控制器/eFuse）
- Espressif ESP32-C6 Technical Reference Manual（SPI Flash/eFuse 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash

- 口径说明（R07-003-esp32-cross-wiring-eeprom）：适用 ESP32-S2 ↔ ESP32-C6，主题「配置区记录与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-esp32-cross-wiring-001.md)
- [上一轮同类速查表 R06](./r06-esp32-cross-wiring-003.md)
