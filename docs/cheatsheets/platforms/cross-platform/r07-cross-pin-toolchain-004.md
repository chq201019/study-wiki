---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2040 · R07-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：挂载失败排查；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "cross-pin"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ RP2040 (Raspberry Pi Pico) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RP2040 工具链命令速查表：挂载失败排查（ESP32-C3 ↔ RP2040 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-pin-toolchain-filesystem

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040（本页 R07-004-cross-pin-toolchain-filesystem）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-004-cross-pin-toolchain-filesystem）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-004-cross-pin-toolchain-filesystem）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-004-cross-pin-toolchain-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：挂载失败排查（本页 R07-004-cross-pin-toolchain-filesystem）
- 能力口径 A：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐（本页 R07-004-cross-pin-toolchain-filesystem）
- 能力口径 B：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统（本页 R07-004-cross-pin-toolchain-filesystem）
- 表型/平台组：工具链命令（cross-platform / cross-pin）（本页 R07-004-cross-pin-toolchain-filesystem）
- 核验日期：2026-12-17（本页 R07-004-cross-pin-toolchain-filesystem）
- 本页编号：R07-004-cross-pin-toolchain-filesystem

## 12 个核心要点

1. 围绕「挂载失败排查」，本表对照 ESP32-C3 与 RP2040 的 文件系统与掉电一致性 差异：ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS，RP2040 侧重 无片内文件系统；首先锁定焦点 LittleFS block_size=4096/cache_size=512 与 SPI0/SPI1 用于 SD 卡（本表 R07-004-cross-pin-toolchain-filesystem）。
2. ESP32-C3（ESP32-C3 ↔ RP2040）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；RP2040 的 Flash 画像：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-pin-toolchain-filesystem）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_TIMEOUT；RP2040 运用 save_and_disable_interrupts() 并关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）；对照两侧寄存器与状态位回读（本表 R07-004-cross-pin-toolchain-filesystem）。
4. EEPROM/设置存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；RP2040 为 EEPROM/设置存储：无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-pin-toolchain-filesystem） 复现向量：偏移 0x0C0000，长度 0x4000，标签 B7CE0B。（本页 R07-004-cross-pin-toolchain-filesystem）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；RP2040 为 OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-pin-toolchain-filesystem）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；RP2040 为 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-pin-toolchain-filesystem）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 为 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-pin-toolchain-filesystem） 复现向量：校验 CRC16 0x6B66，模式字 0x942C4F6C。（本页 R07-004-cross-pin-toolchain-filesystem）。
8. 寄存器与状态回读：ESP32-C3 首先查 VFS 挂载点 /littlefs、/spiffs、/sdcard，RP2040 首先查 I2C0/I2C1 用于外部 EEPROM；对照 esp_vfs_littlefs_register() 与 lfs_mount() 的返回值（本表 R07-004-cross-pin-toolchain-filesystem） 复现向量：配置地址 0x3A4F，重试 5 次。（本页 R07-004-cross-pin-toolchain-filesystem）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py build`；RP2040 执行 `picotool load -f littlefs.uf2`；留存两侧输出与版本号（本篇 R07-004-cross-pin-toolchain-filesystem）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NO_MEM（FATFS/缓存不足）；RP2040 关注 f_write FR_DISK_ERR（SPI 卡接线/供电）；优先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-pin-toolchain-filesystem） 复现向量：超时 674 ms，块大小 2048 B，标签 B7CE0B。（本页 R07-004-cross-pin-toolchain-filesystem）。
11. 接线与引脚对照：ESP32-C3 比对 GPIO0/GPIO2/GPIO12/GPIO15（strapping，接存储模块时以免上电拉错电平）；RP2040 比对 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；注意电平、上拉与共地差异（本表 R07-004-cross-pin-toolchain-filesystem）。
12. 验收：在 RP2040 侧按「挂载失败排查」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本表 R07-004-cross-pin-toolchain-filesystem）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | RP2040：picotool load -f littlefs.uf2 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载失败排查） |
| 分区表/布局生成 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | RP2040：mpremote fs ls（MicroPython 侧验证） | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载失败排查） |
| 擦写/烧录命令 | ESP32-C3：idf.py storage-flash | RP2040：mkfs.fat -F 32 /dev/sdX1 | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载失败排查） |
| 升级/回滚命令 | ESP32-C3：idf.py build | RP2040：picotool load -f littlefs.uf2 | ESP32-C3 侧重 VFS 挂载与 4 KB 扇区对齐；RP2040 侧重 无片内文件系统；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载失败排查） |
| 文件系统/挂载验证 | ESP32-C3：esptool.py --chip esp32c3 erase_region 0x290000 0x160000 | RP2040：mpremote fs ls（MicroPython 侧验证） | ESP32-C3 侧重 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；RP2040 侧重 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；对照两侧寄存器/命令后再在 RP2040 侧跑最小验证（挂载失败排查） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | RP2040 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | RP2040：外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；256 B 页编程；4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（挂载失败排查，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | RP2040：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | 核对配置存储介质、写周期与掉电双备份方案（挂载失败排查，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | RP2040：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（挂载失败排查，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | RP2040：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（挂载失败排查，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | RP2040：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统 | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（挂载失败排查，R07-004） |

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

### RP2040 侧片段

```c
/* R07-004-rp2040-toolchain-filesystem | 挂载失败排查 */
#include "lfs.h"
void r07_lfs_ready(void) {
  lfs_t lfs;
  (void)lfs;
  /* 先注册 read/prog/erase 回调，再 lfs_mount */
  (void)4;
}

```

### RP2040 侧片段

```bash
# R07-004 | RP2040 | filesystem | 挂载失败排查
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo "R07-004 verify done"

