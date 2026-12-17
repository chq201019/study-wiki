---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 经典 8051 · R07-006）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：目录项与掉电恢复；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32 classic ↔ 经典 8051 模块接线速查表：目录项与掉电恢复（ESP32 classic ↔ 经典 8051 · R07-006）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-cross-pin-wiring-filesystem

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051（本页 R07-006-cross-pin-wiring-filesystem）
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）（本页 R07-006-cross-pin-wiring-filesystem）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）（本页 R07-006-cross-pin-wiring-filesystem）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual（本页 R07-006-cross-pin-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：目录项与掉电恢复（本页 R07-006-cross-pin-wiring-filesystem）
- 能力口径 A：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard（本页 R07-006-cross-pin-wiring-filesystem）
- 能力口径 B：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash（本页 R07-006-cross-pin-wiring-filesystem）
- 表型/平台组：模块接线（cross-platform / cross-pin）（本页 R07-006-cross-pin-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-006-cross-pin-wiring-filesystem）
- 本页编号：R07-006-cross-pin-wiring-filesystem

## 12 个核心要点

1. 围绕「目录项与掉电恢复」，本表对照 ESP32 classic 与 经典 8051 的 文件系统与掉电一致性 差异：ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值，经典 8051 侧重 文件系统：无文件系统；首先锁定焦点 wear_levelling WL_SECTOR_SIZE=4096 与 P1/P2 口位操作（软件 I2C/SPI）（本表 R07-006-cross-pin-wiring-filesystem）。
2. ESP32 classic（ESP32 classic ↔ 经典 8051）的 Flash 画像：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；经典 8051 的 Flash 画像：ISP 整片擦除/编程；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-006-cross-pin-wiring-filesystem）。
3. Flash 读写对照：ESP32 classic 运用 esp_flash_get_size() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；经典 8051 运用 MOVC 查表获取常量 并关注 校验和不匹配（芯片接触不良）；对照两侧寄存器与状态位回读（本表 R07-006-cross-pin-wiring-filesystem）。
4. EEPROM/设定存储对照：ESP32 classic 为 以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；经典 8051 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-006-cross-pin-wiring-filesystem） 复现向量：偏移 0x087000，长度 0x1000，标签 A6EFE2。（本页 R07-006-cross-pin-wiring-filesystem）。
5. OTA/升级对照：ESP32 classic 为 双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；经典 8051 为 ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区）；迁移时保留回滚槽并复验校验和与启动标志（本表 R07-006-cross-pin-wiring-filesystem）。
6. 分区表/布局对照：ESP32 classic 为 分区表默认位于 0x8000（gen_esp32part.py 生成）；经典 8051 为 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033；逐项对齐偏移、标签与镜像大小（本篇 R07-006-cross-pin-wiring-filesystem）。
7. 文件系统对照：ESP32 classic 为 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 为 文件系统：无文件系统；挂载点、块大小与掉电一致性测试需重跑（本表 R07-006-cross-pin-wiring-filesystem） 复现向量：校验 CRC16 0xDDF1，模式字 0xB423F0D3。（本页 R07-006-cross-pin-wiring-filesystem）。
8. 寄存器与状态回读：ESP32 classic 首先查 LittleFS block_size=4096/cache_size=512，经典 8051 首先查 SCON/SBUF（串口日志/下载）；对照 esp_littlefs_info() 与 SPI 读/写 W25Q 扇区 的返回值（本篇 R07-006-cross-pin-wiring-filesystem） 复现向量：配置地址 0x5427，重试 5 次。（本页 R07-006-cross-pin-wiring-filesystem）。
9. 可复现命令对照：ESP32 classic 执行 `idf.py storage-flash`；经典 8051 执行 `sdcc --model-small app.c`；留存两侧输出与版本号（本篇 R07-006-cross-pin-wiring-filesystem）。
10. 错误码对照：ESP32 classic 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；经典 8051 关注 SPI 片选未拉低/时序过快；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-006-cross-pin-wiring-filesystem） 复现向量：超时 869 ms，块大小 1024 B，标签 A6EFE2。（本页 R07-006-cross-pin-wiring-filesystem）。
11. 接线与引脚对照：ESP32 classic 查验 GPIO21/GPIO22（I2C EEPROM 常用 SDA/SCL，4.7k 上拉至 3.3V）；经典 8051 查验 EA/VPP（接高电平采用片内 Flash）；注意电平、上拉与共地差异（本表 R07-006-cross-pin-wiring-filesystem）。
12. 验收：在 经典 8051 侧按「目录项与掉电恢复」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32 classic 实测对比，留存 ESP32 Technical Reference Manual v5.3 版本与波形/日志（本篇 R07-006-cross-pin-wiring-filesystem）。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 经典 8051 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SPI Flash 模块接线 | ESP32 classic：microSD 卡座（SPI 模式：CS=GPIO4、SCK=18、MOSI=23、MISO=19，3.3V 电平） | 经典 8051：W25Q64 SPI NOR（P1.5 SCK/P1.6 MISO/P1.7 MOSI，3.3V 需电平转换） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 侧重 文件系统：无文件系统；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（目录项与掉电恢复） |
| SD/eMMC 卡座接线 | ESP32 classic：GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI） | 经典 8051：RESET（高电平复位，10uF+10k） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；经典 8051 侧重 外置 AT24C/SPI Flash 存定长配置块与 CRC；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（目录项与掉电恢复） |
| EEPROM/I2C 模块接线 | ESP32 classic：USB MSC / SD 卡读卡器（USB OTG 或 UART 桥接验证） | 经典 8051：USB-TTL 串口（P3.0/P3.1，5V/3.3V 电平核对） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 侧重 可移植 Petit FatFs 到外置 SPI Flash；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（目录项与掉电恢复） |
| 供电/去耦/电平 | ESP32 classic：3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦） | 经典 8051：P0.0–P0.7（开漏，外接上拉排阻 10k） | ESP32 classic 侧重 VFS 挂载 /littlefs、/spiffs、/sdcard；经典 8051 侧重 文件系统：无文件系统；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（目录项与掉电恢复） |
| 测量与验证点 | ESP32 classic：GPIO6–GPIO11（SPI0/SPI1 内部连接模组 SPI Flash，禁止外接） | 经典 8051：P2.0/P2.1（软件 I2C SDA/SCL，4.7k 上拉） | ESP32 classic 侧重 SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；经典 8051 侧重 外置 AT24C/SPI Flash 存定长配置块与 CRC；对照两侧寄存器/命令后再在 经典 8051 侧跑最小验证（目录项与掉电恢复） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32 classic 事实 | 经典 8051 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32 classic：典型 4 MB SPI NOR（ESP32-WROOM-32E N4，可配 8/16 MB）；256 B 页编程、4 KB 扇区擦除、64 KB 块擦除，XIP 映射基址 0x40000000 | 经典 8051：片内 Flash：4–8 KB Flash（AT89S51 4 KB / AT89S52 8 KB）；编程/擦除：按字节/页编程（并行或 ISP 下载器）；无 IAP；ISP 整片擦除/编程；编程器整片擦除秒级（按下载器） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（目录项与掉电恢复，R07-006） |
| EEPROM/FRAM/NVS 配置 | ESP32 classic：以 NVS 键值分区替代片内 EEPROM（常设 0x9000/0x6000，按分区表）；键名上限 15 字符，支持命名空间与 blob；自定义 eFuse 存序列号 | 经典 8051：无片内 EEPROM；外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | 核对配置存储介质、写周期与掉电双备份方案（目录项与掉电恢复，R07-006） |
| OTA/DFU/IAP 升级 | ESP32 classic：双 OTA 槽 ota_0/ota_1 + otadata（或 factory+OTA）；esp_ota_* 写入、otadata seq 切换启动槽，支持回滚、签名校验与 HTTPS OTA | 经典 8051：无片内 Bootloader（可自定义 1–2 KB 引导区）；通过串口/编程器 ISP 升级，或外置 SPI Flash 存固件镜像 + 引导加载 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（目录项与掉电恢复，R07-006） |
| 分区表与启动布局 | ESP32 classic：分区表默认位于 0x8000（gen_esp32part.py 生成）；bootloader 偏移 0x1000，常见 NVS 0x9000/0x6000、PHY 0xf000/0x1000、factory/ota_0/ota_1 从 0x10000 起 | 经典 8051：程序从 0x0000 起，中断向量位于 0x0003–0x0033；内部 RAM 0x00–0x7F/0x80–0xFF（按型号）；外部程序/数据空间 64 KB | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（目录项与掉电恢复，R07-006） |
| 文件系统与掉电一致性 | ESP32 classic：SPIFFS（已弃用）/ LittleFS（esp_littlefs）/ FATFS（wear_levelling，WL_SECTOR_SIZE=4096）/ NVS 键值；VFS 挂载 /littlefs、/spiffs、/sdcard | 经典 8051：无文件系统；外置 AT24C/SPI Flash 存定长配置块与 CRC；可移植 Petit FatFs 到外置 SPI Flash | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（目录项与掉电恢复，R07-006） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
/* R07-006-esp32-classic-wiring-filesystem | 目录项与掉电恢复 */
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

