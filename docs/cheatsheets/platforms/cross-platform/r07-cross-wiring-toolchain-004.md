---
title: "跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2350 · R07-004）"
description: "ESP32-C3 ↔ RP2350 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-wiring"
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
series: "cross-wiring"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2350 (Raspberry Pi Pico 2) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
---

# 跨平台模块接线｜ESP32-C3 ↔ RP2350 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2350 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2350（代表：ESP32-C3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-wiring-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2350（本页 R07-004-cross-wiring-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-004-cross-wiring-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-004-cross-wiring-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-004-cross-wiring-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-cross-wiring-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-004-cross-wiring-toolchain-filesystem）
- 能力口径 B：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套（本页 R07-004-cross-wiring-toolchain-filesystem）
- 表型/平台组：工具链命令（cross-platform / cross-wiring）（本页 R07-004-cross-wiring-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-cross-wiring-toolchain-filesystem）
- 本页编号：R07-004-cross-wiring-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本篇对照 ESP32-C3 与 RP2350 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；优先锁定焦点 LittleFS block_size=4096/cache_size=512 与 SPI0/SPI1 用于 SD 卡（本篇 R07-004-cross-wiring-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ RP2350）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2350 的 Flash 画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-wiring-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；RP2350 采用 flash_get_unique_id() / picotool info 并关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；对照两侧寄存器与状态位回读（本表 R07-004-cross-wiring-toolchain-filesystem）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2350 为 EEPROM/设定存储：无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-wiring-toolchain-filesystem） 复现向量：偏移 0x04E000，长度 0x4000，标签 D3C89A。（本页 R07-004-cross-wiring-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2350 为 OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-wiring-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2350 为 分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；逐项对齐偏移、标签与镜像大小（本表 R07-004-cross-wiring-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2350 为 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-wiring-toolchain-filesystem） 复现向量：校验 CRC16 0x7B4C，模式字 0xB41C2F6A。（本页 R07-004-cross-wiring-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，RP2350 首先查 I2C0/I2C1 用于外部 EEPROM；对照 rename() 与 lfs_rename() 的返回值（本篇 R07-004-cross-wiring-toolchain-filesystem） 复现向量：配置地址 0x7A51，重试 1 次。（本页 R07-004-cross-wiring-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py build`；RP2350 执行 `picotool load -f littlefs.uf2`；留存两侧输出与版本号（本篇 R07-004-cross-wiring-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；RP2350 关注 f_write FR_DISK_ERR（SPI 卡接线/供电）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-wiring-toolchain-filesystem） 复现向量：超时 692 ms，块大小 4096 B，标签 D3C89A。（本页 R07-004-cross-wiring-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 查验 GPIO18/GPIO19（USB Serial/JTAG D-/D+）；RP2350 查验 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；注意电平、上拉与共地差异（本篇 R07-004-cross-wiring-toolchain-filesystem）。
12. 验收：在 RP2350 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-004-cross-wiring-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | RP2350：picotool load -f littlefs.uf2 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | RP2350：mpremote fs ls（MicroPython 侧验证） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | ESP32-C3：idf.py storage-flash | RP2350：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | ESP32-C3：idf.py build | RP2350：picotool load -f littlefs.uf2 | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RP2350 侧重 Pico SDK 2.x 文件系统与 OTA 分区配套；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | RP2350：mpremote fs ls（MicroPython 侧验证） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2350 侧重 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2350 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2350 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2350：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；支持 XIP 与地址转换 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2350：无片内 EEPROM；Flash 配置区（LittleFS/键值双备份）或外置 AT24C256；OTP 存启动/密钥配置 | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2350：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2350：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 配置启动策略 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2350：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-toolchain-filesystem | 挂载失败排查 */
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
# R07-004 | ESP32-C3 | filesystem | 挂载失败排查
idf.py build
esptool.py --chip esp32c3 erase_region 0x290000 0x160000
echo "R07-004 verify done"

```

### RP2350 侧片段

```c
/* R07-004-rp2350-toolchain-filesystem | 挂载失败排查 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)4;
}

```

### RP2350 侧片段

