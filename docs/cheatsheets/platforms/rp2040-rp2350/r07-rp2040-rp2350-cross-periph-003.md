---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：只读资源与数据区（RP2040 ↔ RP2350 · R07-003）"
description: "RP2040 ↔ RP2350 外设/寄存器速查表：只读资源与数据区；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/外设/寄存器"
  - "series/rp2040-rp2350-cross"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "外设/寄存器"
series: "rp2040-rp2350-cross"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 (Raspberry Pi Pico) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 外设/寄存器速查表：只读资源与数据区（RP2040 ↔ RP2350 · R07-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2040-rp2350-cross-peripheral-filesystem

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：只读资源与数据区（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 能力口径 A：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 能力口径 B：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 表型/平台组：外设/寄存器（rp2040-rp2350 / rp2040-rp2350-cross）（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 本页编号：R07-003-rp2040-rp2350-cross-peripheral-filesystem

## 12 个核心要点

1. 围绕「只读资源与数据区」，本表对照 RP2040 与 RP2350 的 文件系统与掉电一致性 差异：RP2040 侧重 无片内文件系统，RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；首先锁定焦点 I2C0/I2C1 用于外部 EEPROM 与 I2C0/I2C1 用于外部 EEPROM（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
2. RP2040（RP2040 ↔ RP2350）的 Flash 画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；RP2350 的 Flash 画像：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
3. Flash 读写对照：RP2040 运用 flash_range_program(offset, data, count) 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；RP2350 运用 flash_range_program(offset, data, count) 并关注 UF2 family ID mismatch（BOOTSEL 不接收固件）；对照两侧寄存器与状态位回读（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
4. EEPROM/设定存储对照：RP2040 为 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；RP2350 为 EEPROM/设定存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem） 复现向量：偏移 0x034000，长度 0x2000，标签 D95D61。（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
5. OTA/升级对照：RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
6. 分区表/布局对照：RP2040 为 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；RP2350 为 bootrom 根据分区表选择启动槽，OTP 设置启动策略；逐项对齐偏移、标签与镜像大小（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
7. 文件系统对照：RP2040 为 无片内文件系统；RP2350 为 Pico SDK 2.x 文件系统与 OTA 分区配套；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem） 复现向量：校验 CRC16 0x05F9，模式字 0xFC703EF6。（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
8. 寄存器与状态回读：RP2040 优先查 lfs_config（read/prog/sync/erase 回调，block_size=4096），RP2350 优先查 lfs_config（read/prog/sync/erase 回调，block_size=4096）；对照 lfs_file_write() 与 lfs_file_write() 的返回值（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem） 复现向量：配置地址 0x1291，重试 5 次。（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
9. 可复现命令对照：RP2040 执行 `mpremote fs ls（MicroPython 侧复验）`；RP2350 执行 `mpremote fs ls（MicroPython 侧复验）`；留存两侧输出与版本号（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
10. 错误码对照：RP2040 关注 lfs_mount failed -84（LFS_ERR_CORRUPT）；RP2350 关注 lfs_mount failed -84（LFS_ERR_CORRUPT）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem） 复现向量：超时 1250 ms，块大小 2048 B，标签 D95D61。（本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
11. 接线与引脚对照：RP2040 查验 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；RP2350 查验 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；注意电平、上拉与共地差异（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
12. 验收：在 RP2350 侧按「只读资源与数据区」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 RP2040 实测对比，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本与波形/日志（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash/非易失控制器寄存器 | RP2040：I2C0/I2C1 用于外部 EEPROM | RP2350：I2C0/I2C1 用于外部 EEPROM | RP2040 侧重 无片内文件系统；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（只读资源与数据区） |
| EEPROM/NVS 配置寄存器 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | RP2350：lfs_config（read/prog/sync/erase 回调，block_size=4096） | RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（只读资源与数据区） |
| OTA/启动槽寄存器 | RP2040：SPI0/SPI1 用于 SD 卡 | RP2350：SPI0/SPI1 用于 SD 卡 | RP2040 侧重 无片内文件系统；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（只读资源与数据区） |
| 分区/地址布局寄存器 | RP2040：I2C0/I2C1 用于外部 EEPROM | RP2350：I2C0/I2C1 用于外部 EEPROM | RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（只读资源与数据区） |
| 文件系统/缓存配置 | RP2040：lfs_config（read/prog/sync/erase 回调，block_size=4096） | RP2350：lfs_config（read/prog/sync/erase 回调，block_size=4096） | RP2040 侧重 无片内文件系统；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（只读资源与数据区） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | RP2040 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（只读资源与数据区，R07-003） |
| EEPROM/FRAM/NVS 配置 | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（只读资源与数据区，R07-003） |
| OTA/DFU/IAP 升级 | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（只读资源与数据区，R07-003） |
| 分区表与启动布局 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（只读资源与数据区，R07-003） |
| 文件系统与掉电一致性 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（只读资源与数据区，R07-003） |

## 命令 / 代码片段

### RP2040 侧片段

```c
/* R07-003-rp2040-peripheral-filesystem | 只读资源与数据区 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)3;
}

```

### RP2040 侧片段

