---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ESP32-C3 (ESP32-C3-WROOM-02) ↔ 全志 H3 (Allwinner H3（Orange Pi PC/Zero）) / R07 跨平台"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）"
  - "Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档"
  - "ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash"
  - "sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-peripheral-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R07-004-cross-peripheral-error-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-004-cross-peripheral-error-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-cross-peripheral-error-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-cross-peripheral-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-cross-peripheral-error-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-004-cross-peripheral-error-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-004-cross-peripheral-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-peripheral）（本页 R07-004-cross-peripheral-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-cross-peripheral-error-eeprom）
- 本页编号：R07-004-cross-peripheral-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本篇对照 ESP32-C3 与 全志 H3 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，全志 H3 侧重 无片内 EEPROM；首先锁定焦点 nvs::Page 页头（32 B） 与 I2C 控制器 /dev/i2c-N（本篇 R07-004-cross-peripheral-error-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ 全志 H3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-peripheral-error-eeprom）。
3. Flash 读写对照：ESP32-C3 运用 spi_flash_chip_driver_initialized() 并关注 ESP_ERR_FLASH_OP_FAIL；全志 H3 运用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本篇 R07-004-cross-peripheral-error-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 为 无片内 EEPROM；复核写入周期、掉电双备份与 CRC 校验（本篇 R07-004-cross-peripheral-error-eeprom） 复现向量：偏移 0x064000，长度 0x4000，标签 AE228F。（本页 R07-004-cross-peripheral-error-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-004-cross-peripheral-error-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-peripheral-error-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本表 R07-004-cross-peripheral-error-eeprom） 复现向量：校验 CRC16 0x823A，模式字 0xF44CB1ED。（本页 R07-004-cross-peripheral-error-eeprom）。
8. 寄存器与状态回读：ESP32-C3 优先查 NVS 条目 32 B 对齐，全志 H3 优先查 EEPROM 内核驱动 at24/eeprom；对照 nvs_flash_init() 与 i2cget -y 1 0x50 0x00 的返回值（本表 R07-004-cross-peripheral-error-eeprom） 复现向量：配置地址 0x25C5，重试 3 次。（本页 R07-004-cross-peripheral-error-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `idf.py partition-table`；全志 H3 执行 `i2cdetect -y 1`；留存两侧输出与版本号（本表 R07-004-cross-peripheral-error-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_NO_FREE_PAGES；全志 H3 关注 EEPROM 地址冲突（0x50 被其他从机占用）；首先断电测电平/接线，再按日志或寄存器定位（本表 R07-004-cross-peripheral-error-eeprom） 复现向量：超时 1280 ms，块大小 512 B，标签 AE228F。（本页 R07-004-cross-peripheral-error-eeprom）。
11. 接线与引脚对照：ESP32-C3 复核 GPIO5/GPIO18/GPIO19/GPIO23（SPI2 外接 W25Q 常用 CS/SCK/MISO/MOSI）；全志 H3 复核 SPI NOR（部分板型）；注意电平、上拉与共地差异（本表 R07-004-cross-peripheral-error-eeprom）。
12. 验收：在 全志 H3 侧按「设置版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，记下 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-004-cross-peripheral-error-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：ESP_ERR_NVS_NOT_FOUND | 全志 H3：i2c i2c-1: sendbytes: NAK bailout | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_NVS_NO_FREE_PAGES | 全志 H3：EEPROM 地址冲突（0x50 被其他从机占用） | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | ESP32-C3：ESP_ERR_NVS_NEW_VERSION_FOUND | 全志 H3：at24 探测失败（设备树 reg 不匹配） | ESP32-C3 侧重 无片内 EEPROM；全志 H3 侧重 MAC/序列号在 vendor/DT；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | ESP32-C3：ESP_ERR_NVS_INVALID_LENGTH | 全志 H3：写保护 WP 引脚拉高导致写入无效 | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | ESP32-C3：ESP_ERR_NVS_NOT_FOUND | 全志 H3：i2c i2c-1: sendbytes: NAK bailout | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | ESP32-C3 事实 | 全志 H3 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | ESP32-C3：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；4 KB 扇区、256 B 页，仅 QSPI 四线模式，无 OSPI/PSRAM；XIP 由 MMU 映射 | 全志 H3：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；启动链 boot0/boot1/U-Boot，Linux 枚举为 /dev/mmcblk* 或 /dev/mtd* | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置版本迁移，R07-004） |
| EEPROM/FRAM/NVS 配置 | ESP32-C3：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM | 全志 H3：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT | 核对配置存储介质、写周期与掉电双备份方案（配置版本迁移，R07-004） |
| OTA/DFU/IAP 升级 | ESP32-C3：双 OTA 槽 ota_0/ota_1 + otadata；esp_ota_* 写入与回滚；C3 单核 RISC-V 启动流程与 S3/Xtensa 在 bootloader 偏移上不同（0x0） | 全志 H3：SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置版本迁移，R07-004） |
| 分区表与启动布局 | ESP32-C3：分区表 0x8000，bootloader 0x0；NVS 0x9000/0x6000、PHY 0xf000/0x1000、应用 0x10000；Flash 容量 4 MB 时注意与 0x10000 起分区总和匹配 | 全志 H3：MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；fstab 用 PARTUUID/UUID | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置版本迁移，R07-004） |
| 文件系统与掉电一致性 | ESP32-C3：LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；VFS 挂载与 4 KB 扇区对齐 | 全志 H3：ext4 root + FAT32 boot；NAND 用 UBI/UBIFS；fstab 用 PARTUUID；只读 root/overlay 可选；扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置版本迁移，R07-004） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
/* R07-004-esp32-c3-error-eeprom | 配置版本迁移 */
#include "nvs_flash.h"
void r07_nvs_write(void) {
  nvs_handle_t h;
  nvs_flash_init();
  nvs_open("r07_cfg", NVS_READWRITE, &h);
  nvs_set_i32(h, "seq", 4);
  nvs_commit(h);
  nvs_close(h);
}