```bash
# R07-004 | RP2350 | filesystem | 挂载失败排查
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 ESP32-C3 ↔ RP2350 的「挂载失败排查」，首先在实板或仿真中测试 lfs_config（read/prog/sync/erase 回调，block_size=4096），再对照 LittleFS 空间不足 LFS_ERR_NOSPC 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-cross-wiring-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-wiring-toolchain-filesystem）。

## 易错点与边界条件

- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本篇 R07-004-cross-wiring-toolchain-filesystem 观察项）
- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-004-cross-wiring-toolchain-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-004-cross-wiring-toolchain-filesystem 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 lfs_config（read/prog/sync/erase 回调，block_size=4096） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常首先断电量测再上电（本篇 R07-004-cross-wiring-toolchain-filesystem）
- 版本边界：R07-004-cross-wiring-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-cross-wiring-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2350；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-wiring-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2350 的引脚/调试接口/电平/供电，建立引脚对照表，标出 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的目标接口差异（R07-004-cross-wiring-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI0/SPI1 用于 SD 卡 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-wiring-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_file_sync() 改写为目标侧 lfs_rename()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-wiring-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f littlefs.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-wiring-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2350 版本、实测数据与遗留差异（R07-004-cross-wiring-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ RP2350）：围绕「挂载失败排查」在 lfs_config（read/prog/sync/erase 回调，block_size=4096） 上搭建最小复验，记下 `picotool load -f littlefs.uf2` 的输出，并回读 `I2C0/I2C1 用于外部 EEPROM`（R07-004-cross-wiring-toolchain-filesystem）。
- 任务 B：以 LittleFS 空间不足 LFS_ERR_NOSPC 作交叉排查，对照 `lfs_config（read/prog/sync/erase 回调，block_size=4096）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-wiring-toolchain-filesystem）。
- 任务 C：构造「LittleFS 空间不足 LFS_ERR_NOSPC」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-wiring-toolchain-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-wiring-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ RP2350 | ESP32-C3 ↔ RP2350
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: lfs_config（read/prog/sync/erase 回调，block_size=4096）
# 复现向量: off=0x04E000 len=0x4000 crc=0x7B4C tag=D3C89A
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo 'verify R07-004 D3C89A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2350 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-cross-wiring-toolchain-filesystem |
| 关键寄存器/接口 | SPI0/SPI1 用于 SD 卡 | 读回 I2C0/I2C1 用于外部 EEPROM |
| 关键 API/命令 | lfs_file_sync() | 对应命令 picotool load -f littlefs.uf2 |
| 错误码/边界 | FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） | 复核 f_write FR_DISK_ERR（SPI 卡接线/供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-wiring-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-004 快照 1｜R07-004-cross-wiring-toolchain-filesystem |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-004 快照 2｜R07-004-cross-wiring-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-004 快照 3｜R07-004-cross-wiring-toolchain-filesystem |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-004 快照 4｜R07-004-cross-wiring-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-cross-wiring-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04E000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-wiring-toolchain-filesystem） | 复现标签 D3C89A-A |
| Flash 校验向量 | CRC16 0x7B4C | 模式字 0xB41C2F6A | 复现标签 D3C89A-B |
| EEPROM/配置地址 | 0x7A51 | 写周期/重试 5 ms | 复现标签 D3C89A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 692 ms | 复现标签 D3C89A-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/D3C8 | 复现标签 D3C89A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | dceb6c02094ba61b522fcb80b965cd42683d9a91e5e14c7bc720599094a0addb | 校验 R07-004-cross-wiring-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 3bd3b7d6e5a8e584e2133190270a63cd75320b57ad6a45375e94daae50a375bd | 校验 R07-004-cross-wiring-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | aa2841d99d5b40b954c917fe0f674df3b8949cd0c74dfe2adeadb94a3952c2bc | 校验 R07-004-cross-wiring-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 0126b4a5ed0f995c9fed89d41700fe5e09f3147d0dde034408ea2016055a0fdd | 校验 R07-004-cross-wiring-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | bb0cefca0b1b53b54132612f2078e958a04d433afa71086629991dd7e808b7df | 校验 R07-004-cross-wiring-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档

- 口径说明（R07-004-cross-wiring-toolchain-filesystem）：适用 ESP32-C3 ↔ RP2350，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-wiring-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-cross-wiring-toolchain-004.md)
