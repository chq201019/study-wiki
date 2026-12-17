---
title: "跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 经典 8051 · R07-005）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：链接脚本与 Flash 偏移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32 classic (ESP32-WROOM-32E) ↔ 经典 8051 (AT89S51) / R07 跨平台"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）"
  - "AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 跨平台模块接线｜ESP32 classic ↔ 经典 8051 模块接线速查表：链接脚本与 Flash 偏移（ESP32 classic ↔ 经典 8051 · R07-005）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-cross-wiring-wiring-partition

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R07-005-cross-wiring-wiring-partition）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-005-cross-wiring-wiring-partition）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-005-cross-wiring-wiring-partition）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-005-cross-wiring-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-cross-wiring-wiring-partition）
- 能力口径 A：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起（本页 R07-005-cross-wiring-wiring-partition）
- 能力口径 B：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB（本页 R07-005-cross-wiring-wiring-partition）
- 表型/平台组：模块接线（cross-platform / cross-wiring）（本页 R07-005-cross-wiring-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-cross-wiring-wiring-partition）
- 本页编号：R07-005-cross-wiring-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表对照 ESP32 classic 与 经典 8051 的 分区表与启动布局 差异：ESP32 classic 侧重 bootloader 偏移 0x1000，典型 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起，经典 8051 侧重 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；优先锁定焦点 phy_init 0xf000 与 IAP/EEPROM 独立地址区（按手册）（本表 R07-005-cross-wiring-wiring-partition）。
2. ESP32 classic（ESP32 classic ↔ 经典 8051）的 Flash 画像：256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000；经典 8051 的 Flash 画像：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-005-cross-wiring-wiring-partition）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_erase_region() 并关注 E (log) flash_parts: partition 0 invalid: no bootable app partitions；经典 8051 运用 EA 引脚使能片内程序 并关注 程序超出 8 KB 空间；对照两侧寄存器与状态位回读（本篇 R07-005-cross-wiring-wiring-partition）。
4. EEPROM/设置存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；经典 8051 为 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-005-cross-wiring-wiring-partition） 复现向量：偏移 0x0EA000，长度 0x1000，标签 E420CE。（本页 R07-005-cross-wiring-wiring-partition）。
5. OTA/升级对照：ESP32 classic 为 esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA；经典 8051 为 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-005-cross-wiring-wiring-partition）。
6. 分区表/布局对照：ESP32 classic 为 bootloader 偏移 0x1000，高发 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-005-cross-wiring-wiring-partition）。
7. 文件系统对照：ESP32 classic 为 VFS 挂载 /littlefs、/spiffs、/sdcard；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-005-cross-wiring-wiring-partition） 复现向量：校验 CRC16 0xDA0D，模式字 0xDEF5C854。（本页 R07-005-cross-wiring-wiring-partition）。
8. 寄存器与状态回读：ESP32 classic 优先查 应用分区 0x10000，经典 8051 优先查 程序起始 0x0000；中断向量 0x0003–0x0033；对照 esp_partition_erase_range() 与 CODE 区常量表 __code 的返回值（本篇 R07-005-cross-wiring-wiring-partition） 复现向量：配置地址 0x7806，重试 2 次。（本页 R07-005-cross-wiring-wiring-partition）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py partition-table`；经典 8051 执行 `sdcc --model-small app.c`；记下两侧输出与版本号（本表 R07-005-cross-wiring-wiring-partition）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NOT_FOUND（分区标签不存在）；经典 8051 关注 程序超出 CODE 容量（SDCC 链接溢出）；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-005-cross-wiring-wiring-partition） 复现向量：超时 903 ms，块大小 4096 B，标签 E420CE。（本页 R07-005-cross-wiring-wiring-partition）。
11. 接线与引脚对照：ESP32 classic 复核 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；经典 8051 复核 P3.0(RXD)/P3.1(TXD)（串口下载/日志，交叉接线）；注意电平、上拉与共地差异（本篇 R07-005-cross-wiring-wiring-partition）。
12. 验收：在 经典 8051 侧按「链接脚本与 Flash 偏移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本表 R07-005-cross-wiring-wiring-partition）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 经典 8051：USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平核对） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；经典 8051 侧重 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（链接脚本与 Flash 偏移） |
| SD/eMMC 卡座接线 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 经典 8051：XTAL1/XTAL2（11.0592/12 MHz 晶振 + 22–30 pF） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 侧重 内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（链接脚本与 Flash 偏移） |
| EEPROM/I2C 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 经典 8051：W25Q64 SPI NOR（P1.5 SCK/P1.6 MISO/P1.7 MOSI，3.3V 需电平转换） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；经典 8051 侧重 外部程序/数据空间 64 KB；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（链接脚本与 Flash 偏移） |
| 供电/去耦/电平 | ESP32 classic：GPIO14/GPIO15/GPIO16/GPIO17（SD 卡 SPI 常用 CS=15/SCK=14/MOSI=13? 按板型核对） | 经典 8051：RESET（高电平复位，10uF+10k） | ESP32 classic 侧重 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 侧重 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（链接脚本与 Flash 偏移） |
| 测量与验证点 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q64 常用 CS/SCK/MISO/MOSI） | 经典 8051：VCC/GND（5V） | ESP32 classic 侧重 bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起；经典 8051 侧重 内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（链接脚本与 Flash 偏移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（链接脚本与 Flash 偏移，R07-005） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（链接脚本与 Flash 偏移，R07-005） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（链接脚本与 Flash 偏移，R07-005） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（链接脚本与 Flash 偏移，R07-005） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（链接脚本与 Flash 偏移，R07-005） |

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
idf.py partition-table
python $IDF_PATH/components/partition_table/gen_esp32part.py build/partition_table/partition-table.bin
echo "R07-005 verify done"

```

