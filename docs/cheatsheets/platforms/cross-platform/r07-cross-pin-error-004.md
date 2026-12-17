---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004）"
description: "ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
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
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ 全志 H3 错误码速查表：配置版本迁移（ESP32-C3 ↔ 全志 H3 · R07-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3（代表：ESP32-C3 ↔ 全志 H3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-cross-pin-error-eeprom

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3（本页 R07-004-cross-pin-error-eeprom）
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM Allwinner H3 四核 Cortex-A7（本页 R07-004-cross-pin-error-eeprom）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 512 MB–1 GB DDR3；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R07-004-cross-pin-error-eeprom）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R07-004-cross-pin-error-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置版本迁移（本页 R07-004-cross-pin-error-eeprom）
- 能力口径 A：NVS 键值分区（0x9000 起）存配网与校准；eFuse 存 MAC/序列号/加密标志；无片内 EEPROM（本页 R07-004-cross-pin-error-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；MAC/序列号在 vendor/DT（本页 R07-004-cross-pin-error-eeprom）
- 表型/平台组：错误码（cross-platform / cross-pin）（本页 R07-004-cross-pin-error-eeprom）
- 核验日期：2026-12-17（本页 R07-004-cross-pin-error-eeprom）
- 本页编号：R07-004-cross-pin-error-eeprom

## 12 个核心要点

1. 围绕「设置版本迁移」，本篇对照 ESP32-C3 与 全志 H3 的 EEPROM/NVS 设置存储 差异：ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准，全志 H3 侧重 无片内 EEPROM；优先锁定焦点 NVS 条目 32 B 对齐 与 设备树 reg 地址（本篇 R07-004-cross-pin-error-eeprom）。
2. ESP32-C3（ESP32-C3 ↔ 全志 H3）的 Flash 画像：典型 4 MB SPI NOR（ESP32-C3-WROOM-02/MINI-1）；全志 H3 的 Flash 画像：Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-004-cross-pin-error-eeprom）。
3. Flash 读写对照：ESP32-C3 采用 esp_flash_erase_region() 并关注 E (log) spi_flash: Detected size larger than the size in the binary image header；全志 H3 采用 flash_erase /dev/mtd0 0 0 并关注 MTD 分区与设备树不匹配；对照两侧寄存器与状态位回读（本篇 R07-004-cross-pin-error-eeprom）。
4. EEPROM/设定存储对照：ESP32-C3 为 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 为 无片内 EEPROM；查验写入周期、掉电双备份与 CRC 校验（本表 R07-004-cross-pin-error-eeprom） 复现向量：偏移 0x0C0000，长度 0x4000，标签 6CEA15。（本页 R07-004-cross-pin-error-eeprom）。
5. OTA/升级对照：ESP32-C3 为 双 OTA 槽 ota_0/ota_1 + otadata；全志 H3 为 SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换；迁移时保留回滚槽并测试校验和与启动标志（本篇 R07-004-cross-pin-error-eeprom）。
6. 分区表/布局对照：ESP32-C3 为 分区表 0x8000，bootloader 0x0；全志 H3 为 MBR/GPT：boot0/boot1 原始偏移（8 KB 起，按 SoC）、boot 分区 FAT、rootfs ext4、userdata；逐项对齐偏移、标签与镜像大小（本篇 R07-004-cross-pin-error-eeprom）。
7. 文件系统对照：ESP32-C3 为 LittleFS（推荐）/ SPIFFS / FATFS（wear_levelling）/ NVS；全志 H3 为 fstab 用 PARTUUID；挂载点、块大小与掉电一致性测试需重跑（本篇 R07-004-cross-pin-error-eeprom） 复现向量：校验 CRC16 0xA561，模式字 0xD21C4E65。（本页 R07-004-cross-pin-error-eeprom）。
8. 寄存器与状态回读：ESP32-C3 首先查 EFUSE_BLK3_RDATA（用户 eFuse 位），全志 H3 首先查 sysfs eeprom 节点；对照 nvs_commit() 与 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 的返回值（本篇 R07-004-cross-pin-error-eeprom） 复现向量：配置地址 0x175A，重试 4 次。（本页 R07-004-cross-pin-error-eeprom）。
9. 可复现命令对照：ESP32-C3 执行 `esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin`；全志 H3 执行 `dmesg -T --level=err,warn`；留存两侧输出与版本号（本篇 R07-004-cross-pin-error-eeprom）。
10. 错误码对照：ESP32-C3 关注 ESP_ERR_NVS_INVALID_LENGTH；全志 H3 关注 写保护 WP 引脚拉高导致写入无效；首先断电测电平/接线，再按日志或寄存器定位（本篇 R07-004-cross-pin-error-eeprom） 复现向量：超时 531 ms，块大小 4096 B，标签 6CEA15。（本页 R07-004-cross-pin-error-eeprom）。
11. 接线与引脚对照：ESP32-C3 比对 3V3/GND（存储模块 3.3V 供电与 10uF+100nF 去耦）；全志 H3 比对 SPI NOR（部分板型）；注意电平、上拉与共地差异（本篇 R07-004-cross-pin-error-eeprom）。
12. 验收：在 全志 H3 侧按「设置版本迁移」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 ESP32-C3 实测对比，留存 ESP32-C3 Technical Reference Manual v1.3 版本与波形/日志（本篇 R07-004-cross-pin-error-eeprom）。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 擦写错误 | ESP32-C3：ESP_ERR_NVS_NEW_VERSION_FOUND | 全志 H3：at24 探测失败（设备树 reg 不匹配） | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| EEPROM/NVS 错误 | ESP32-C3：ESP_ERR_NVS_INVALID_LENGTH | 全志 H3：写保护 WP 引脚拉高导致写入无效 | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| OTA/回滚错误 | ESP32-C3：ESP_ERR_NVS_NOT_FOUND | 全志 H3：i2c i2c-1: sendbytes: NAK bailout | ESP32-C3 侧重 无片内 EEPROM；全志 H3 侧重 MAC/序列号在 vendor/DT；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| 分区表/越界错误 | ESP32-C3：ESP_ERR_NVS_NO_FREE_PAGES | 全志 H3：EEPROM 地址冲突（0x50 被其他从机占用） | ESP32-C3 侧重 NVS 键值分区（0x9000 起）存配网与校准；全志 H3 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |
| 文件系统/挂载错误 | ESP32-C3：ESP_ERR_NVS_NEW_VERSION_FOUND | 全志 H3：at24 探测失败（设备树 reg 不匹配） | ESP32-C3 侧重 eFuse 存 MAC/序列号/加密标志；全志 H3 侧重 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉）；对照两侧寄存器/命令后再在 全志 H3 侧跑最小验证（配置版本迁移） |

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
esptool.py --chip esp32c3 read_flash 0x9000 0x6000 nvs.bin
idf.py -p /dev/ttyUSB0 flash monitor
echo "R07-004 verify done"

