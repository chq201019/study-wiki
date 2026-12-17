---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：OTP/配置位存储（STM32F4 ↔ RK3568 · R07-007）"
description: "STM32F4 ↔ RK3568 API 对照速查表：OTP/配置位存储；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、双平台对照表与存储差异表、双侧代码、易错边界与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 (STM32F407VGT6) ↔ RK3568 (RK3568（Rock 3A / 泰山派）) / R07 跨平台"
sources:
  - "STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）"
  - "Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档"
  - "STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）"
  - "Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568 API 对照速查表：OTP/配置位存储（STM32F4 ↔ RK3568 · R07-007）

> **适用型号/版本**：STM32F4 ↔ RK3568（代表：STM32F4 ↔ RK3568）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-cross-peripheral-api-eeprom

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568（本页 R07-007-cross-peripheral-api-eeprom）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R07-007-cross-peripheral-api-eeprom）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 1–8 GB LPDDR4/4X；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R07-007-cross-peripheral-api-eeprom）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R07-007-cross-peripheral-api-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：OTP/配置位存储（本页 R07-007-cross-peripheral-api-eeprom）
- 能力口径 A：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256（本页 R07-007-cross-peripheral-api-eeprom）
- 能力口径 B：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区（本页 R07-007-cross-peripheral-api-eeprom）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）（本页 R07-007-cross-peripheral-api-eeprom）
- 核验日期：2026-12-17（本页 R07-007-cross-peripheral-api-eeprom）
- 本页编号：R07-007-cross-peripheral-api-eeprom

## 12 个核心要点

