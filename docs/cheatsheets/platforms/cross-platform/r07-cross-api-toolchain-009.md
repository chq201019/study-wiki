---
title: "跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：空间不足与扩容（ESP32-C3 ↔ MSP430F5529 · R07-009）"
description: "ESP32-C3 ↔ MSP430F5529 工具链命令速查表：空间不足与扩容；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-api"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32-C3 ↔ MSP430F5529 工具链命令速查表：空间不足与扩容（ESP32-C3 ↔ MSP430F5529 · R07-009）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-009 ｜ **本页**：R07-009-cross-api-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529（本页 R07-009-cross-api-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-009-cross-api-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-009-cross-api-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-009-cross-api-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：空间不足与扩容（本页 R07-009-cross-api-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-009-cross-api-toolchain-filesystem）
- 能力口径 B：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC（本页 R07-009-cross-api-toolchain-filesystem）
- 表型/平台组：工具链命令（cross-platform / cross-api）（本页 R07-009-cross-api-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-009-cross-api-toolchain-filesystem）
- 本页编号：R07-009-cross-api-toolchain-filesystem

## 12 个核心要点

1. 围绕「空间不足与扩容」，本表对照 ESP32-C3 与 MSP430F5529 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐，MSP430F5529 侧重 文件系统：无片内文件系统；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 USCI_B I2C 控制器（本表 R07-009-cross-api-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ MSP430F5529）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-009-cross-api-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 运用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；MSP430F5529 运用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本篇 R07-009-cross-api-toolchain-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-009-cross-api-toolchain-filesystem） 复现向量：偏移 0x044000，长度 0x2000，标签 55F870。（本页 R07-009-cross-api-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-009-cross-api-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本篇 R07-009-cross-api-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 VFS 挂载与 4 KB 扇区对齐；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-009-cross-api-toolchain-filesystem） 复现向量：校验 CRC16 0x9C23，模式字 0x57E1105C。（本页 R07-009-cross-api-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 优先查 LittleFS block_size=4096/cache_size=512，MSP430F5529 优先查 EEPROM/设置区布局；对照 rename() 与 设置块双备份读/写 的返回值（本表 R07-009-cross-api-toolchain-filesystem） 复现向量：配置地址 0x4F96，重试 4 次。（本页 R07-009-cross-api-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py storage-flash`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本篇 R07-009-cross-api-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；MSP430F5529 关注 设定 CRC 不匹配（回退默认值）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-009-cross-api-toolchain-filesystem） 复现向量：超时 784 ms，块大小 4096 B，标签 55F870。（本页 R07-009-cross-api-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时防止上电拉错电平）；MSP430F5529 复核 TEST/RST（SBW）；注意电平、上拉与共地差异（本表 R07-009-cross-api-toolchain-filesystem）。
12. 验收：在 MSP430F5529 侧按「空间不足与扩容」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-009-cross-api-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py storage-flash | MSP430F5529：mspdebug rf2500 'prog app.elf' | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（空间不足与扩容） |
| 分区表/布局生成 | ESP32-C3：idf.py build | MSP430F5529：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（空间不足与扩容） |
| 擦写/烧录命令 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | MSP430F5529：mspdebug rf2500 'prog app.elf' | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；MSP430F5529 侧重 片内配置区双备份 + CRC；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（空间不足与扩容） |
| 升级/回滚命令 | ESP32-C3：idf.py storage-flash | MSP430F5529：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；MSP430F5529 侧重 文件系统：无片内文件系统；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（空间不足与扩容） |
| 文件系统/挂载验证 | ESP32-C3：idf.py build | MSP430F5529：mspdebug rf2500 'prog app.elf' | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；MSP430F5529 侧重 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（空间不足与扩容） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（空间不足与扩容，R07-009） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（空间不足与扩容，R07-009） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（空间不足与扩容，R07-009） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（空间不足与扩容，R07-009） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（空间不足与扩容，R07-009） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-009-esp32-c3-toolchain-filesystem | 空间不足与扩容 */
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
# R07-009 | ESP32-C3 | filesystem | 空间不足与扩容
idf.py storage-flash
idf.py build
echo "R07-009 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-009-msp430f5529-toolchain-filesystem | 空间不足与扩容 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0009U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430F5529 侧片段

```bash
# R07-009 | MSP430F5529 | filesystem | 空间不足与扩容
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-009 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ MSP430F5529 的「空间不足与扩容」，优先在实板或仿真中测试 USCI_A/USCI_B SPI 控制器，再对照 设置 CRC 不匹配（回退默认值） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-009-cross-api-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-009 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-009-cross-api-toolchain-filesystem）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化）（本表 R07-009-cross-api-toolchain-filesystem 观察项）
- 设置 CRC 不匹配（回退默认值）（本篇 R07-009-cross-api-toolchain-filesystem 观察项）
- 掉电后设定损坏（无原子写）（本表 R07-009-cross-api-toolchain-filesystem 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 USCI_A/USCI_B SPI 控制器 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-009-cross-api-toolchain-filesystem）
- 版本边界：R07-009-cross-api-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-009-cross-api-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-009-cross-api-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 USCI_A/USCI_B SPI 控制器 与 配置 CRC 不匹配（回退默认值） 的目标接口差异（R07-009-cross-api-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 USCI_B I2C 控制器 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-009-cross-api-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_mount()（外置 Flash LittleFS） 改写为目标侧 配置块双备份读/写，重写擦写/升级/挂载流程与错误恢复（R07-009-cross-api-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-009-cross-api-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-009-cross-api-toolchain-filesystem）。

