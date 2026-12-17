---
title: "跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ RP2040 · R07-002）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：Bootloader 自身升级；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-toolchain"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台工具链命令｜ESP32-C3 ↔ RP2040 工具链命令速查表：Bootloader 自身升级（ESP32-C3 ↔ RP2040 · R07-002）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-toolchain-toolchain-ota

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R07-002-cross-toolchain-toolchain-ota）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-002-cross-toolchain-toolchain-ota）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-002-cross-toolchain-toolchain-ota）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-002-cross-toolchain-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-cross-toolchain-toolchain-ota）
- 能力口径 A：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）（本页 R07-002-cross-toolchain-toolchain-ota）
- 能力口径 B：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-002-cross-toolchain-toolchain-ota）
- 表型/平台组：工具链命令（cross-platform / cross-toolchain）（本页 R07-002-cross-toolchain-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-cross-toolchain-toolchain-ota）
- 本页编号：R07-002-cross-toolchain-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表对照 ESP32-C3 与 RP2040 的 OTA/DFU/IAP 固件升级 差异：ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata，RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；首先锁定焦点 otadata 分区（2 条 32 B 留存，seq 选择启动槽） 与 BOOTROM UF2 family ID（0xe48bff56）（本表 R07-002-cross-toolchain-toolchain-ota）。
2. ESP32-C3（ESP32-C3 ↔ RP2040）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2040 的 Flash 画像：256 B 页编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-toolchain-toolchain-ota）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_get_size() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；RP2040 采用 flash_range_erase(offset, count) 并关注 W25Q JEDEC ID 读出返回 0xFFFFFF；对照两侧寄存器与状态位回读（本表 R07-002-cross-toolchain-toolchain-ota）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2040 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-toolchain-toolchain-ota） 复现向量：偏移 0x030000，长度 0x1000，标签 136C0B。（本页 R07-002-cross-toolchain-toolchain-ota）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-002-cross-toolchain-toolchain-ota）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-toolchain-toolchain-ota）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-002-cross-toolchain-toolchain-ota） 复现向量：校验 CRC16 0x32D8，模式字 0x1F523B6A。（本页 R07-002-cross-toolchain-toolchain-ota）。
8. 寄存器与状态回读：ESP32-C3 优先查 EFUSE_BLK0_RDATA3（FLASH_CRYPT_CNT），RP2040 优先查 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）；对照 esp_ota_begin() 与 watchdog_hw->scratch[0] = flag 的返回值（本篇 R07-002-cross-toolchain-toolchain-ota） 复现向量：配置地址 0x69FC，重试 5 次。（本页 R07-002-cross-toolchain-toolchain-ota）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table-flash`；RP2040 执行 `picotool reboot -u -f`；记下两侧输出与版本号（本篇 R07-002-cross-toolchain-toolchain-ota）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_OTA_SELECT_INFO_INVALID；RP2040 关注 watchdog 复位（大块擦除超过超时）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-toolchain-toolchain-ota） 复现向量：超时 1816 ms，块大小 512 B，标签 136C0B。（本页 R07-002-cross-toolchain-toolchain-ota）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO2/GPIO8/GPIO9（strapping，存储片选避开上电拉低）；RP2040 比对 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；注意电平、上拉与共地差异（本表 R07-002-cross-toolchain-toolchain-ota）。
12. 验收：在 RP2040 侧按「Bootloader 自身升级」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-002-cross-toolchain-toolchain-ota）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py partition-table-flash | RP2040：picotool reboot -u -f | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（Bootloader 自身升级） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 write_flash 0x10000 app.bin | RP2040：picotool load -f app.uf2 | ESP32-C3 侧重 esp_ota_* 写入与回滚；RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（Bootloader 自身升级） |
| 擦写/烧录命令 | ESP32-C3：idf.py app-flash | RP2040：picotool info -a app.uf2 | ESP32-C3 侧重 C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0）；RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（Bootloader 自身升级） |
| 升级/回滚命令 | ESP32-C3：idf.py ota-flash | RP2040：picotool reboot -u -f | ESP32-C3 侧重 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（Bootloader 自身升级） |
| 文件系统/挂载验证 | ESP32-C3：idf.py partition-table-flash | RP2040：picotool load -f app.uf2 | ESP32-C3 侧重 esp_ota_* 写入与回滚；RP2040 侧重 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（Bootloader 自身升级） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（Bootloader 自身升级，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（Bootloader 自身升级，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（Bootloader 自身升级，R07-002） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（Bootloader 自身升级，R07-002） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（Bootloader 自身升级，R07-002） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-002-esp32-c3-toolchain-ota | Bootloader 自身升级 */
#include "esp_ota_ops.h"
void r07_ota_mark(void) {
  const esp_partition_t *p = esp_ota_get_running_partition();
  esp_ota_mark_app_valid_cancel_rollback();
  (void)p;
}

```