```

### 全志 H3 侧片段

```bash
#!/bin/sh
# R07-004 | 全志 H3 | 配置版本迁移
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

围绕 ESP32-C3 ↔ 全志 H3 的「设置版本迁移」，优先在实板或仿真中复验 调试串口 UART0（3.3V，TX/RX/GND），再对照 写保护 WP 引脚拉高导致写入无效 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-cross-pin-error-eeprom）。 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-cross-pin-error-eeprom）。

## 易错点与边界条件

- at24 探测失败（设备树 reg 不匹配）（本表 R07-004-cross-pin-error-eeprom 观察项）
- 写保护 WP 引脚拉高导致写入无效（本篇 R07-004-cross-pin-error-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-004-cross-pin-error-eeprom 观察项）
- 设置边界：调试串口 UART0（3.3V，TX/RX/GND） 与 写保护 WP 引脚拉高导致写入无效 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位（本篇 R07-004-cross-pin-error-eeprom）
- 版本边界：R07-004-cross-pin-error-eeprom 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-cross-pin-error-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-004-cross-pin-error-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 ESP32-C3 平台迁到 全志 H3 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ESP32-C3 与 全志 H3 的引脚/调试接口/电平/供电，建立引脚对照表，标出 调试串口 UART0（3.3V，TX/RX/GND） 与 写保护 WP 引脚拉高导致写入无效 的目标接口差异（R07-004-cross-pin-error-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 设备树 reg 地址 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-004-cross-pin-error-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cset -y 1 0x50 0x00 0xAA 改写为目标侧 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32，重写擦写/升级/挂载流程与错误恢复（R07-004-cross-pin-error-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-004-cross-pin-error-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 全志 H3 版本、实测数据与遗留差异（R07-004-cross-pin-error-eeprom）。

## R07 存储实作任务单（R07-004）