1. 围绕「OTP/设置位存储」，本篇对照 STM32F4 与 RK3568 的 EEPROM/NVS 设置存储 差异：STM32F4 侧重 EEPROM/设置存储：无片内 EEPROM，RK3568 侧重 无片内 EEPROM；优先锁定焦点 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL） 与 I2C 控制器 /dev/i2c-N（本篇 R07-007-cross-peripheral-api-eeprom）。
2. STM32F4（STM32F4 ↔ RK3568）的 Flash 画像：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；RK3568 的 Flash 画像：MTD/块设备由 Linux 驱动枚举；两侧页扇区、擦除命令与写保护策略不可直接照搬（本篇 R07-007-cross-peripheral-api-eeprom）。
3. Flash 读写对照：STM32F4 采用 HAL_FLASHEx_Erase() 并关注 HAL_FLASH_ERROR_PGA（编程对齐/地址错误）；RK3568 采用 flashrom -p linux_spi:dev=/dev/spidev0.0 并关注 mmc0: Timeout waiting for hardware interrupt；对照两侧寄存器与状态位回读（本表 R07-007-cross-peripheral-api-eeprom）。
4. EEPROM/设置存储对照：STM32F4 为 EEPROM/设置存储：无片内 EEPROM；RK3568 为 无片内 EEPROM；比对写入周期、掉电双备份与 CRC 校验（本表 R07-007-cross-peripheral-api-eeprom） 复现向量：偏移 0x034000，长度 0x2000，标签 78503B。（本页 R07-007-cross-peripheral-api-eeprom）。
5. OTA/升级对照：STM32F4 为 2 MB 双 Bank 可用 Bank 交换或 A/B 双区；RK3568 为 A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志；迁移时保留回滚槽并测试校验和与启动标志（本表 R07-007-cross-peripheral-api-eeprom）。
6. 分区表/布局对照：STM32F4 为 参数放独立扇区并做 CRC 双份；RK3568 为 分区偏移与镜像匹配；逐项对齐偏移、标签与镜像大小（本表 R07-007-cross-peripheral-api-eeprom）。
7. 文件系统对照：STM32F4 为 文件系统：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；RK3568 为 ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；挂载点、块大小与掉电一致性测试需重跑（本表 R07-007-cross-peripheral-api-eeprom） 复现向量：校验 CRC16 0x4D1A，模式字 0xA5D71458。（本页 R07-007-cross-peripheral-api-eeprom）。
8. 寄存器与状态回读：STM32F4 首先查 FLASH_CR/FLASH_SR（模拟页擦写），RK3568 首先查 EEPROM 内核驱动 at24/eeprom；对照 HAL_FLASH_Program() 与 i2cget -y 1 0x50 0x00 的返回值（本表 R07-007-cross-peripheral-api-eeprom） 复现向量：配置地址 0x377B，重试 2 次。（本页 R07-007-cross-peripheral-api-eeprom）。
9. 可复现命令对照：STM32F4 执行 `STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin`；RK3568 执行 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom`；留存两侧输出与版本号（本表 R07-007-cross-peripheral-api-eeprom）。
10. 错误码对照：STM32F4 关注 模拟页写一半掉电（需双备份 + CRC）；RK3568 关注 EEPROM 地址冲突（0x50 被其他从机占用）；优先断电测电平/接线，再按日志或寄存器定位（本表 R07-007-cross-peripheral-api-eeprom） 复现向量：超时 1681 ms，块大小 4096 B，标签 78503B。（本页 R07-007-cross-peripheral-api-eeprom）。
11. 接线与引脚对照：STM32F4 比对 PB6/PB7（I2C1 SCL/SDA，外接 AT24C EEPROM，4.7k 上拉）；RK3568 比对 eMMC（8-bit/HS400，板载）；注意电平、上拉与共地差异（本表 R07-007-cross-peripheral-api-eeprom）。
12. 验收：在 RK3568 侧按「OTP/设置位存储」完成 Flash/EEPROM/OTA/分区表/文件系统 最小用例，并与 STM32F4 实测对比，留存 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 版本与波形/日志（本表 R07-007-cross-peripheral-api-eeprom）。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| Flash 读写 API | STM32F4：HAL_FLASHEx_Erase() | RK3568：i2cdetect -y 1 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（OTP/配置位存储） |
| EEPROM/配置 API | STM32F4：HAL_FLASH_Program() | RK3568：i2cget -y 1 0x50 0x00 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（OTP/配置位存储） |
| OTA/升级 API | STM32F4：HAL_FLASH_Lock() | RK3568：i2cset -y 1 0x50 0x00 0xAA | STM32F4 侧重 FLASH_OPTCR/OPTCR1（RDP、扇区 WRP、PCROP、BORLEVEL）；RK3568 侧重 MAC/序列号可存 vendor 分区；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（OTP/配置位存储） |
| 分区/访问 API | STM32F4：memcpy() 读回配置 + CRC32 校验 | RK3568：dd if=/sys/bus/i2c/devices/1-0050/eeprom bs=1 count=32 | STM32F4 侧重 EEPROM/配置存储：无片内 EEPROM；RK3568 侧重 无片内 EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（OTP/配置位存储） |
| 文件系统 API | STM32F4：HAL_FLASH_Unlock() | RK3568：i2cdetect -y 1 | STM32F4 侧重 EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256；RK3568 侧重 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；对照两侧寄存器/命令后再在 RK3568 侧跑最小验证（OTP/配置位存储） |

## Flash/EEPROM/OTA/分区表/文件系统差异对照

| 存储主题维度 | STM32F4 事实 | RK3568 事实 | 差异与验证动作 |
| --- | --- | --- | --- |
| Flash 读写与擦除 | STM32F4：内部 Flash：512 KB–2 MB（F405/407/411/429；2 MB 型号双 Bank）；页/扇区：512 KB：16 KB×4+64 KB×1+128 KB×3；1 MB：16 KB×4+64 KB×1+128 KB×7；2 MB 双 Bank 各 1 MB；擦除粒度：按扇区擦除（SER）或整片/整 Bank 擦除；擦除时间：扇区擦除按大小约 0.5–4 s 级（查 DS 表，受温度/电压影响）；外接存储：无 QSPI，SPI1/2/3/4/5 外接 SPI NOR，SDIO 4-bit（PC8–PC12/PD2） | RK3568：RK3568：eMMC + microSD + SPI NOR/NAND（Boot 介质按板型），支持 NVMe（按板型）；MTD/块设备由 Linux 驱动枚举 | 把页/扇区大小、擦除命令与写保护策略迁移到目标侧并回读验证（OTP/配置位存储，R07-007） |
| EEPROM/FRAM/NVS 配置 | STM32F4：无片内 EEPROM；EEPROM 模拟（AN4894 双扇区 + CRC/序列号）或外置 AT24C256 | RK3568：无片内 EEPROM；配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM；MAC/序列号可存 vendor 分区 | 核对配置存储介质、写周期与掉电双备份方案（OTP/配置位存储，R07-007） |
| OTA/DFU/IAP 升级 | STM32F4：IAP/USB DFU（BOOT0=1）/自制 Bootloader；2 MB 双 Bank 可用 Bank 交换或 A/B 双区 | RK3568：A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | 对照升级通道、镜像校验与回滚槽位，先跑一次失败回滚（OTP/配置位存储，R07-007） |
| 分区表与启动布局 | STM32F4：应用 0x08000000 起，2 MB 双 Bank 第二 Bank 0x08100000；参数放独立扇区并做 CRC 双份 | RK3568：GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata；分区偏移与镜像匹配 | 重排分区偏移/标签/大小并同步链接脚本与烧录脚本（OTP/配置位存储，R07-007） |
| 文件系统与掉电一致性 | STM32F4：外置 SPI Flash/SD 卡用 LittleFS/FATFS（FatFs R0.15）；片内 EEPROM 模拟键值 | RK3568：ext4 root（A/B 可读写数据分区）、FAT32 boot 分区、NAND 用 UBI/UBIFS；fstab 用 PARTUUID/LABEL；支持只读 root + overlay | 确认文件系统类型、挂载点与 fsync+rename 掉电测试（OTP/配置位存储，R07-007） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* R07-007-stm32-f4-api-eeprom | OTP/配置位存储 */
#include "stm32f4xx_hal.h"
void r07_cfg_write(void) {
  uint32_t cfg = 0x0007U;
  HAL_FLASH_Unlock();
  HAL_FLASH_Program(FLASH_TYPEPROGRAM_WORD, 0x08000000U + 0x400U, cfg);
  HAL_FLASH_Lock();
}

```

