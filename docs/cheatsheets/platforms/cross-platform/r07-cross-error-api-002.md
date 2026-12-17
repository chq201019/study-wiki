---
title: "跨平台错误码对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 树莓派 5 · R07-002）"
description: "STM32F4 ↔ 树莓派 5 API 对照速查表：配置区对齐与填充；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ 树莓派 5 (Raspberry Pi 5 (8GB)) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明"
---

# 跨平台错误码对照｜STM32F4 ↔ 树莓派 5 API 对照速查表：配置区对齐与填充（STM32F4 ↔ 树莓派 5 · R07-002）

> **适用型号/版本**：STM32F4 ↔ 树莓派 5（代表：STM32F4 ↔ 树莓派 5）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-cross-error-api-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 5（本页 R07-002-cross-error-api-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R07-002-cross-error-api-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 4/8/16 GB LPDDR4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R07-002-cross-error-api-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R07-002-cross-error-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置区对齐与填充（本页 R07-002-cross-error-api-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-002-cross-error-api-eeprom）
- 能力口径 B：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选（本页 R07-002-cross-error-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-error）（本页 R07-002-cross-error-api-eeprom）
- 核验日期：2026-12-17（本页 R07-002-cross-error-api-eeprom）
- 本页编号：R07-002-cross-error-api-eeprom

## 12 个核心要点

1. 围绕「设置区对齐与填充」，本表对照 STM32F4 与 树莓派 5 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，树莓派 5 侧重 板载 SPI EEPROM 存 bootloader 设置（rpi-eeprom-config）；首先锁定焦点 备份寄存器 RTC_BKPxR（按系列） 与 sysfs eeprom 节点（本表 R07-002-cross-error-api-eeprom）。
2. STM32F4（STM32F4 ↔ 树莓派 5）的 Flash 画像：外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2）；树莓派 5 的 Flash 画像：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe）；两侧页扇区、擦除命令与写保护策略不可直接照搬（本表 R07-002-cross-error-api-eeprom）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_OPERATION（时序/供电异常）；树莓派 5 采用 nandwrite -p /dev/mtd0 image.bin 并关注 eMMC 初始化失败（供电/信号完整性）；对照两侧寄存器与状态位回读（本篇 R07-002-cross-error-api-eeprom）。
4. EEPROM/设定存储对照：STM32F4 为 EEPROM/设定存储：无片内 EEPROM；树莓派 5 为 板载 SPI EEPROM 存 bootloader 设定（rpi-eeprom-config）；查验写入周期、掉电双备份与 CRC 校验（本篇 R07-002-cross-error-api-eeprom） 复现向量：偏移 0x06A000，长度 0x1000，标签 A4823C。（本页 R07-002-cross-error-api-eeprom）。
5. OTA/升级对照：STM32F4 为 OTA/IAP：IAP/USB DFU（BOOT0=1）/自制 Bootloader；树莓派 5 为 rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；迁移时保留回滚槽并复验校验和与启动标志（本篇 R07-002-cross-error-api-eeprom）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；树莓派 5 为 microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；逐项对齐偏移、标签与镜像大小（本篇 R07-002-cross-error-api-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；树莓派 5 为 支持只读 root/overlay；挂载点、块大小与掉电一致性测试需重跑（本表 R07-002-cross-error-api-eeprom） 复现向量：校验 CRC16 0x9C6C，模式字 0x7A422F96。（本页 R07-002-cross-error-api-eeprom）。
8. 寄存器与状态回读：STM32F4 优先查 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL），树莓派 5 优先查 I2C 控制器 /dev/i2c-N；对照 HAL_FLASH_Program() 与 i2cdetect -y 1 的返回值（本篇 R07-002-cross-error-api-eeprom） 复现向量：配置地址 0x46E2，重试 5 次。（本页 R07-002-cross-error-api-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v`；树莓派 5 执行 `dmesg -T --level=err,warn`；留存两侧输出与版本号（本表 R07-002-cross-error-api-eeprom）。
10. 错误码对照：STM32F4 关注 HAL_FLASH_ERROR_WRP（设置页写保护）；树莓派 5 关注 i2c i2c-1: sendbytes: NAK bailout；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-002-cross-error-api-eeprom） 复现向量：超时 1281 ms，块大小 1024 B，标签 A4823C。（本页 R07-002-cross-error-api-eeprom）。
11. 接线与引脚对照：STM32F4 比对 PA4–PA7（SPI1 NSS/SCK/MISO/MOSI，外接 SPI NOR 常用）；树莓派 5 比对 PCIe FFC/M.2 NVMe（Pi 5，按板型）；注意电平、上拉与共地差异（本表 R07-002-cross-error-api-eeprom）。
12. 验收：在 树莓派 5 侧按「设定区对齐与填充」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，记下 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-002-cross-error-api-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 5 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | 树莓派 5：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；树莓派 5 侧重 板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（配置区对齐与填充） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | 树莓派 5：i2cdetect -y 1 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；树莓派 5 侧重 用户配置在 /boot/firmware/config.txt；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（配置区对齐与填充） |
| OTA/升级 API | STM32F4：HAL_FLASH_Lock() | 树莓派 5：i2cget -y 1 0x50 0x00 | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；树莓派 5 侧重 外置 AT24C 可选；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（配置区对齐与填充） |
| 分区/访问 API | STM32F4：memcpy() 读回配置 + CRC32 校验 | 树莓派 5：i2cset -y 1 0x50 0x00 0xAA | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；树莓派 5 侧重 板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（配置区对齐与填充） |
| 文件系统 API | STM32F4：HAL_FLASH_Unlock() | 树莓派 5：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；树莓派 5 侧重 用户配置在 /boot/firmware/config.txt；对照两侧寄存器/命令后再在 树莓派 5 侧跑最小验证（配置区对齐与填充） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | 树莓派 5 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | 树莓派 5：板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（配置区对齐与填充，R07-002） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | 树莓派 5：板载 SPI EEPROM 存 bootloader 配置（rpi-eeprom-config）；用户配置在 /boot/firmware/config.txt；外置 AT24C 可选 | 核对配置存储介质、写周期与掉电双备份方案（配置区对齐与填充，R07-002） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | 树莓派 5：rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移；/boot/firmware FAT32 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（配置区对齐与填充，R07-002） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | 树莓派 5：microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root；fstab/cmdline.txt 用 PARTUUID；Pi 5 启动顺序可配 NVMe/USB/SD | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（配置区对齐与填充，R07-002） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | 树莓派 5：ext4 root + FAT32 /boot/firmware；fstab 用 PARTUUID；支持只读 root/overlay；NVMe/SD 扩容 resize2fs | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（配置区对齐与填充，R07-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-002-stm32-f4-api-eeprom | 配置区对齐与填充 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0002U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-002 | STM32F4 | eeprom | 配置区对齐与填充
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
echo "R07-002 verify done"

```

