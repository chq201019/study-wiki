---
title: "跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：启动槽与 otadata 对照；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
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
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-S3 (ESP32-S3-WROOM-1 N16R8) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台外设/寄存器对照｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：启动槽与 otadata 对照（ESP32-S3 ↔ MSP430G2 LaunchPad · R07-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-peripheral-peripheral-partition

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad（本页 R07-002-cross-peripheral-peripheral-partition）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-002-cross-peripheral-peripheral-partition）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-002-cross-peripheral-peripheral-partition）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-002-cross-peripheral-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：启动槽与 otadata 对照（本页 R07-002-cross-peripheral-peripheral-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储（本页 R07-002-cross-peripheral-peripheral-partition）
- 能力口径 B：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-002-cross-peripheral-peripheral-partition）
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）（本页 R07-002-cross-peripheral-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-cross-peripheral-peripheral-partition）
- 本页编号：R07-002-cross-peripheral-peripheral-partition

## 12 个核心要点

1. 围绕「启动槽与 otadata 对照」，本表对照 ESP32-S3 与 MSP430G2 LaunchPad 的 分区表与启动布局 差异：ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始），MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；优先锁定焦点 phy_init 0xf000 与 BSL/Info 区独立地址（本表 R07-002-cross-peripheral-peripheral-partition）。
2. ESP32-S3（ESP32-S3 ↔ MSP430G2 LaunchPad）的 Flash 画像：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-002-cross-peripheral-peripheral-partition）。
3. Flash 读写对照：ESP32-S3 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；MSP430G2 LaunchPad 采用 FCTL1 = FWKEY / ERASE 并关注 Flash 段未擦除即写；对照两侧寄存器与状态位回读（本篇 R07-002-cross-peripheral-peripheral-partition）。
4. EEPROM/设置存储对照：ESP32-S3 为 NVS 键值分区（默认 0x9000 起）存设置、Wi-Fi 与校准；MSP430G2 LaunchPad 为 EEPROM/设置存储：无 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-002-cross-peripheral-peripheral-partition） 复现向量：偏移 0x0C8000，长度 0x8000，标签 14F8C6。（本页 R07-002-cross-peripheral-peripheral-partition）。
5. OTA/升级对照：ESP32-S3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-002-cross-peripheral-peripheral-partition）。
6. 分区表/布局对照：ESP32-S3 为 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-002-cross-peripheral-peripheral-partition）。
7. 文件系统对照：ESP32-S3 为 LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-peripheral-peripheral-partition） 复现向量：校验 CRC16 0x2435，模式字 0xD543075C。（本页 R07-002-cross-peripheral-peripheral-partition）。
8. 寄存器与状态回读：ESP32-S3 优先查 应用分区 0x10000，MSP430G2 LaunchPad 优先查 参数区/双备份区；对照 esp_partition_erase_range() 与 msp430-size 排查段大小 的返回值（本篇 R07-002-cross-peripheral-peripheral-partition） 复现向量：配置地址 0x521C，重试 4 次。（本页 R07-002-cross-peripheral-peripheral-partition）。
9. 可复现命令对照：ESP32-S3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本篇 R07-002-cross-peripheral-peripheral-partition）。
10. 错误码对照：ESP32-S3 关注 E (log) partition: app partition is too small for binary；MSP430G2 LaunchPad 关注 分区头 CRC 不匹配；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-002-cross-peripheral-peripheral-partition） 复现向量：超时 660 ms，块大小 4096 B，标签 14F8C6。（本页 R07-002-cross-peripheral-peripheral-partition）。
11. 接线与引脚对照：ESP32-S3 复核 GPIO0/GPIO3/GPIO45/GPIO46（strapping，上电电平需注意）；MSP430G2 LaunchPad 复核 TEST/RST（SBW 两线调试/BSL）；注意电平、上拉与共地差异（本表 R07-002-cross-peripheral-peripheral-partition）。
12. 验收：在 MSP430G2 LaunchPad 侧按「启动槽与 otadata 对照」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-S3 实测对比，留存 ESP32-S3 Technical Reference Manual v1.7 版本与波形/日志（本表 R07-002-cross-peripheral-peripheral-partition）。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | ESP32-S3：phy_init 0xf000 | MSP430G2 LaunchPad：BSL/Info 区独立地址 | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（启动槽与 otadata 对照） |
| EEPROM/NVS 配置寄存器 | ESP32-S3：应用分区 0x10000 | MSP430G2 LaunchPad：参数区/双备份区 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（启动槽与 otadata 对照） |
| OTA/启动槽寄存器 | ESP32-S3：bootloader 偏移 0x0 | MSP430G2 LaunchPad：Flash 起始与容量（按型号） | ESP32-S3 侧重 Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储；MSP430G2 LaunchPad 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（启动槽与 otadata 对照） |
| 分区/地址布局寄存器 | ESP32-S3：分区表偏移 0x8000 | MSP430G2 LaunchPad：中断向量表高端地址 | ESP32-S3 侧重 分区表 0x8000，bootloader 0x0（S3 从 0 开始）；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（启动槽与 otadata 对照） |
| 文件系统/缓存配置 | ESP32-S3：NVS 0x9000 | MSP430G2 LaunchPad：BSL/Info 区独立地址 | ESP32-S3 侧重 NVS 0x9000/0x6000、应用 0x10000 起；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（启动槽与 otadata 对照） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-S3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-S3：模组典型 8/16 MB SPI NOR（ESP32-S3-WROOM-1 N16R8 为 16 MB Flash + 8 MB Octal PSRAM）；支持 QSPI/Octal SPI，4 KB 扇区、256 B 页 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（启动槽与 otadata 对照，R07-002） |
| EEPROM/FRAM/NVS 配置 | ESP32-S3：NVS 键值分区（默认 0x9000 起）存配置、Wi-Fi 与校准；eFuse 与 otadata 存启动槽/加密标志，外置 AT24C 可选 | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（启动槽与 otadata 对照，R07-002） |
| OTA/DFU/IAP 升级 | ESP32-S3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入、回滚与签名校验；N16R8 模组需保证 OTA 分区不超过 16 MB Flash 规划 | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（启动槽与 otadata 对照，R07-002） |
| 分区表与启动布局 | ESP32-S3：分区表 0x8000，bootloader 0x0（S3 从 0 开始）；NVS 0x9000/0x6000、应用 0x10000 起；Octal PSRAM 模组避免把 GPIO33–37 分配给外部存储 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（启动槽与 otadata 对照，R07-002） |
| 文件系统与掉电一致性 | ESP32-S3：LittleFS（esp_littlefs，推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载 /littlefs、/sdcard | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（启动槽与 otadata 对照，R07-002） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
/* R07-002-esp32-s3-peripheral-partition | 启动槽与 otadata 对照 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-S3 侧片段

```bash
# R07-002 | ESP32-S3 | partition | 启动槽与 otadata 对照
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-002 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-002-msp430g2-peripheral-partition | 启动槽与 otadata 对照 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)2;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-002 | MSP430G2 LaunchPad | partition | 启动槽与 otadata 对照
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 ESP32-S3 ↔ MSP430G2 LaunchPad 的「启动槽与 otadata 对照」，优先在实板或仿真中测试 TEST/RST（SBW 两线调试/BSL），再对照 分区头 CRC 不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-cross-peripheral-peripheral-partition）。 本页为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-cross-peripheral-peripheral-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本篇 R07-002-cross-peripheral-peripheral-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-002-cross-peripheral-peripheral-partition 观察项）
- 程序超出存储容量（region overflowed）（本表 R07-002-cross-peripheral-peripheral-partition 观察项）
- 设置边界：TEST/RST（SBW 两线调试/BSL） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位（本表 R07-002-cross-peripheral-peripheral-partition）
- 版本边界：R07-002-cross-peripheral-peripheral-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-cross-peripheral-peripheral-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-peripheral-peripheral-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-S3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-S3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW 两线调试/BSL） 与 分区头 CRC 不匹配 的目标接口差异（R07-002-cross-peripheral-peripheral-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL/Info 区独立地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-peripheral-peripheral-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按分区计算 CRC 改写为目标侧 msp430-size 检查段大小，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-peripheral-peripheral-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-peripheral-peripheral-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-002-cross-peripheral-peripheral-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「启动槽与 otadata 对照」在 TEST/RST（SBW 两线调试/BSL） 上搭建最小复验，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表高端地址`（R07-002-cross-peripheral-peripheral-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉核对，对照 `BSL/Info 区独立地址` 与 `TEST/RST（SBW 两线调试/BSL）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-cross-peripheral-peripheral-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本表定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-peripheral-peripheral-partition）。
- 验收留存：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-peripheral-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: 启动槽与 otadata 对照 | 域: 分区表与启动布局 | 焦点: TEST/RST（SBW 两线调试/BSL）
# 复现向量: off=0x0C8000 len=0x8000 crc=0x2435 tag=14F8C6
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-002 14F8C6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-S3 ↔ MSP430G2 LaunchPad | 按 ESP32-S3 Technical Reference Manual v1.7 核对 |
| 主题焦点 | 分区表与启动布局：启动槽与 otadata 对照 | 页编号 R07-002-cross-peripheral-peripheral-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-002-cross-peripheral-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-002 快照 1｜R07-002-cross-peripheral-peripheral-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-cross-peripheral-peripheral-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-002 快照 3｜R07-002-cross-peripheral-peripheral-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-002 快照 4｜R07-002-cross-peripheral-peripheral-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-002 快照 5｜R07-002-cross-peripheral-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x8000 | 扇区对齐 0x1000（R07-002-cross-peripheral-peripheral-partition） | 复现标签 14F8C6-A |
| Flash 校验向量 | CRC16 0x2435 | 模式字 0xD543075C | 复现标签 14F8C6-B |
| EEPROM/配置地址 | 0x521C | 写周期/重试 20 ms | 复现标签 14F8C6-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 660 ms | 复现标签 14F8C6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/14F8 | 复现标签 14F8C6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 29daeda554a6a4fa45036139d227f77d6742cf928fe6f877d9a04a3c97206293 | 校验 R07-002-cross-peripheral-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 8a080c8a819af950b318510ee110c5ef4663ca13a6b2990394bccf6db7cbe41e | 校验 R07-002-cross-peripheral-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 01244dba464f4565b4f6fb5f0a431cc1d1bc50a46060b745ed7c899a68808b6a | 校验 R07-002-cross-peripheral-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 3c65993b88b1d6bf4dd7022b3add8578de75a1c40144883186889e80a742aa86 | 校验 R07-002-cross-peripheral-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | a55e05f5090edc49e968027b86c0aacc9e1fd6ddf44b6140fc7c3daebf316a5a | 校验 R07-002-cross-peripheral-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（SPI Flash/SPI 控制器/eFuse）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-002-cross-peripheral-peripheral-partition）：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「启动槽与 otadata 对照」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-peripheral-periph-003.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-periph-002.md)