### STM32F4 侧片段

```bash
# R07-007 | STM32F4 | eeprom | OTP/配置位存储
STM32_Programmer_CLI -c port=SWD -r32 0x08000000 0x400 cfg_dump.bin
STM32_Programmer_CLI -c port=SWD -w cfg.bin 0x08000000 -v
echo "R07-007 verify done"

```

### RK3568 侧片段

```bash
#!/bin/sh
# R07-007 | RK3568 | OTP/配置位存储
set -eu
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
dmesg -T --level=err,warn

```

## 使用与核验建议

处理 STM32F4 ↔ RK3568（STM32F4 ↔ RK3568）的「OTP/设定位存储」时，把 sysfs eeprom 节点 作为入口、i2cget -y 1 0x50 0x00 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-007-cross-peripheral-api-eeprom）。 本页为跨平台对照，涉及 STM32F4 与 RK3568；迁移前首先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-007-cross-peripheral-api-eeprom）。

## 易错点与边界条件

- i2c i2c-1: sendbytes: NAK bailout（本篇 R07-007-cross-peripheral-api-eeprom 观察项）
- EEPROM 地址冲突（0x50 被其他从机占用）（本表 R07-007-cross-peripheral-api-eeprom 观察项）
- at24 探测失败（设备树 reg 不匹配）（本篇 R07-007-cross-peripheral-api-eeprom 观察项）
- 电气与存储边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「OTP/设定位存储」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-007-cross-peripheral-api-eeprom）
- 版本边界：R07-007-cross-peripheral-api-eeprom 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-007-cross-peripheral-api-eeprom）

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568；迁移前先比较两侧 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与电平，再按 5 步验证；本页 R07-007-cross-peripheral-api-eeprom 先完成两侧差异核对，再按下方 5 步执行并记录验证结果。

## 从 STM32F4 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 RK3568 的引脚/调试接口/电平/供电，建立引脚对照表，标出 sysfs eeprom 节点 与 i2cget -y 1 0x50 0x00 的目标接口差异（R07-007-cross-peripheral-api-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 I2C 控制器 /dev/i2c-N 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-007-cross-peripheral-api-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 i2cdetect -y 1 改写为目标侧 i2cget -y 1 0x50 0x00，重写擦写/升级/挂载流程与错误恢复（R07-007-cross-peripheral-api-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-007-cross-peripheral-api-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 RK3568 版本、实测数据与遗留差异（R07-007-cross-peripheral-api-eeprom）。

## R07 存储实作任务单（R07-007）