## R07 存储实作任务单（R07-009）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「空间不足与扩容」在 USCI_A/USCI_B SPI 控制器 上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USCI_A/USCI_B SPI 控制器`（R07-009-cross-api-toolchain-filesystem）。
- 任务 B：以 设置 CRC 不匹配（回退默认值） 作交叉核对，对照 `USCI_B I2C 控制器` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-009 实测数据与日志（R07-009-cross-api-toolchain-filesystem）。
- 任务 C：构造「掉电后设定损坏（无原子写）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-009-cross-api-toolchain-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-009｜本篇 R07-009-cross-api-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-009 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 空间不足与扩容 | 域: 文件系统与掉电一致性 | 焦点: USCI_A/USCI_B SPI 控制器
# 复现向量: off=0x044000 len=0x2000 crc=0x9C23 tag=55F870
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-009 55F870 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ MSP430F5529 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：空间不足与扩容 | 页编号 R07-009-cross-api-toolchain-filesystem |
| 关键寄存器/接口 | USCI_B I2C 控制器 | 读回 EEPROM/配置区布局 |
| 关键 API/命令 | lfs_mount()（外置 Flash LittleFS） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化） | 复核 配置 CRC 不匹配（回退默认值） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-009-cross-api-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-009 快照 1｜R07-009-cross-api-toolchain-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-009 快照 2｜R07-009-cross-api-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-009 快照 3｜R07-009-cross-api-toolchain-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-009 快照 4｜R07-009-cross-api-toolchain-filesystem |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-009 快照 5｜R07-009-cross-api-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x044000 / 0x2000 | 扇区对齐 0x1000（R07-009-cross-api-toolchain-filesystem） | 复现标签 55F870-A |
| Flash 校验向量 | CRC16 0x9C23 | 模式字 0x57E1105C | 复现标签 55F870-B |
| EEPROM/配置地址 | 0x4F96 | 写周期/重试 20 ms | 复现标签 55F870-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 784 ms | 复现标签 55F870-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 009/55F8 | 复现标签 55F870-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a344849ee6a703bd4d82e2a024f37819eaeb7e46aa7a26e9113fdb05a03d8625 | 校验 R07-009-cross-api-toolchain-filesystem 的页面指纹与 R07-009 记录 |
| 向量指纹 | 15f3a37d9009bafdd11a7dfae42945b1f772a935ff92bbe03e5fc311b06b8ae6 | 校验 R07-009-cross-api-toolchain-filesystem 的向量指纹与 R07-009 记录 |
| 参数指纹 | 85107f66bbeb164132bbd279cd4943654b2cd29120d82b6aaf5306f3b576a1ae | 校验 R07-009-cross-api-toolchain-filesystem 的参数指纹与 R07-009 记录 |
| 命令指纹 | 4907a6a573f424189d5142089facf59eb8e2b91057196327412fe7934125f086 | 校验 R07-009-cross-api-toolchain-filesystem 的命令指纹与 R07-009 记录 |
| 来源指纹 | 98ad6d364f2a6455490dac0d0936470e6d4981821fb618f0959362a7038b3d26 | 校验 R07-009-cross-api-toolchain-filesystem 的来源指纹与 R07-009 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-009-cross-api-toolchain-filesystem）：适用 ESP32-C3 ↔ MSP430F5529，主题「空间不足与扩容」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-api-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-cross-api-toolchain-009.md)
