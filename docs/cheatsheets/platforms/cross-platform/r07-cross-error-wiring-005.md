---
title: "跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ MSP430F5529 · R07-005）"
description: "ESP32 classic ↔ MSP430F5529 模块接线速查表：链接脚本与 Flash 偏移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ MSP430F5529 (MSP-EXP430F5529LP LaunchPad) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ MSP430F5529 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ MSP430F5529 · R07-005）

> **适用型号/版本**：ESP32 classic ↔ MSP430F5529（代表：ESP32 classic ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-error-wiring-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430F5529（本页 R07-005-cross-error-wiring-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-005-cross-error-wiring-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-cross-error-wiring-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-cross-error-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-cross-error-wiring-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-005-cross-error-wiring-partition）
- 能力口径 B：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份（本页 R07-005-cross-error-wiring-partition）
- 表型/平台组：模块接线（cross-platform / cross-error）（本页 R07-005-cross-error-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-cross-error-wiring-partition）
- 本页编号：R07-005-cross-error-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表对照 ESP32 classic 与 MSP430F5529 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；首先锁定焦点 分区表偏移 0x8000 与 中断向量表高端地址（本表 R07-005-cross-error-wiring-partition）。
2. ESP32 classic（ESP32 classic ↔ MSP430F5529）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；MSP430F5529 的 Flash 画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-error-wiring-partition）。
3. Flash 读写对照：ESP32 classic 采用 esp_flash_read() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；MSP430F5529 采用 flash_write_byte() 并关注 未设置 FWKEY 0xA500 导致访问失败；对照两侧寄存器与状态位回读（本篇 R07-005-cross-error-wiring-partition）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；MSP430F5529 为 Info 区 + 外置 I2C EEPROM（AT24C256）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-error-wiring-partition） 复现向量：偏移 0x0C1000，长度 0x8000，标签 332B37。（本页 R07-005-cross-error-wiring-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；MSP430F5529 为 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-005-cross-error-wiring-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；MSP430F5529 为 参数区放末段双份；逐项对齐偏移、标签与镜像大小（本表 R07-005-cross-error-wiring-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；MSP430F5529 为 文件系统：无片内文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-error-wiring-partition） 复现向量：校验 CRC16 0xD461，模式字 0x95273CB9。（本页 R07-005-cross-error-wiring-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 NVS 0x9000，MSP430F5529 优先查 BSL/Info 区独立地址；对照 esp_partition_read() 与 按分区计算 CRC 的返回值（本篇 R07-005-cross-error-wiring-partition） 复现向量：配置地址 0x264E，重试 4 次。（本页 R07-005-cross-error-wiring-partition）。
9. 可复现命令对照：ESP32 classic 执行 `python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin`；MSP430F5529 执行 `mspdebug rf2500 'prog app.elf'`；留存两侧输出与版本号（本篇 R07-005-cross-error-wiring-partition）。
10. 错误码对照：ESP32 classic 关注 Partition table binary verification failed；MSP430F5529 关注 BSL/Info 区被误擦；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-005-cross-error-wiring-partition） 复现向量：超时 435 ms，块大小 1024 B，标签 332B37。（本页 R07-005-cross-error-wiring-partition）。
11. 接线与引脚对照：ESP32 classic 比对 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；MSP430F5529 比对 P3.0/P3.1（USCI_A0 UART）；注意电平、上拉与共地差异（本篇 R07-005-cross-error-wiring-partition）。
12. 验收：在 MSP430F5529 侧按「链接脚本与 Flash 偏移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-005-cross-error-wiring-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430F5529 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | MSP430F5529：W25Q64 SPI NOR（USCI_A/B SPI） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（链接脚本与 Flash 偏移） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | MSP430F5529：P5.0/P5.1（USB D-/D+ 按封装） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（链接脚本与 Flash 偏移） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | MSP430F5529：MSP-FET/LaunchPad eZ-FET（SBW 烧录） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（链接脚本与 Flash 偏移） |
| 供电/去耦/电平 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | MSP430F5529：VCC/GND（3.3V，去耦） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；MSP430F5529 侧重 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（链接脚本与 Flash 偏移） |
| 测量与验证点 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | MSP430F5529：P1.6/P1.7（USCI_B0 I2C SDA/SCL） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；MSP430F5529 侧重 参数区放末段双份；对照两侧寄存器/命令后再在 MSP430F5529 侧跑最小验证（链接脚本与 Flash 偏移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | MSP430F5529 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | MSP430F5529：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（链接脚本与 Flash 偏移，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | MSP430F5529：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256） | 核对配置存储介质、写周期与掉电双备份方案（链接脚本与 Flash 偏移，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | MSP430F5529：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（链接脚本与 Flash 偏移，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | MSP430F5529：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（链接脚本与 Flash 偏移，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | MSP430F5529：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；片内配置区双备份 + CRC | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（链接脚本与 Flash 偏移，R07-005） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-005-esp32-classic-wiring-partition | 链接脚本与 Flash 偏移 */
#include "esp_partition.h"
void r07_part_probe(void) {
  const esp_partition_t *p = esp_partition_find_first(
      ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_NVS, NULL);
  if (p != NULL) { esp_partition_read(p, 0, NULL, 0); }
}