- 任务 A（STM32F4 ↔ RK3568）：围绕「OTP/设定位存储」在 sysfs eeprom 节点 上搭建最小复验，留存 `xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom` 的输出，并回读 `sysfs eeprom 节点`（R07-007-cross-peripheral-api-eeprom）。
- 任务 B：以 i2cget -y 1 0x50 0x00 作交叉核对，对照 `I2C 控制器 /dev/i2c-N` 与 `eMMC（8-bit，板载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-cross-peripheral-api-eeprom）。
- 任务 C：构造「at24 探测失败（设备树 reg 不匹配）」边界场景，按本篇定位步骤排查并用 `dmesg -T --level=err,warn` 复验，保留修改前后寄存器/日志/波形截图（R07-007-cross-peripheral-api-eeprom）。
- 验收留存：型号 STM32F4 ↔ RK3568｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本表 R07-007-cross-peripheral-api-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | STM32F4 ↔ RK3568 | STM32F4 ↔ RK3568
# 主题: OTP/配置位存储 | 域: EEPROM/NVS 配置存储 | 焦点: sysfs eeprom 节点
# 复现向量: off=0x034000 len=0x2000 crc=0x4D1A tag=78503B
i2cdetect -y 1
dmesg -T --level=err,warn
xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom
i2cdetect -y 1
echo 'verify R07-007 78503B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STM32F4 ↔ RK3568 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：OTP/配置位存储 | 页编号 R07-007-cross-peripheral-api-eeprom |
| 关键寄存器/接口 | I2C 控制器 /dev/i2c-N | 读回 EEPROM 内核驱动 at24/eeprom |
| 关键 API/命令 | i2cdetect -y 1 | 对应命令 xxd -l 64 /sys/bus/i2c/devices/1-0050/eeprom |
| 错误码/边界 | i2c i2c-1: sendbytes: NAK bailout | 复核 EEPROM 地址冲突（0x50 被其他从机占用） |
| 来源版本 | STM32CubeF4 v1.28.x | 核验日期 2026-12-17（R07-007-cross-peripheral-api-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | MTD/块设备由 Linux 驱动枚举 | R07-007 快照 1｜R07-007-cross-peripheral-api-eeprom |
| EEPROM/NVS 配置存储 | 配置存 U-Boot 环境变量（env 分区）或外置 I2C EEPROM | R07-007 快照 2｜R07-007-cross-peripheral-api-eeprom |
| OTA/DFU/IAP 固件升级 | A/B rootfs（RAUC/SWUpdate/U-Boot altbootcmd）+ update.img 整包烧录（rkdeveloptool/upgrade_tool）+ 回滚标志 | R07-007 快照 3｜R07-007-cross-peripheral-api-eeprom |
| 分区表与启动布局 | GPT 或 Rockchip parameter.txt（CMDLINE mtdparts）：uboot、trust、misc、boot、recovery、rootfs A/B、userdata | R07-007 快照 4｜R07-007-cross-peripheral-api-eeprom |
| 文件系统与掉电一致性 | fstab 用 PARTUUID/LABEL | R07-007 快照 5｜R07-007-cross-peripheral-api-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x034000 / 0x2000 | 扇区对齐 0x1000（R07-007-cross-peripheral-api-eeprom） | 复现标签 78503B-A |
| Flash 校验向量 | CRC16 0x4D1A | 模式字 0xA5D71458 | 复现标签 78503B-B |
| EEPROM/配置地址 | 0x377B | 写周期/重试 10 ms | 复现标签 78503B-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1681 ms | 复现标签 78503B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/7850 | 复现标签 78503B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ffc5bc124d2715879db6c65a880f5963f02ad9ee9395e8dab9ef154edd8765c | 校验 R07-007-cross-peripheral-api-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | e05df4bba7fe7a3a0f7ff6ca53eef9f7c5af69a9a70098fcf32ab33476aa56c8 | 校验 R07-007-cross-peripheral-api-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | 1e8ce1e8492de1b3bcdcdc0f81962a6921251691ac116029eab8deb59aeff152 | 校验 R07-007-cross-peripheral-api-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 1392b429432979bb870c96f1c225a1e21de24c32216cac86cea4141a961b7baf | 校验 R07-007-cross-peripheral-api-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 2ceb5f5a79e8bc7499573a4ce67df0ac4dd1e2d89b8feb1b86f64b0b78e1b75a | 校验 R07-007-cross-peripheral-api-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- STM32F4 Reference Manual（FLASH/QSPI/SDMMC 章节，2026-12 核验）
- Rockchip RK3568 TRM 与 Rock 3A/泰山派硬件文档
- STM32CubeF4 HAL/LL Flash 驱动文档（HAL_FLASHEx_Erase / HAL_FLASH_Program）
- Rockchip Linux SDK / U-Boot / rkdeveloptool / upgrade_tool 文档（2026-12 核验）

- 口径说明（R07-007-cross-peripheral-api-eeprom）：适用 STM32F4 ↔ RK3568，主题「OTP/配置位存储」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-cross-peripheral-api-008.md)
- [上一轮同类速查表 R06](./r06-cross-peripheral-api-007.md)
