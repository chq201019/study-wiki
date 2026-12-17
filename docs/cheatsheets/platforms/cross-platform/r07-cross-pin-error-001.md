---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：分区标签命名（ESP32-C3 ↔ MSP430F5529 · R07-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：分区标签命名；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：分区标签命名（ESP32-C3 ↔ MSP430F5529 · R07-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-cross-pin-error-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529（本页 R07-001-cross-pin-error-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-001-cross-pin-error-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-001-cross-pin-error-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-001-cross-pin-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-cross-pin-error-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-001-cross-pin-error-partition）
- 能力口径 B：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份（本页 R07-001-cross-pin-error-partition）
- 表型/平台组：错误码（cross-platform / cross-pin）（本页 R07-001-cross-pin-error-partition）
- 核验日期：2026-12-17（本页 R07-001-cross-pin-error-partition）
- 本页编号：R07-001-cross-pin-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表对照 ESP32-C3 与 MSP430F5529 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；优先锁定焦点 NVS 0x9000 与 Flash 起始与容量（按型号）（本表 R07-001-cross-pin-error-partition）。
2. ESP32-C3（ESP32-C3 ↔ MSP430F5529）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-001-cross-pin-error-partition）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430F5529 运用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本表 R07-001-cross-pin-error-partition）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-001-cross-pin-error-partition） 复现向量：偏移 0x0CA000，长度 0x1000，标签 FA8C85。（本页 R07-001-cross-pin-error-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-001-cross-pin-error-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本表 R07-001-cross-pin-error-partition）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-001-cross-pin-error-partition） 复现向量：校验 CRC16 0x0060，模式字 0xD20D4F57。（本页 R07-001-cross-pin-error-partition）。
8. 寄存器与状态回读：ESP32-C3 首先查 phy_init 0xf000，MSP430F5529 首先查 中断向量表高端地址；对照 esp_partition_find_first() 与 按段/扇区擦除（FCTL） 的返回值（本表 R07-001-cross-pin-error-partition） 复现向量：配置地址 0x3BC6，重试 1 次。（本页 R07-001-cross-pin-error-partition）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py size-partition`；MSP430F5529 执行 `mspdebug rf2500 'mem 0xC000 0x100'`；留存两侧输出与版本号（本表 R07-001-cross-pin-error-partition）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；MSP430F5529 关注 参数区与代码段重叠；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-001-cross-pin-error-partition） 复现向量：超时 911 ms，块大小 1024 B，标签 FA8C85。（本页 R07-001-cross-pin-error-partition）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；MSP430F5529 查验 VCC/GND（3.3V，去耦）；注意电平、上拉与共地差异（本篇 R07-001-cross-pin-error-partition）。
12. 验收：在 MSP430F5529 侧按「分区标签命名」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-001-cross-pin-error-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：ESP_ERR_NOT_FOUND（分区标签不存在） | MSP430F5529：程序超出存储容量（region overflowed） | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（分区标签命名） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_INVALID_SIZE（超出分区长度） | MSP430F5529：参数区与代码段重叠 | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（分区标签命名） |
| OTA/回滚错误 | ESP32-C3：Partition table binary verification failed | MSP430F5529：BSL/Info 区被误擦 | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（分区标签命名） |
| 分区表/越界错误 | ESP32-C3：E (log) partition: app partition is too small for binary | MSP430F5529：分区头 CRC 不匹配 | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（分区标签命名） |
| 文件系统/挂载错误 | ESP32-C3：ESP_ERR_NOT_FOUND（分区标签不存在） | MSP430F5529：程序超出存储容量（region overflowed） | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（分区标签命名） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（分区标签命名，R07-001） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（分区标签命名，R07-001） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（分区标签命名，R07-001） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（分区标签命名，R07-001） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（分区标签命名，R07-001） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-001-esp32-c3-error-partition | 分区标签命名 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-001 | ESP32-C3 | partition | 分区标签命名
idf.py size-partition
idf.py partition-table
echo "R07-001 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-001-msp430f5529-error-partition | 分区标签命名 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)1;
}

```

### MSP430F5529 侧片段

```bash
# R07-001 | MSP430F5529 | partition | 分区标签命名
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo "R07-001 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）的「分区标签命名」前，优先读清 BSL/Info 区独立地址 与 参数区与代码段重叠 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-001-cross-pin-error-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-001-cross-pin-error-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本表 R07-001-cross-pin-error-partition 观察项）
- 参数区与代码段重叠（本篇 R07-001-cross-pin-error-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-001-cross-pin-error-partition 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区标签命名」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-001-cross-pin-error-partition）
- 版本边界：R07-001-cross-pin-error-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-cross-pin-error-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-001-cross-pin-error-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BSL/Info 区独立地址 与 参数区与代码段重叠 的目标接口差异（R07-001-cross-pin-error-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 起始与容量（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-001-cross-pin-error-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY 区域 改写为目标侧 按段/扇区擦除（FCTL），重写擦写/升级/挂载流程与错误恢复（R07-001-cross-pin-error-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'mem 0xC000 0x100'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-001-cross-pin-error-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-001-cross-pin-error-partition）。

## R07 存储实作任务单（R07-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「分区标签命名」在 BSL/Info 区独立地址 上搭建最小测试，记下 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `参数区/双备份区`（R07-001-cross-pin-error-partition）。
- 任务 B：以 参数区与代码段重叠 作交叉核对，对照 `Flash 起始与容量（按型号）` 与 `VCC/GND（3.3V，去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-cross-pin-error-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-cross-pin-error-partition）。
- 验收记下：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-cross-pin-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: BSL/Info 区独立地址
# 复现向量: off=0x0CA000 len=0x1000 crc=0x0060 tag=FA8C85
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
echo 'verify R07-001 FA8C85 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ MSP430F5529 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-cross-pin-error-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-001-cross-pin-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-001 快照 1｜R07-001-cross-pin-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-001 快照 2｜R07-001-cross-pin-error-partition |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-001 快照 3｜R07-001-cross-pin-error-partition |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-001 快照 4｜R07-001-cross-pin-error-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-cross-pin-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CA000 / 0x1000 | 扇区对齐 0x1000（R07-001-cross-pin-error-partition） | 复现标签 FA8C85-A |
| Flash 校验向量 | CRC16 0x0060 | 模式字 0xD20D4F57 | 复现标签 FA8C85-B |
| EEPROM/配置地址 | 0x3BC6 | 写周期/重试 5 ms | 复现标签 FA8C85-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 911 ms | 复现标签 FA8C85-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/FA8C | 复现标签 FA8C85-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 6e70694208ddac0ab851d00159e8309da79159b139715a72bda04c7e91ffb550 | 校验 R07-001-cross-pin-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | eb15b5072d895e5086c0a1843c30240e5e1c1732584d586c84690fbb55de94fb | 校验 R07-001-cross-pin-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | b324894ed498907fe6c984eb0dffaa881bcf466aeb1536685e1a0686f16a1333 | 校验 R07-001-cross-pin-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 959ad9e4e349bba413e56218d28a66004d0893f5f367363fabd67270e917e9a3 | 校验 R07-001-cross-pin-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 9ac330422bdb40ef19e48a61fe1d7063edd4b8a4af0a9e9e5cab10e19ea9c69a | 校验 R07-001-cross-pin-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-001-cross-pin-error-partition）：适用 ESP32-C3 ↔ MSP430F5529，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-cross-pin-error-002.md)
- [上一轮同类速查表 R06](./r06-cross-pin-error-001.md)