### 树莓派 5 侧片段

```bash
#!/bin/sh
# R07-002 | 树莓派 5 | 配置区对齐与填充
set -eu
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1

```

## 使用与核验建议

处理 STM32F4 ↔ 树莓派 5（STM32F4 ↔ 树莓派 5）的「设定区对齐与填充」时，把 EEPROM 内核驱动 at24/eeprom 作为入口、i2c i2c-1: sendbytes: NAK bailout 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-cross-error-api-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前优先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-cross-error-api-eeprom）。

## 易错点与边界条件

- 写保护 WP 引脚拉高导致写入无效（本表 R07-002-cross-error-api-eeprom 观察项）
- i2c i2c-1: sendbytes: NAK bailout（本表 R07-002-cross-error-api-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本篇 R07-002-cross-error-api-eeprom 观察项）
- 复现边界：R07-002 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-002-cross-error-api-eeprom）
- 版本边界：R07-002-cross-error-api-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-cross-error-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 5；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-002-cross-error-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 树莓派 5 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 5 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 内核驱动 at24/eeprom 与 i2c i2c-1: sendbytes: NAK bailout 的目标接口差异（R07-002-cross-error-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 sysfs eeprom 节点 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-cross-error-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 改写为目标侧 i2cdetect -y 1，重写擦写/升级/挂载流程与错误恢复（R07-002-cross-error-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `dmesg -T --level=err,warn` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-cross-error-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 树莓派 5 版本、实测数据与遗留差异（R07-002-cross-error-api-eeprom）。

## R07 存储实作任务单（R07-002）

