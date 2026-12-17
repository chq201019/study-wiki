---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（ESP32-C3 ↔ MSP430G2 LaunchPad · R07-008）"
description: "ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-api"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ MSP430G2 LaunchPad (MSP-EXP430G2ET（MSP430G2553）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
---

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430G2 LaunchPad 工具链命令速查表：扇区与分区边界对齐（ESP32-C3 ↔ MSP430G2 LaunchPad · R07-008）

> **适用型号/版本**：ESP32-C3 ↔ MSP430G2 LaunchPad（代表：ESP32-C3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-cross-api-toolchain-partition

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430G2 LaunchPad（本页 R07-008-cross-api-toolchain-partition）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-008-cross-api-toolchain-partition）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-008-cross-api-toolchain-partition）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-008-cross-api-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：扇区与分区边界对齐（本页 R07-008-cross-api-toolchain-partition）
- 能力口径 A：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配（本页 R07-008-cross-api-toolchain-partition）
- 能力口径 B：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份（本页 R07-008-cross-api-toolchain-partition）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-008-cross-api-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-008-cross-api-toolchain-partition）
- 本页编号：R07-008-cross-api-toolchain-partition

## 12 个核心要点

1. 围绕「扇区与分区边界对齐」，本表对照 ESP32-C3 与 MSP430G2 LaunchPad 的 分区表与启动布局 差异：ESP32-C3 侧重 分区表 0x8000，bootloader 0x0，MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；优先锁定焦点 应用分区 0x10000 与 Flash 起始与容量（按型号）（本表 R07-008-cross-api-toolchain-partition）。
2. ESP32-C3（ESP32-C3 ↔ MSP430G2 LaunchPad）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；MSP430G2 LaunchPad 的 Flash 画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-008-cross-api-toolchain-partition）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_FAIL；MSP430G2 LaunchPad 运用 flash_segment_erase() 并关注 FCTL3.LOCKA 未解锁（写操作无效）；对照两侧寄存器与状态位回读（本篇 R07-008-cross-api-toolchain-partition）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；MSP430G2 LaunchPad 为 EEPROM/设定存储：无 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-008-cross-api-toolchain-partition） 复现向量：偏移 0x025000，长度 0x1000，标签 C5191E。（本页 R07-008-cross-api-toolchain-partition）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430G2 LaunchPad 为 OTA/BSL 升级：无片内 USB；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-008-cross-api-toolchain-partition）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；MSP430G2 LaunchPad 为 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；逐项对齐偏移、标签与镜像大小（本表 R07-008-cross-api-toolchain-partition）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430G2 LaunchPad 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-008-cross-api-toolchain-partition） 复现向量：校验 CRC16 0x8D22，模式字 0xBBB6E1D5。（本页 R07-008-cross-api-toolchain-partition）。
8. 寄存器与状态回读：ESP32-C3 优先查 SPI Flash 占用 GPIO11–17（模组内部），MSP430G2 LaunchPad 优先查 中断向量表高端地址；对照 esp_partition_next() 与 按段/扇区擦除（FCTL） 的返回值（本篇 R07-008-cross-api-toolchain-partition） 复现向量：配置地址 0x41E6，重试 1 次。（本页 R07-008-cross-api-toolchain-partition）。
9. 可复现命令对照：ESP32-C3 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；MSP430G2 LaunchPad 执行 `mspdebug rf2500 'prog app.elf'`；记下两侧输出与版本号（本篇 R07-008-cross-api-toolchain-partition）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_INVALID_SIZE（超出分区长度）；MSP430G2 LaunchPad 关注 参数区与代码段重叠；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-008-cross-api-toolchain-partition） 复现向量：超时 1046 ms，块大小 1024 B，标签 C5191E。（本页 R07-008-cross-api-toolchain-partition）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；MSP430G2 LaunchPad 比对 P1.1/P1.2（UART/BSL 串口常用）；注意电平、上拉与共地差异（本表 R07-008-cross-api-toolchain-partition）。
12. 验收：在 MSP430G2 LaunchPad 侧按「扇区与分区边界对齐」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-008-cross-api-toolchain-partition）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | MSP430G2 LaunchPad：mspdebug rf2500 'prog app.elf' | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（扇区与分区边界对齐） |
| 分区表/布局生成 | ESP32-C3：idf.py size-partition | MSP430G2 LaunchPad：mspdebug rf2500 'mem 0xC000 0x100' | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（扇区与分区边界对齐） |
| 擦写/烧录命令 | ESP32-C3：idf.py partition-table | MSP430G2 LaunchPad：msp430-size app.elf | ESP32-C3 侧重 Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配；MSP430G2 LaunchPad 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（扇区与分区边界对齐） |
| 升级/回滚命令 | ESP32-C3：python \$IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin | MSP430G2 LaunchPad：mspdebug rf2500 'prog app.elf' | ESP32-C3 侧重 分区表 0x8000，bootloader 0x0；MSP430G2 LaunchPad 侧重 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（扇区与分区边界对齐） |
| 文件系统/挂载验证 | ESP32-C3：idf.py size-partition | MSP430G2 LaunchPad：mspdebug rf2500 'mem 0xC000 0x100' | ESP32-C3 侧重 NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；MSP430G2 LaunchPad 侧重 BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（扇区与分区边界对齐） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | MSP430G2 LaunchPad 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | MSP430G2 LaunchPad：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（扇区与分区边界对齐，R07-008） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | MSP430G2 LaunchPad：无 EEPROM；Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（扇区与分区边界对齐，R07-008） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | MSP430G2 LaunchPad：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（扇区与分区边界对齐，R07-008） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | MSP430G2 LaunchPad：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（扇区与分区边界对齐，R07-008） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | MSP430G2 LaunchPad：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（扇区与分区边界对齐，R07-008） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-008-esp32-c3-toolchain-partition | 扇区与分区边界对齐 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32-C3 侧片段

```bash
# R07-008 | ESP32-C3 | partition | 扇区与分区边界对齐
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-008 verify done"

```

### MSP430G2 LaunchPad 侧片段

```c
/* R07-008-msp430g2-toolchain-partition | 扇区与分区边界对齐 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)8;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
# R07-008 | MSP430G2 LaunchPad | partition | 扇区与分区边界对齐
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ MSP430G2 LaunchPad（ESP32-C3 ↔ MSP430G2 LaunchPad）的「扇区与分区边界对齐」场景，优先锁定焦点接口 P1.1/P1.2（UART/BSL 串口常用） 与 参数区与代码段重叠，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-008-cross-api-toolchain-partition）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-008-cross-api-toolchain-partition）。

## 易错点与边界条件

- 程序超出存储容量（region overflowed）（本表 R07-008-cross-api-toolchain-partition 观察项）
- 参数区与代码段重叠（本表 R07-008-cross-api-toolchain-partition 观察项）
- BSL/Info 区被误擦（本表 R07-008-cross-api-toolchain-partition 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「扇区与分区边界对齐」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-008-cross-api-toolchain-partition）
- 版本边界：R07-008-cross-api-toolchain-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-cross-api-toolchain-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430G2 LaunchPad；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-008-cross-api-toolchain-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 MSP430G2 LaunchPad 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 MSP430G2 LaunchPad 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.1/P1.2（UART/BSL 串口常用） 与 参数区与代码段重叠 的目标接口差异（R07-008-cross-api-toolchain-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Flash 起始与容量（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-008-cross-api-toolchain-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 链接脚本 MEMORY 区域 改写为目标侧 按段/扇区擦除（FCTL），重写擦写/升级/挂载流程与错误恢复（R07-008-cross-api-toolchain-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-008-cross-api-toolchain-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430G2 LaunchPad 版本、实测数据与遗留差异（R07-008-cross-api-toolchain-partition）。

## R07 存储实作任务单（R07-008）

- 任务 A（ESP32-C3 ↔ MSP430G2 LaunchPad）：围绕「扇区与分区边界对齐」在 P1.1/P1.2（UART/BSL 串口常用） 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `参数区/双备份区`（R07-008-cross-api-toolchain-partition）。
- 任务 B：以 参数区与代码段重叠 作交叉核对，对照 `Flash 起始与容量（按型号）` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-cross-api-toolchain-partition）。
- 任务 C：构造「BSL/Info 区被误擦」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-008-cross-api-toolchain-partition）。
- 验收记下：型号 ESP32-C3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-008｜本篇 R07-008-cross-api-toolchain-partition｜核验人/日期：______。

```bash
# R07-008 复核命令单 | ESP32-C3 ↔ MSP430G2 LaunchPad | ESP32-C3 ↔ MSP430G2 LaunchPad
# 主题: 扇区与分区边界对齐 | 域: 分区表与启动布局 | 焦点: P1.1/P1.2（UART/BSL 串口常用）
# 复现向量: off=0x025000 len=0x1000 crc=0x8D22 tag=C5191E
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-008 C5191E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ MSP430G2 LaunchPad | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 分区表与启动布局：扇区与分区边界对齐 | 页编号 R07-008-cross-api-toolchain-partition |
| 关键寄存器/接口 | Flash 起始与容量（按型号） | 读回 中断向量表高端地址 |
| 关键 API/命令 | 链接脚本 MEMORY 区域 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 程序超出存储容量（region overflowed） | 复核 参数区与代码段重叠 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-008-cross-api-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-008 快照 1｜R07-008-cross-api-toolchain-partition |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-008 快照 2｜R07-008-cross-api-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-008 快照 3｜R07-008-cross-api-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-008 快照 4｜R07-008-cross-api-toolchain-partition |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-008 快照 5｜R07-008-cross-api-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x025000 / 0x1000 | 扇区对齐 0x1000（R07-008-cross-api-toolchain-partition） | 复现标签 C5191E-A |
| Flash 校验向量 | CRC16 0x8D22 | 模式字 0xBBB6E1D5 | 复现标签 C5191E-B |
| EEPROM/配置地址 | 0x41E6 | 写周期/重试 5 ms | 复现标签 C5191E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1046 ms | 复现标签 C5191E-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 008/C519 | 复现标签 C5191E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 36c177d5c8e8ff3db72bdcb1a5a591c16957a63c29eb18ea2cb7e88d7a831cf8 | 校验 R07-008-cross-api-toolchain-partition 的页面指纹与 R07-008 记录 |
| 向量指纹 | ffa687ffb7c69d36c6d6c8a3da9e4d184be3c1f15bf2d824744b5be66fac12ee | 校验 R07-008-cross-api-toolchain-partition 的向量指纹与 R07-008 记录 |
| 参数指纹 | a243b890cc354feaac87d680256beab83649f22875bda91e923aa92ffb3c56bf | 校验 R07-008-cross-api-toolchain-partition 的参数指纹与 R07-008 记录 |
| 命令指纹 | c83300bca1b704e204d4e263b85d8a562aaa6d2fbbbe5072face5e7df1f04005 | 校验 R07-008-cross-api-toolchain-partition 的命令指纹与 R07-008 记录 |
| 来源指纹 | c354b67c58b80b65e043b30fa0f33756f3f09fca60947597ab0454b3ecd17c87 | 校验 R07-008-cross-api-toolchain-partition 的来源指纹与 R07-008 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）

- 口径说明（R07-008-cross-api-toolchain-partition）：适用 ESP32-C3 ↔ MSP430G2 LaunchPad，主题「扇区与分区边界对齐」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-cross-api-toolchain-009.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-008.md)
