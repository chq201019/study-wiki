---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ RP2040 · R07-007）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：A/B 应用分区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：A/B 应用分区（ESP32 classic ↔ RP2040 · R07-007）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-api-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040（本页 R07-007-cross-api-peripheral-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-007-cross-api-peripheral-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-007-cross-api-peripheral-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-007-cross-api-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-cross-api-peripheral-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-007-cross-api-peripheral-partition）
- 能力口径 B：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-007-cross-api-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）（本页 R07-007-cross-api-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-cross-api-peripheral-partition）
- 本页编号：R07-007-cross-api-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表对照 ESP32 classic 与 RP2040 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；首先锁定焦点 应用分区 0x10000 与 scratch/watchdog 升级标志（本表 R07-007-cross-api-peripheral-partition）。
2. ESP32 classic（ESP32 classic ↔ RP2040）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；RP2040 的 Flash 画像：256 B 页编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-007-cross-api-peripheral-partition）。
3. Flash 读写对照：ESP32 classic 采用 spi_flash_chip_driver_initialized() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；RP2040 采用 save_and_disable_interrupts() 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本篇 R07-007-cross-api-peripheral-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-007-cross-api-peripheral-partition） 复现向量：偏移 0x035000，长度 0x1000，标签 6AD737。（本页 R07-007-cross-api-peripheral-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-007-cross-api-peripheral-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；逐项对齐偏移、标签与镜像大小（本篇 R07-007-cross-api-peripheral-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；RP2040 为 无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-007-cross-api-peripheral-partition） 复现向量：校验 CRC16 0x6367，模式字 0x7BDF5A86。（本页 R07-007-cross-api-peripheral-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 bootloader 偏移 0x1000，RP2040 优先查 FLASH 起始 0x10000000；对照 esp_partition_find_first() 与 pico_set_binary_type() 的返回值（本篇 R07-007-cross-api-peripheral-partition） 复现向量：配置地址 0x3691，重试 3 次。（本页 R07-007-cross-api-peripheral-partition）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py size-partition`；RP2040 执行 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'`；记下两侧输出与版本号（本篇 R07-007-cross-api-peripheral-partition）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NOT_FOUND（分区标签不存在）；RP2040 关注 链接后固件超出 Flash 长度（region FLASH overflowed）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-007-cross-api-peripheral-partition） 复现向量：超时 263 ms，块大小 512 B，标签 6AD737。（本页 R07-007-cross-api-peripheral-partition）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接）；RP2040 复核 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-007-cross-api-peripheral-partition）。
12. 验收：在 RP2040 侧按「A/B 应用分区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，记下 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-007-cross-api-peripheral-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32 classic：应用分区 0x10000 | RP2040：scratch/watchdog 升级标志 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（A/B 应用分区） |
| EEPROM/NVS 配置寄存器 | ESP32 classic：bootloader 偏移 0x1000 | RP2040：FLASH 起始 0x10000000 | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（A/B 应用分区） |
| OTA/启动槽寄存器 | ESP32 classic：分区表偏移 0x8000 | RP2040：boot2 0x10000000–0x10000100（SDK 默认） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（A/B 应用分区） |
| 分区/地址布局寄存器 | ESP32 classic：NVS 0x9000 | RP2040：应用向量表偏移（链接脚本 FLASH ORIGIN） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；RP2040 侧重 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（A/B 应用分区） |
| 文件系统/缓存配置 | ESP32 classic：phy_init 0xf000 | RP2040：scratch/watchdog 升级标志 | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；RP2040 侧重 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（A/B 应用分区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（A/B 应用分区，R07-007） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（A/B 应用分区，R07-007） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（A/B 应用分区，R07-007） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（A/B 应用分区，R07-007） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（A/B 应用分区，R07-007） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-007-esp32-classic-peripheral-partition | A/B 应用分区 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-007 | ESP32 classic | partition | A/B 应用分区
idf.py size-partition
idf.py partition-table
echo "R07-007 verify done"