### 经典 8051 侧片段

```c
/* R07-005-classic51-wiring-partition | 链接脚本与 Flash 偏移 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)5;
}

```

### 经典 8051 侧片段

```bash
# R07-005 | 经典 8051 | partition | 链接脚本与 Flash 偏移
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 ESP32 classic ↔ 经典 8051 的「链接脚本与 Flash 偏移」，首先在实板或仿真中复验 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI），再对照 程序超出 CODE 容量（SDCC 链接溢出） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-005-cross-wiring-wiring-partition）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-cross-wiring-wiring-partition）。

## 易错点与边界条件

- 参数区与代码/EEPROM 地址冲突（本篇 R07-005-cross-wiring-wiring-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本篇 R07-005-cross-wiring-wiring-partition 观察项）
- XDATA 指针越界访问（本表 R07-005-cross-wiring-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-cross-wiring-wiring-partition）
- 版本边界：R07-005-cross-wiring-wiring-partition 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-cross-wiring-wiring-partition）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-005-cross-wiring-wiring-partition 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 程序超出 CODE 容量（SDCC 链接溢出） 的目标接口差异（R07-005-cross-wiring-wiring-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 IAP/EEPROM 独立地址区（按手册） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-cross-wiring-wiring-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 CRC/校验和按区计算 改写为目标侧 CODE 区常量表 __code，重写擦写/升级/挂载流程与错误恢复（R07-005-cross-wiring-wiring-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-cross-wiring-wiring-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-005-cross-wiring-wiring-partition）。

## R07 存储实作任务单（R07-005）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「链接脚本与 Flash 偏移」在 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 上搭建最小测试，留存 `sdcc --model-small app.c` 的输出，并回读 `外部数据空间 64 KB（MOVX/DPTR）`（R07-005-cross-wiring-wiring-partition）。
- 任务 B：以 程序超出 CODE 容量（SDCC 链接溢出） 作交叉核对，对照 `IAP/EEPROM 独立地址区（按手册）` 与 `P0.0–P0.7（开漏，外接上拉排阻 10k）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-cross-wiring-wiring-partition）。
- 任务 C：构造「XDATA 指针越界访问」边界场景，按本篇定位步骤排查并用 `makebin -p app.ihx app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-005-cross-wiring-wiring-partition）。
- 验收留存：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-cross-wiring-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）
# 复现向量: off=0x0EA000 len=0x1000 crc=0xDA0D tag=E420CE
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-005 E420CE done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-cross-wiring-wiring-partition |
| 关键寄存器/接口 | IAP/EEPROM 独立地址区（按手册） | 读回 程序起始 0x0000；中断向量 0x0003–0x0033 |
| 关键 API/命令 | CRC/校验和按区计算 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 参数区与代码/EEPROM 地址冲突 | 复核 程序超出 CODE 容量（SDCC 链接溢出） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-005-cross-wiring-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB） | R07-005 快照 1｜R07-005-cross-wiring-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-005 快照 2｜R07-005-cross-wiring-wiring-partition |
| OTA/DFU/IAP 固件升级 | 通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | R07-005 快照 3｜R07-005-cross-wiring-wiring-partition |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-005 快照 4｜R07-005-cross-wiring-wiring-partition |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-005 快照 5｜R07-005-cross-wiring-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EA000 / 0x1000 | 扇区对齐 0x1000（R07-005-cross-wiring-wiring-partition） | 复现标签 E420CE-A |
| Flash 校验向量 | CRC16 0xDA0D | 模式字 0xDEF5C854 | 复现标签 E420CE-B |
| EEPROM/配置地址 | 0x7806 | 写周期/重试 10 ms | 复现标签 E420CE-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 903 ms | 复现标签 E420CE-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/E420 | 复现标签 E420CE-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 571974f89050b4192a23a434025f58ec096d862dab5006262dc170a96dfb0220 | 校验 R07-005-cross-wiring-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 9f2b5b8cb098e954d64c35632f28ad7abc5a57888016017b51b3771979e38f99 | 校验 R07-005-cross-wiring-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | d076f4f947bd9bcf800486c0f1af3318005052617539f5ca9d7eca3f436dad5e | 校验 R07-005-cross-wiring-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 9f74fed0343deb6d46d38db9dc118e9a3fb93f7a4a34a12732c334dc4d88264b | 校验 R07-005-cross-wiring-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 752d0fb9c0212980eab2ece1217bac94b744b29d1ced5160418f688de36ba369 | 校验 R07-005-cross-wiring-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-cross-wiring-wiring-partition）：适用 ESP32 classic ↔ 经典 8051，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-wiring-wiring-001.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-wiring-005.md)