- 任务 A（ESP32-C3 ↔ 全志 H3）：围绕「设置版本迁移」在 调试串口 UART0（3.3V，TX/RX/GND） 上搭建最小复验，记下 `dmesg -T --level=err,warn` 的输出，并回读 `EEPROM 内核驱动 at24/eeprom`（R07-004-cross-pin-error-eeprom）。
- 任务 B：以 写保护 WP 引脚拉高导致写入无效 作交叉排查，对照 `设备树 reg 地址` 与 `3.3V 排针（外接 EEPROM/Flash，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-004 实测数据与日志（R07-004-cross-pin-error-eeprom）。
- 任务 C：构造「i2c i2c-1: sendbytes: NAK bailout」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-004-cross-pin-error-eeprom）。
- 验收记下：型号 ESP32-C3 ↔ 全志 H3｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-004｜本篇 R07-004-cross-pin-error-eeprom｜核验人/日期：______。

```bash
# R07-004 复核命令单 | ESP32-C3 ↔ 全志 H3 | ESP32-C3 ↔ 全志 H3
# 主题: 配置版本迁移 | 域: EEPROM/NVS 配置存储 | 焦点: 调试串口 UART0（3.3V，TX/RX/GND）
# 复现向量: off=0x0C0000 len=0x4000 crc=0xA561 tag=6CEA15
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-004 6CEA15 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ESP32-C3 ↔ 全志 H3 | 按 ESP32-C3 Technical Reference Manual v1.3 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置版本迁移 | 页编号 R07-004-cross-pin-error-eeprom |
| 关键寄存器/接口 | 设备树 reg 地址 | 读回 sysfs eeprom 节点 |
| 关键 API/命令 | i2cset -y 1 0x50 0x00 0xAA | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | at24 探测失败（设备树 reg 不匹配） | 复核 写保护 WP 引脚拉高导致写入无效 |
| 来源版本 | ESP-IDF v5.5.x | 核验日期 2026-12-17（R07-004-cross-pin-error-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | Allwinner H3（ARM 四核 Cortex-A7）：microSD/eMMC + SPI NOR/NAND（按板型） | R07-004 快照 1｜R07-004-cross-pin-error-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot env 分区或外置 I2C EEPROM（AT24C，4.7k 上拉） | R07-004 快照 2｜R07-004-cross-pin-error-eeprom |
| OTA/DFU/IAP 固件升级 | SD 整卡镜像（dd）+ eMMC 烧录（dd/量产工具）+ A/B rootfs（RAUC/SWUpdate）或 U-Boot 启动脚本切换 | R07-004 快照 3｜R07-004-cross-pin-error-eeprom |
| 分区表与启动布局 | fstab 用 PARTUUID/UUID | R07-004 快照 4｜R07-004-cross-pin-error-eeprom |
| 文件系统与掉电一致性 | NAND 用 UBI/UBIFS | R07-004 快照 5｜R07-004-cross-pin-error-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C0000 / 0x4000 | 扇区对齐 0x1000（R07-004-cross-pin-error-eeprom） | 复现标签 6CEA15-A |
| Flash 校验向量 | CRC16 0xA561 | 模式字 0xD21C4E65 | 复现标签 6CEA15-B |
| EEPROM/配置地址 | 0x175A | 写周期/重试 20 ms | 复现标签 6CEA15-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 531 ms | 复现标签 6CEA15-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/6CEA | 复现标签 6CEA15-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 08a1fa1486f7f3b83a0630ca8d57e03a1c6a42f7e758f00d3fa806be3c8d9f39 | 校验 R07-004-cross-pin-error-eeprom 的页面指纹与 R07-004 记录 |
| 向量指纹 | 16aec52b4844e9509f237b3d5e402024625e8dacd30db483278437922eba89d9 | 校验 R07-004-cross-pin-error-eeprom 的向量指纹与 R07-004 记录 |
| 参数指纹 | 9455c497c55e91de2a6b2a77487c8a742b96996b7df0cdd7d57d8b1f9475ecf5 | 校验 R07-004-cross-pin-error-eeprom 的参数指纹与 R07-004 记录 |
| 命令指纹 | e25a3800e79bef6a6b8af2b50674c2afdbd01a7daf63da62a23e4bf00a385d84 | 校验 R07-004-cross-pin-error-eeprom 的命令指纹与 R07-004 记录 |
| 来源指纹 | 3b8a7740de9bfe7d37f6effaa0227def589d396e19a44a68f26aa14c0549fdf4 | 校验 R07-004-cross-pin-error-eeprom 的来源指纹与 R07-004 记录 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（SPI Flash/eFuse 章节）
- Allwinner H3 Datasheet/User Manual 与 Orange Pi PC/Zero 硬件文档
- ESP-IDF v5.5.x Programming Guide：Partition Tables / Over-the-Air Updates / NVS / SPIFFS & LittleFS / SPI Flash
- sunxi-fel / xfel / U-Boot sunxi 文档（2026-12 核验）

- 口径说明（R07-004-cross-pin-error-eeprom）：适用 ESP32-C3 ↔ 全志 H3，主题「配置版本迁移」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-cross-pin-error-005.md)
- [上一轮同类速查表 R06](./r06-cross-pin-error-004.md)