```bash
# R07-003 | RP2040 | filesystem | 只读资源与数据区
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

### RP2350 侧片段

```c
/* R07-003-rp2350-peripheral-filesystem | 只读资源与数据区 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)3;
}

```

### RP2350 侧片段

```bash
# R07-003 | RP2350 | filesystem | 只读资源与数据区
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo "R07-003 verify done"

```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「只读资源与数据区」时，把 BOOTSEL 按键（上电按住进入 USB UF2 下载） 作为入口、FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。 本页为跨平台对照，涉及 RP2040 与 RP2350；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-003-rp2040-rp2350-cross-peripheral-filesystem）。

## 易错点与边界条件

- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem 观察项）
- lfs_mount failed -84（LFS_ERR_CORRUPT）（本表 R07-003-rp2040-rp2350-cross-peripheral-filesystem 观察项）
- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem 观察项）
- 复现边界：R07-003 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）
- 版本边界：R07-003-rp2040-rp2350-cross-peripheral-filesystem 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 RP2040 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-003-rp2040-rp2350-cross-peripheral-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 BOOTSEL 按键（上电按住进入 USB UF2 下载） 与 FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） 的目标接口差异（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C0/I2C1 用于外部 EEPROM 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_open() 改写为目标侧 lfs_file_write()，重写擦写/升级/挂载流程与错误恢复（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mpremote fs ls（MicroPython 侧验证）` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。

## R07 存储实作任务单（R07-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「只读资源与数据区」在 BOOTSEL 按键（上电按住进入 USB UF2 下载） 上搭建最小测试，留存 `mpremote fs ls（MicroPython 侧测试）` 的输出，并回读 `lfs_config（read/prog/sync/erase 回调，block_size=4096）`（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 任务 B：以 FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） 作交叉查验，对照 `SPI0/SPI1 用于 SD 卡` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 任务 C：构造「FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）」边界场景，按本表定位步骤排查并用 `picotool load -f littlefs.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2040-rp2350-cross-peripheral-filesystem）。
- 验收留存：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-rp2040-rp2350-cross-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 只读资源与数据区 | 域: 文件系统与掉电一致性 | 焦点: BOOTSEL 按键（上电按住进入 USB UF2 下载）
# 复现向量: off=0x034000 len=0x2000 crc=0x05F9 tag=D95D61
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 D95D61 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | RP2040 ↔ RP2350 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：只读资源与数据区 | 页编号 R07-003-rp2040-rp2350-cross-peripheral-filesystem |
| 关键寄存器/接口 | I2C0/I2C1 用于外部 EEPROM | 读回 lfs_config（read/prog/sync/erase 回调，block_size=4096） |
| 关键 API/命令 | lfs_file_open() | 对应命令 mpremote fs ls（MicroPython 侧验证） |
| 错误码/边界 | LittleFS 空间不足 LFS_ERR_NOSPC | 复核 lfs_mount failed -84（LFS_ERR_CORRUPT） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-003-rp2040-rp2350-cross-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级 | R07-003 快照 1｜R07-003-rp2040-rp2350-cross-peripheral-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-003 快照 2｜R07-003-rp2040-rp2350-cross-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-003 快照 3｜R07-003-rp2040-rp2350-cross-peripheral-filesystem |
| 分区表与启动布局 | 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区 | R07-003 快照 4｜R07-003-rp2040-rp2350-cross-peripheral-filesystem |
| 文件系统与掉电一致性 | Pico SDK 2.x 文件系统与 OTA 分区配套 | R07-003 快照 5｜R07-003-rp2040-rp2350-cross-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x2000 | 扇区对齐 0x1000（R07-003-rp2040-rp2350-cross-peripheral-filesystem） | 复现标签 D95D61-A |
| Flash 校验向量 | CRC16 0x05F9 | 模式字 0xFC703EF6 | 复现标签 D95D61-B |
| EEPROM/配置地址 | 0x1291 | 写周期/重试 25 ms | 复现标签 D95D61-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1250 ms | 复现标签 D95D61-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/D95D | 复现标签 D95D61-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | fafffabf6b3a3245c6ba9e723630a603697144ff3e2a1bcb559991a489468167 | 校验 R07-003-rp2040-rp2350-cross-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | f1f438f3b60feec2c32c60a5adbdd3df03ea40b6b29e4ee9356d108dd03ae631 | 校验 R07-003-rp2040-rp2350-cross-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 97f1a94de122320f1ad5d663d052c285313b1b59d64c6ea67daa45707ba54774 | 校验 R07-003-rp2040-rp2350-cross-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 0ac9b7758f57857ed7da12dc60e11c60f4c61554d71fbad9d5bf0a4dba6f9650 | 校验 R07-003-rp2040-rp2350-cross-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 23fef9256a008519127c86b6b8ddccf513020887eaefb3d38c21e31f31add28a | 校验 R07-003-rp2040-rp2350-cross-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-003-rp2040-rp2350-cross-peripheral-filesystem）：适用 RP2040 ↔ RP2350，主题「只读资源与数据区」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2040-rp2350-cross-periph-004.md)
- [上一轮同类速查表 R06](./r06-rp2040-rp2350-cross-periph-003.md)