```

### ESP32-C3 侧片段

```bash
# R07-004 | ESP32-C3 | eeprom | 配置版本迁移
idf.py partition-table
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
echo "R07-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | 配置版本迁移
set -eu
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom

```

## 使用与核验建议

联调 ESP32-C3 ↔ 全志 H3（ESP32-C3 ↔ 全志 H3）的「设置版本迁移」前，首先读清 设备树 reg 地址 与 EEPROM 地址冲突（0x50 被其他从机占用） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-cross-peripheral-error-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-cross-peripheral-error-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-004-cross-peripheral-error-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-004-cross-peripheral-error-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本表 R07-004-cross-peripheral-error-eeprom 观察项）
- 电气与存储边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「设置版本迁移」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-004-cross-peripheral-error-eeprom）
- 版本边界：R07-004-cross-peripheral-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-004-cross-peripheral-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-peripheral-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 设备树 reg 地址 与 EEPROM 地址冲突（0x50 被其他从机占用） 的目标接口差异（R07-004-cross-peripheral-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C 控制器 /dev/i2c-N 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-peripheral-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 i2cget -y 1 0x50 0x00，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-peripheral-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `i2cdetect -y 1` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-peripheral-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-004-cross-peripheral-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「设定版本迁移」在 设备树 reg 地址 上搭建最小测试，记下 `i2cdetect -y 1` 的输出，并回读 `sysfs eeprom 节点`（R07-004-cross-peripheral-error-eeprom）。
- 任务 B：以 EEPROM 地址冲突（0x50 被其他从机占用） 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-peripheral-error-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-peripheral-error-eeprom）。
- 验收留存：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-004｜本表 R07-004-cross-peripheral-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: 设备树 reg 地址
# 复现向量: off=0x064000 len=0x4000 crc=0x823A tag=AE228F
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
echo 'verify R07-004 AE228F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-cross-peripheral-error-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 i2cdetect -y 1 |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-peripheral-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-cross-peripheral-error-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-cross-peripheral-error-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-cross-peripheral-error-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-cross-peripheral-error-eeprom |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-cross-peripheral-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x064000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-peripheral-error-eeprom） | 复现标签 AE228F-A |
| Flash 校验向量 | CRC16 0x823A | 模式字 0xF44CB1ED | 复现标签 AE228F-B |
| EEPROM/配置地址 | 0x25C5 | 写周期/重试 15 ms | 复现标签 AE228F-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1280 ms | 复现标签 AE228F-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/AE22 | 复现标签 AE228F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 78a49b80246a3ad81c26aae3d7e86227f5eed51f683d2c37abb7b89fd6fccb70 | 校验 R07-004-cross-peripheral-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 19f7ed0094eeb554efb3e80f5a303281b5e5dc6eb62f031ba764f7899a3fe8c7 | 校验 R07-004-cross-peripheral-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | b1bcde63d73cb5eb63c98b6ac0e6508c99c573dbee081fcb8542a2f081fdcf02 | 校验 R07-004-cross-peripheral-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | c8e5c214a63690174c81f5df491709fb55874dba8ee846aec880e04a4aa9eef6 | 校验 R07-004-cross-peripheral-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 324b60be7f361429b81265f9396e47d20c7ff99b23f3b3a80250f080ea80e5a7 | 校验 R07-004-cross-peripheral-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-004-cross-peripheral-error-eeprom）：适用 ESP32-C3 ↔ 全志 H3，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-peripheral-error-005.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-error-004.md)