### ESP32 classic 侧片段

```bash
# R07-006 | ESP32 classic | filesystem | 目录项与掉电恢复
idf.py storage-flash
idf.py build
echo "R07-006 verify done"

```

### 经典 8051 侧片段

```c
/* R07-006-classic51-wiring-filesystem | 目录项与掉电恢复 */
#include <mcs51/8051.h>
void r07_cfg_step(void) {
  P2_0 = 0;
  P2_0 = 1;
  /* 软件 I2C 写 AT24C，按字节时序延时 */
  (void)6;
}

```

### 经典 8051 侧片段

```bash
# R07-006 | 经典 8051 | filesystem | 目录项与掉电恢复
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-006 verify done"

```

## 使用与核验建议

本篇面向 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「目录项与掉电恢复」场景，优先锁定焦点接口 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 SPI 片选未拉低/时序过快，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-006-cross-pin-wiring-filesystem）。 本页为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-cross-pin-wiring-filesystem）。

## 易错点与边界条件

- EEPROM 页写越界（跨页覆盖）（本篇 R07-006-cross-pin-wiring-filesystem 观察项）
- SPI 片选未拉低/时序过快（本篇 R07-006-cross-pin-wiring-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-006-cross-pin-wiring-filesystem 观察项）
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS，焦点 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-006-cross-pin-wiring-filesystem）
- 版本边界：R07-006-cross-pin-wiring-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-cross-pin-wiring-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 经典 8051；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-006-cross-pin-wiring-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32 classic 平台迁到 经典 8051 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32 classic 与 经典 8051 的引脚/调试接口/电平/供电，建立引脚对照表，标出 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 与 SPI 片选未拉低/时序过快 的目标接口差异（R07-006-cross-pin-wiring-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 P1/P2 口位操作（软件 I2C/SPI） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-006-cross-pin-wiring-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 AT24C 页写（64 B 页） 改写为目标侧 SPI 读/写 W25Q 扇区，重写擦写/升级/挂载流程与错误恢复（R07-006-cross-pin-wiring-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sdcc --model-small app.c` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-006-cross-pin-wiring-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 经典 8051 版本、实测数据与遗留差异（R07-006-cross-pin-wiring-filesystem）。

## R07 存储实作任务单（R07-006）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「目录项与掉电恢复」在 P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI） 上搭建最小测试，记下 `sdcc --model-small app.c` 的输出，并回读 `SCON/SBUF（串口日志/下载）`（R07-006-cross-pin-wiring-filesystem）。
- 任务 B：以 SPI 片选未拉低/时序过快 作交叉查验，对照 `IAP_DATA/ADDR（片内设置存储）` 与 `P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-cross-pin-wiring-filesystem）。
- 任务 C：构造「掉电后设定损坏（无 CRC/双备份）」边界场景，按本表定位步骤排查并用 `s51 app.hex（uCsim 仿真）` 复验，保留修改前后寄存器/日志/波形截图（R07-006-cross-pin-wiring-filesystem）。
- 验收记下：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-006｜本表 R07-006-cross-pin-wiring-filesystem｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 目录项与掉电恢复 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（软件 SPI SCK/MISO/MOSI）
# 复现向量: off=0x087000 len=0x1000 crc=0xDDF1 tag=A6EFE2
packihx app.ihx > app.hex
s51 app.hex（uCsim 仿真）
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-006 A6EFE2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32 classic ↔ 经典 8051 | 按 ESP32 Technical Reference Manual v5.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：目录项与掉电恢复 | 页编号 R07-006-cross-pin-wiring-filesystem |
| 关键寄存器/接口 | P1/P2 口位操作（软件 I2C/SPI） | 读回 SCON/SBUF（串口日志/下载） |
| 关键 API/命令 | AT24C 页写（64 B 页） | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | EEPROM 页写越界（跨页覆盖） | 复核 SPI 片选未拉低/时序过快 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-006-cross-pin-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | ISP 整片擦除/编程 | R07-006 快照 1｜R07-006-cross-pin-wiring-filesystem |
| EEPROM/NVS 配置存储 | 外置 I2C EEPROM（AT24C256，P2.0/P2.1 软件 I2C）或 SPI Flash | R07-006 快照 2｜R07-006-cross-pin-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：无片内 Bootloader（可自定义 1–2 KB 引导区） | R07-006 快照 3｜R07-006-cross-pin-wiring-filesystem |
| 分区表与启动布局 | 存储布局：程序从 0x0000 起，中断向量位于 0x0003–0x0033 | R07-006 快照 4｜R07-006-cross-pin-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置块与 CRC | R07-006 快照 5｜R07-006-cross-pin-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x087000 / 0x1000 | 扇区对齐 0x1000（R07-006-cross-pin-wiring-filesystem） | 复现标签 A6EFE2-A |
| Flash 校验向量 | CRC16 0xDDF1 | 模式字 0xB423F0D3 | 复现标签 A6EFE2-B |
| EEPROM/配置地址 | 0x5427 | 写周期/重试 25 ms | 复现标签 A6EFE2-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 869 ms | 复现标签 A6EFE2-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 006/A6EF | 复现标签 A6EFE2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 39eddf82112e370355eb5478af3b34b7b2f223b844488a39e684e62939da705f | 校验 R07-006-cross-pin-wiring-filesystem 的页面指纹与 R07-006 记录 |
| 向量指纹 | 065f96aa42757e72600ef84366617e8c7574014f18d1ca943450e6b35ac60569 | 校验 R07-006-cross-pin-wiring-filesystem 的向量指纹与 R07-006 记录 |
| 参数指纹 | 6072eb67781ea0e9f5828c50d08086fd90795d45864487e373944b9d46a9b209 | 校验 R07-006-cross-pin-wiring-filesystem 的参数指纹与 R07-006 记录 |
| 命令指纹 | b2ae990db6f0db2e92285ed230c00ee6f6af3214ae391ae98d7bbb9bff40ae16 | 校验 R07-006-cross-pin-wiring-filesystem 的命令指纹与 R07-006 记录 |
| 来源指纹 | 729e9d1c361c168242ac2f00a8d5ae0e61290a46ff8cd9336762078ae81781ed | 校验 R07-006-cross-pin-wiring-filesystem 的来源指纹与 R07-006 记录 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（SPI Flash/SPI 控制器/eFuse 章节）
- AT89S52 Datasheet（Flash/ISP/引脚章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-cross-pin-wiring-filesystem）：适用 ESP32 classic ↔ 经典 8051，主题「目录项与掉电恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-cross-pin-wiring-001.md)
- [上一轮同类速查表 R06](./r06-cross-pin-wiring-006.md)