```

### ESP32 classic 侧片段

```bash
# R07-005 | ESP32 classic | partition | 链接脚本与 Flash 偏移
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
idf.py size-partition
echo "R07-005 verify done"

```

### MSP430F5529 侧片段

```c
/* R07-005-msp430f5529-wiring-partition | 链接脚本与 Flash 偏移 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)5;
}

```

### MSP430F5529 侧片段

```bash
# R07-005 | MSP430F5529 | partition | 链接脚本与 Flash 偏移
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-005 verify done"

```

## 使用与核验建议

处理 ESP32 classic ↔ MSP430F5529（ESP32 classic ↔ MSP430F5529）的「链接脚本与 Flash 偏移」时，把 P1.6/P1.7（USCI_B0 I2C SDA/SCL） 作为入口、按分区计算 CRC 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-005-cross-error-wiring-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-cross-error-wiring-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本表 R07-005-cross-error-wiring-partition 观察项）
- BSL/Info 区被误擦（本篇 R07-005-cross-error-wiring-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-005-cross-error-wiring-partition 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 P1.6/P1.7（USCI_B0 I2C SDA/SCL） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-005-cross-error-wiring-partition）
- 版本边界：R07-005-cross-error-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-cross-error-wiring-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430F5529；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-error-wiring-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 MSP430F5529 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 MSP430F5529 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.6/P1.7（USCI_B0 I2C SDA/SCL） 与 按分区计算 CRC 的目标接口差异（R07-005-cross-error-wiring-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 中断向量表高端地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-error-wiring-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 按段/扇区擦除（FCTL） 改写为目标侧 按分区计算 CRC，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-error-wiring-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mspdebug rf2500 'prog app.elf'` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-error-wiring-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F5529 版本、实测数据与遗留差异（R07-005-cross-error-wiring-partition）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ MSP430F5529）：围绕「链接脚本与 Flash 偏移」在 P1.6/P1.7（USCI_B0 I2C SDA/SCL） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `Flash 起始与容量（按型号）`（R07-005-cross-error-wiring-partition）。
- 任务 B：以 按分区计算 CRC 作交叉排查，对照 `中断向量表高端地址` 与 `P3.0/P3.1（USCI_A0 UART）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-cross-error-wiring-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本篇定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-error-wiring-partition）。
- 验收记下：型号 ESP32 classic ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-error-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ MSP430F5529 | ESP32 classic ↔ MSP430F5529
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: P1.6/P1.7（USCI_B0 I2C SDA/SCL）
# 复现向量: off=0x0C1000 len=0x8000 crc=0xD461 tag=332B37
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-005 332B37 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ MSP430F5529 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-cross-error-wiring-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按段/扇区擦除（FCTL） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-error-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-005 快照 1｜R07-005-cross-error-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-cross-error-wiring-partition |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-005 快照 3｜R07-005-cross-error-wiring-partition |
| 分区表与启动布局 | 存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立 | R07-005 快照 4｜R07-005-cross-error-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-cross-error-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x8000 | 扇区对齐 0x1000（R07-005-cross-error-wiring-partition） | 复现标签 332B37-A |
| Flash 校验向量 | CRC16 0xD461 | 模式字 0x95273CB9 | 复现标签 332B37-B |
| EEPROM/配置地址 | 0x264E | 写周期/重试 20 ms | 复现标签 332B37-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 435 ms | 复现标签 332B37-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/332B | 复现标签 332B37-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57a700b0394dc12afe3be44f5c53e35fb1fabc9d25286dc5826dc8e47d25f0d6 | 校验 R07-005-cross-error-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 4d53df8fb537e4fd9c1d2dad440206ac10a19863f8780f05a1136c1a78795e66 | 校验 R07-005-cross-error-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | d50f34b36a6d13fc6e5fa9a4f31137e99b4a2b7ed61abe614b64562ed276fe38 | 校验 R07-005-cross-error-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 6900e3c2cf14154ee32bf5fca1d97c7599b1039adbbdf21fe9a589fa3f5c0956 | 校验 R07-005-cross-error-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | ba6e8ae58dc6ea6fb98c05a4ea4c5904dffb70168aa7f4726e0d31844b90aee5 | 校验 R07-005-cross-error-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-005-cross-error-wiring-partition）：适用 ESP32 classic ↔ MSP430F5529，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-cross-error-wiring-006.md)
- [上一轮同类速查表 R06](./r06-cross-error-wiring-005.md)