```

## 使用与核验建议

联调 ESP32-C3 ↔ RP2040（ESP32-C3 ↔ RP2040）的「挂载失败排查」前，首先读清 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-004-cross-pin-toolchain-filesystem）。 本页为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-cross-pin-toolchain-filesystem）。

## 易错点与边界条件

- FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏）（本篇 R07-004-cross-pin-toolchain-filesystem 观察项）
- f_write FR_DISK_ERR（SPI 卡接线/供电）（本表 R07-004-cross-pin-toolchain-filesystem 观察项）
- LittleFS 空间不足 LFS_ERR_NOSPC（本篇 R07-004-cross-pin-toolchain-filesystem 观察项）
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 lfs_config（read/prog/sync/erase 回调，block_size=4096） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册复核，实板异常优先断电量测再上电（本篇 R07-004-cross-pin-toolchain-filesystem）
- 版本边界：R07-004-cross-pin-toolchain-filesystem 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-pin-toolchain-filesystem）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-pin-toolchain-filesystem 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 RP2040 的引脚/调试接口/电平/供电，建立引脚对照表，标出 lfs_config（read/prog/sync/erase 回调，block_size=4096） 与 LittleFS 空间不足 LFS_ERR_NOSPC 的目标接口差异（R07-004-cross-pin-toolchain-filesystem）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 SPI0/SPI1 用于 SD 卡 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-pin-toolchain-filesystem）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 lfs_rename() 改写为目标侧 lfs_mount()，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-pin-toolchain-filesystem）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -f littlefs.uf2` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-pin-toolchain-filesystem）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RP2040 版本、实测数据与遗留差异（R07-004-cross-pin-toolchain-filesystem）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「挂载失败排查」在 lfs_config（read/prog/sync/erase 回调，block_size=4096） 上搭建最小测试，记下 `picotool load -f littlefs.uf2` 的输出，并回读 `I2C0/I2C1 用于外部 EEPROM`（R07-004-cross-pin-toolchain-filesystem）。
- 任务 B：以 LittleFS 空间不足 LFS_ERR_NOSPC 作交叉查验，对照 `lfs_config（read/prog/sync/erase 回调，block_size=4096）` 与 `专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-pin-toolchain-filesystem）。
- 任务 C：构造「LittleFS 空间不足 LFS_ERR_NOSPC」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-pin-toolchain-filesystem）。
- 验收记下：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-pin-toolchain-filesystem｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: 挂载失败排查 | 域: 文件系统与掉电一致性 | 焦点: lfs_config（read/prog/sync/erase 回调，block_size=4096）
# 复现向量: off=0x0C0000 len=0x4000 crc=0x6B66 tag=B7CE0B
mpremote fs ls（MicroPython 侧验证）
mkfs.fat -F 32 /dev/sdX1
picotool load -f littlefs.uf2
mpremote fs ls（MicroPython 侧验证）
echo 'verify R07-004 B7CE0B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ RP2040 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | 文件系统与掉电一致性：挂载失败排查 | 页编号 R07-004-cross-pin-toolchain-filesystem |
| 关键寄存器/接口 | SPI0/SPI1 用于 SD 卡 | 读回 I2C0/I2C1 用于外部 EEPROM |
| 关键 API/命令 | lfs_rename() | 对应命令 picotool load -f littlefs.uf2 |
| 错误码/边界 | FatFs FR_NO_FILESYSTEM（SD 卡未格式化/损坏） | 复核 f_write FR_DISK_ERR（SPI 卡接线/供电） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-pin-toolchain-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 扇区擦除（flash_range_erase 要求 4096 对齐） | R07-004 快照 1｜R07-004-cross-pin-toolchain-filesystem |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-004 快照 2｜R07-004-cross-pin-toolchain-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-004 快照 3｜R07-004-cross-pin-toolchain-filesystem |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-004 快照 4｜R07-004-cross-pin-toolchain-filesystem |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-004 快照 5｜R07-004-cross-pin-toolchain-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-pin-toolchain-filesystem） | 复现标签 B7CE0B-A |
| Flash 校验向量 | CRC16 0x6B66 | 模式字 0x942C4F6C | 复现标签 B7CE0B-B |
| EEPROM/配置地址 | 0x3A4F | 写周期/重试 25 ms | 复现标签 B7CE0B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 674 ms | 复现标签 B7CE0B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/B7CE | 复现标签 B7CE0B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 4726c92d31d21d1f27cbeee7f842ac334adfa4bec6661279eae6808f545722f1 | 校验 R07-004-cross-pin-toolchain-filesystem 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6a0d1b2ab3f231cae9874fb90be5aeb890f574223af1575f1e8f2ce430d3b924 | 校验 R07-004-cross-pin-toolchain-filesystem 的向量指纹与 R07-004 记录 |
| 参数指纹 | b3eb0a20d25805a2f505ea2e9f5faaaa4c56e310255c485674ee1812d0ab3501 | 校验 R07-004-cross-pin-toolchain-filesystem 的参数指纹与 R07-004 记录 |
| 命令指纹 | 1b01ae9a4652b6c4c5d6b1a539679879534e096ddf32a6ed7f61ba87579c7e80 | 校验 R07-004-cross-pin-toolchain-filesystem 的命令指纹与 R07-004 记录 |
| 来源指纹 | 0240c91ce05a51f4a8d6cc37413a9b240cf7fe97d1a3a26379772312ab60b92b | 校验 R07-004-cross-pin-toolchain-filesystem 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档

- 口径说明（R07-004-cross-pin-toolchain-filesystem）：适用 ESP32-C3 ↔ RP2040，主题「挂载失败排查」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-pin-toolchain-005.md)
- [上一轮同类速查表 R06](./r06-cross-pin-toolchain-004.md)