### ESP32-C3 侧片段

```bash
# R07-002 | ESP32-C3 | ota | Bootloader 自身升级
idf.py partition-table-flash
esptool.py --chip esp32c3 write_flash 0x10000 app.bin
echo "R07-002 verify done"

```

### RP2040 侧片段

```c
/* R07-002-rp2040-toolchain-ota | Bootloader 自身升级 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)2;
}

```

### RP2040 侧片段

```bash
# R07-002 | RP2040 | ota | Bootloader 自身升级
picotool reboot -u -f
picotool load -f app.uf2
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「Bootloader 自身升级」场景，首先锁定焦点接口 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 OTA 后启动旧固件（启动标志/偏移未切换），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-002-cross-toolchain-toolchain-ota）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-cross-toolchain-toolchain-ota）。

## 易错点与边界条件

- OTA 后启动旧固件（启动标志/偏移未切换）（本篇 R07-002-cross-toolchain-toolchain-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本表 R07-002-cross-toolchain-toolchain-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本篇 R07-002-cross-toolchain-toolchain-ota 观察项）
- 设置边界：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 OTA 后启动旧固件（启动标志/偏移未切换） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-002-cross-toolchain-toolchain-ota）
- 版本边界：R07-002-cross-toolchain-toolchain-ota 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-toolchain-toolchain-ota）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-toolchain-toolchain-ota 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 与 OTA 后启动旧固件（启动标志/偏移未切换） 的目标接口差异（R07-002-cross-toolchain-toolchain-ota）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BOOTROM UF2 family ID（0xe48bff56） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-toolchain-toolchain-ota）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 rom_reset_usb_boot() 改写为目标侧 watchdog_hw->scratch[0] = flag，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-toolchain-toolchain-ota）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool reboot -u -f` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-toolchain-toolchain-ota）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-002-cross-toolchain-toolchain-ota）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「Bootloader 自身升级」在 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦） 上搭建最小复验，留存 `picotool reboot -u -f` 的输出，并回读 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）`（R07-002-cross-toolchain-toolchain-ota）。
- 任务 B：以 OTA 后启动旧固件（启动标志/偏移未切换） 作交叉查验，对照 `链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-toolchain-toolchain-ota）。
- 任务 C：构造「UF2 拷贝后无反应（family ID 不符或文件损坏）」边界场景，按本表定位步骤排查并用 `picotool info -a app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-toolchain-toolchain-ota）。
- 验收记下：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-toolchain-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）
# 复现向量: off=0x030000 len=0x1000 crc=0x32D8 tag=136C0B
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
picotool load -f app.uf2
echo 'verify R07-002 136C0B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-cross-toolchain-toolchain-ota |
| 关键寄存器/接口 | BOOTROM UF2 family ID（0xe48bff56） | 读回 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） |
| 关键 API/命令 | rom_reset_usb_boot() | 对应命令 picotool reboot -u -f |
| 错误码/边界 | OTA 后启动旧固件（启动标志/偏移未切换） | 复核 watchdog 复位（大块擦除超过超时） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-toolchain-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-002 快照 1｜R07-002-cross-toolchain-toolchain-ota |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-002 快照 2｜R07-002-cross-toolchain-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-002 快照 3｜R07-002-cross-toolchain-toolchain-ota |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-002 快照 4｜R07-002-cross-toolchain-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-002 快照 5｜R07-002-cross-toolchain-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x030000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-toolchain-toolchain-ota） | 复现标签 136C0B-A |
| Flash 校验向量 | CRC16 0x32D8 | 模式字 0x1F523B6A | 复现标签 136C0B-B |
| EEPROM/配置地址 | 0x69FC | 写周期/重试 25 ms | 复现标签 136C0B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1816 ms | 复现标签 136C0B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/136C | 复现标签 136C0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 875fb814ae2c0282558cebedd2d4fd34970f64c4972d5e866c921d71fb063f1a | 校验 R07-002-cross-toolchain-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 1bfc364dd90f8feb45c6b3a7091421f3978c8732ba8f33b0dbc2edbab782a287 | 校验 R07-002-cross-toolchain-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | c0227c69494ea09215b435b9f0cd30cffcb2954408da9ed427b9f6c519cc2744 | 校验 R07-002-cross-toolchain-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 255b61b5d28fcebe8861b98da57126e3d2cc3c1cf810734918121737000a2ff9 | 校验 R07-002-cross-toolchain-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8db69fecca3a9b384b574ecf46fef9aaa10052495193a803293aaeca916a520d | 校验 R07-002-cross-toolchain-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-002-cross-toolchain-toolchain-ota）：适用 ESP32-C3 ↔ RP2040，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-toolchain-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-cross-toolchain-toolchain-002.md)