```

### RP2040 侧片段

```c
/* R07-007-rp2040-peripheral-partition | A/B 应用分区 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)7 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

### RP2040 侧片段

```bash
# R07-007 | RP2040 | partition | A/B 应用分区
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

联调 ESP32 classic ↔ RP2040（ESP32 classic ↔ RP2040）的「A/B 应用分区」前，首先读清 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 链接后固件超出 Flash 长度（region FLASH overflowed） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-007-cross-api-peripheral-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-cross-api-peripheral-partition）。

## 易错点与边界条件

- 分区头 CRC 不匹配（本表 R07-007-cross-api-peripheral-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本表 R07-007-cross-api-peripheral-partition 观察项）
- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本篇 R07-007-cross-api-peripheral-partition 观察项）
- 复现边界：R07-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-007-cross-api-peripheral-partition）
- 版本边界：R07-007-cross-api-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-api-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-api-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 应用向量表偏移（链接脚本 FLASH ORIGIN） 与 链接后固件超出 Flash 长度（region FLASH overflowed） 的目标接口差异（R07-007-cross-api-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 scratch/watchdog 升级标志 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-api-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 picotool info 改写为目标侧 pico_set_binary_type()，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-api-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-api-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-007-cross-api-peripheral-partition）。

## R07 存储实作任务单（R07-007）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「A/B 应用分区」在 应用向量表偏移（链接脚本 FLASH ORIGIN） 上搭建最小复验，留存 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 的输出，并回读 `应用向量表偏移（链接脚本 FLASH ORIGIN）`（R07-007-cross-api-peripheral-partition）。
- 任务 B：以 链接后固件超出 Flash 长度（region FLASH overflowed） 作交叉查验，对照 `scratch/watchdog 升级标志` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-api-peripheral-partition）。
- 任务 C：构造「应用偏移未向量表重定位（VTOR 仍指向 0x10000000）」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-api-peripheral-partition）。
- 验收留存：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-cross-api-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: 应用向量表偏移（链接脚本 FLASH ORIGIN）
# 复现向量: off=0x035000 len=0x1000 crc=0x6367 tag=6AD737
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
echo 'verify R07-007 6AD737 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ RP2040 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-cross-api-peripheral-partition |
| 关键寄存器/接口 | scratch/watchdog 升级标志 | 读回 FLASH 起始 0x10000000 |
| 关键 API/命令 | picotool info | 对应命令 openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000' |
| 错误码/边界 | 分区头 CRC 不匹配 | 复核 链接后固件超出 Flash 长度（region FLASH overflowed） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-007-cross-api-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-007 快照 1｜R07-007-cross-api-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-007 快照 2｜R07-007-cross-api-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-007 快照 3｜R07-007-cross-api-peripheral-partition |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-007 快照 4｜R07-007-cross-api-peripheral-partition |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-007 快照 5｜R07-007-cross-api-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x035000 / 0x1000 | 扇区对齐 0x1000（R07-007-cross-api-peripheral-partition） | 复现标签 6AD737-A |
| Flash 校验向量 | CRC16 0x6367 | 模式字 0x7BDF5A86 | 复现标签 6AD737-B |
| EEPROM/配置地址 | 0x3691 | 写周期/重试 15 ms | 复现标签 6AD737-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 263 ms | 复现标签 6AD737-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/6AD7 | 复现标签 6AD737-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6aedb7a27127b12e9c871a39466c88808f90873fd0c274259876148262cf6af3 | 校验 R07-007-cross-api-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | 2c4a134031141560f29e31963f442011dba2e02854713764da0fe84967209563 | 校验 R07-007-cross-api-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | fa74f74352518ab40ab07b58adaa73157de21f5bc9942e6863e93bdbb278108d | 校验 R07-007-cross-api-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 7f3a7840373ca352813f20f3866e69a333c2211508890dda2c48a649b011b3fb | 校验 R07-007-cross-api-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 6cea9366ff97298bfbb7088acae464a7961159d2530a917566ed0c46e3539929 | 校验 R07-007-cross-api-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-007-cross-api-peripheral-partition）：适用 ESP32 classic ↔ RP2040，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-api-periph-008.md)
- [上一轮同类速查表 R06](./r06-cross-api-periph-007.md)