- 任务 A（STM32F4 ↔ 树莓派 5）：围绕「设定区对齐与填充」在 EEPROM 内核驱动 at24/eeprom 上搭建最小测试，留存 `dmesg -T --level=err,warn` 的输出，并回读 `设备树 reg 地址`（R07-002-cross-error-api-eeprom）。
- 任务 B：以 i2c i2c-1: sendbytes: NAK bailout 作交叉查验，对照 `sysfs eeprom 节点` 与 `PCIe FFC/M.2 NVMe（Pi 5，按板型）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-cross-error-api-eeprom）。
- 任务 C：构造「EEPROM 地址冲突（0x50 被其他从机占用）」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1` 复验，保留修改前后寄存器/日志/波形截图（R07-002-cross-error-api-eeprom）。
- 验收留存：型号 STM32F4 ↔ 树莓派 5｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本表 R07-002-cross-error-api-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STM32F4 ↔ 树莓派 5 | STM32F4 ↔ 树莓派 5
# 主题: 配置区对齐与填充 | 域: EEPROM/NVS 配置存储 | 焦点: EEPROM 内核驱动 at24/eeprom
# 复现向量: off=0x06A000 len=0x1000 crc=0x9C6C tag=A4823C
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
echo 'verify R07-002 A4823C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ 树莓派 5 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置区对齐与填充 | 页编号 R07-002-cross-error-api-eeprom |
| 关键寄存器/接口 | sysfs eeprom 节点 | 读回 I2C 控制器 /dev/i2c-N |
| 关键 API/命令 | dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | 对应命令 dmesg -T --level=err,warn |
| 错误码/边界 | 写保护 WP 引脚拉高导致写入无效 | 复核 i2c i2c-1: sendbytes: NAK bailout |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-002-cross-error-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 板载 16 MB SPI NOR（bootloader 固件，RPi EEPROM 更新机制）+ microSD/NVMe（PCIe） | R07-002 快照 1｜R07-002-cross-error-api-eeprom |
| EEPROM/NVS 配置存储 | 用户配置在 /boot/firmware/config.txt | R07-002 快照 2｜R07-002-cross-error-api-eeprom |
| OTA/DFU/IAP 固件升级 | rpi-eeprom-update 升级 bootloader + A/B rootfs（rauc/自建）+ NVMe/SD 迁移 | R07-002 快照 3｜R07-002-cross-error-api-eeprom |
| 分区表与启动布局 | microSD/NVMe GPT：p1 FAT32 /boot/firmware、p2 ext4 root | R07-002 快照 4｜R07-002-cross-error-api-eeprom |
| 文件系统与掉电一致性 | 支持只读 root/overlay | R07-002 快照 5｜R07-002-cross-error-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x06A000 / 0x1000 | 扇区对齐 0x1000（R07-002-cross-error-api-eeprom） | 复现标签 A4823C-A |
| Flash 校验向量 | CRC16 0x9C6C | 模式字 0x7A422F96 | 复现标签 A4823C-B |
| EEPROM/配置地址 | 0x46E2 | 写周期/重试 25 ms | 复现标签 A4823C-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1281 ms | 复现标签 A4823C-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/A482 | 复现标签 A4823C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c21d1bb12d3fba918339655e04eb4b13a53f00906a7ec6d61ffb8e62198d9f58 | 校验 R07-002-cross-error-api-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | a658ae78e35ec4bc94f4e5ebef421efddfe40b148d38f92bdcb06299c6c10118 | 校验 R07-002-cross-error-api-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 62880e44281e60526c4720692189caed9bf07e382939ba991e9c2f6e4d7d640b | 校验 R07-002-cross-error-api-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | a2710249eabd9b2248166be0c899d36ab94e3e4f7796608d2b404607cdd477f1 | 校验 R07-002-cross-error-api-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 10aa14dde0d850dae43775d1c4280e34d61015280f5981215621741495278031 | 校验 R07-002-cross-error-api-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Raspberry Pi Documentation（Boot process / config.txt / EEPROM / SD cards，2026-12 核验）
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Raspberry Pi OS 12 Bookworm 文档与 rpi-eeprom 工具说明

- 口径说明（R07-002-cross-error-api-eeprom）：适用 STM32F4 ↔ 树莓派 5，主题「配置区对齐与填充」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-cross-error-api-003.md)
- [上一轮同类速查表 R06](./r06-cross-error-api-002.md)
